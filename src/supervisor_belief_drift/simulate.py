"""Dataset generator: checkpoints x episodes x decisions, probes and shadow evaluation (DESIGN §3, §5.1).

``simulate(unit) -> data.SimResult``.

Per decision step t of an episode (zero reaction delay):
  1. the robot samples a_robot from its policy with the pre-drawn uniform robot_u[t] (inverse CDF);
  2. if eligible, the supervisor chooses I with the pre-drawn uniform sup_u[t] (and latent[t]);
  3. the executed action is argmax_a Q_theta*(s, a) (lowest-index ties) if I = 1, else a_robot
     (single-step override; the robot resumes at t + 1);
  4. the deterministic transition is applied; the episode stops at the goal or after T steps.
Budget: once an episode has used ``budget`` interventions, the remaining steps are logged with
eligible = False and I = 0 (forced non-choices). ``budget=None`` means unlimited.
Outcome o_e = 1 iff the goal is reached within T with no obstacle contact, interventions included.
The supervisor's belief updates after every episode (probe episodes included) from o_e.

Autonomous counterfactual (DESIGN §0 condition 3; evaluation-only Trace fields
``ep_autonomous_*``): for every training episode the robot-only rollout from the SAME initial
state, with the SAME robot uniforms and policy weight w, no supervisor and no interventions
(``autonomous_outcomes``). It reads the already-drawn uniforms only, so no random stream is
consumed and the training data are unchanged. Episodes without an executed intervention are
identical to their autonomous rollout, so their executed outcome is reused (exact, no rerun); the
others are rolled out in one batch after the training loop (psi is not needed).
It is never an input to the supervisor or to any estimator.

Random streams (rng.stream keys, common random numbers across conditions):
  ordinary episode e : train_init(e), robot_train(e), sup_train(e), sup_latent(e)
  probe episode e     : probe_init(j), robot_probe(j) for probe slot j (shared by the three probe
                        rounds), sup_train(e), sup_latent(e)
  shadow state j      : eval_init(j), robot_eval(j); labels in round r: label_eval(r, j),
                        label_eval_latent(r, j)
All per-step uniforms are drawn up front with shape (T,).

Shadow held-out set (DESIGN §5.1): J initial states rolled out ONCE autonomously with the probe
policy (no executed interventions, no budget, no belief update). In round r shadow j attaches to
training episode e = r * episodes_per_round + eval_slots[j]; its labels are drawn just before
episode e runs, i.e. with the supervisor's true belief b_e and latent state (fatigue cost) at e.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from . import data, env, model, policies, rng
from .config import EnvConfig, UnitConfig
from .supervisors import Supervisor, make_supervisor


@dataclass(frozen=True)
class EpisodeLog:
    """Per-step arrays (n,) / (n, ...) of one rolled-out episode plus episode summaries."""

    state: np.ndarray       # (n, 6) state before each decision
    psi: np.ndarray         # (n, A, 3)
    pi_nov: np.ndarray      # (n, A)
    pi_comp: np.ndarray     # (n, A)
    a_robot: np.ndarray     # (n,) int64
    a_exec: np.ndarray      # (n,) int64
    I: np.ndarray           # (n,) int8
    eligible: np.ndarray    # (n,) bool
    p: np.ndarray           # (n,) true intervention probability (0 where ineligible)
    cost: np.ndarray        # (n,) effective cost
    lapse: np.ndarray       # (n,) bool
    post_intervention: np.ndarray  # (n,) bool an earlier step of this episode was intervened
    reached: bool
    contact: bool
    n_interventions: int
    budget_hit: bool

    @property
    def outcome(self) -> int:
        """Observed success: goal reached within T with no obstacle contact."""
        return int(self.reached and not self.contact)

    @property
    def n(self) -> int:
        return int(self.state.shape[0])


def _mu(pi: np.ndarray, psi: np.ndarray) -> np.ndarray:
    """sum_a pi psi with the same contraction as data.make_features."""
    return np.einsum("na,nad->nd", pi, psi)


def run_episode(state0: np.ndarray, w: float, robot_u: np.ndarray, cfg: EnvConfig, theta_star: np.ndarray,
                supervisor: Supervisor | None = None, sup_u: np.ndarray | None = None,
                latent_u: np.ndarray | None = None, budget: int | None = None) -> EpisodeLog:
    """Roll out one episode from ``state0`` with robot mixture weight ``w``.

    With ``supervisor=None`` the rollout is autonomous: every step is ineligible and I = 0.
    """
    T = cfg.horizon_T
    theta_star = np.asarray(theta_star, dtype=np.float64)
    state = np.asarray(state0, dtype=np.float64)[None].copy()
    done = env.at_goal(state[:, 0:2], cfg)
    used, contact_any, any_int = 0, False, False
    cols: dict[str, list] = {k: [] for k in ("state", "psi", "pi_nov", "pi_comp", "a_robot", "a_exec",
                                             "I", "eligible", "p", "cost", "lapse", "post")}
    for t in range(T):
        if done[0]:
            break
        p, r, z = env.unpack_state(state)
        psi = env.psi_batch(state, cfg)
        pi_nov, pi_comp = policies.reference_policies(p, z, cfg)
        a_rob = policies.sample_action(policies.mixture(w, pi_comp, pi_nov), robot_u[t:t + 1])
        eligible = supervisor is not None and (budget is None or used < budget)
        if eligible:
            lat = None if latent_u is None else latent_u[t:t + 1]
            dec = supervisor.decide(psi, _mu(pi_nov, psi), _mu(pi_comp, psi), sup_u[t:t + 1], lat)
            I, pt, ct, lt = int(dec.I[0]), float(dec.p[0]), float(dec.cost[0]), bool(dec.lapse[0])
        else:
            I, pt, lt = 0, 0.0, False
            ct = supervisor.cost() if supervisor is not None else np.nan
        a = model.greedy_action(theta_star, psi) if I else a_rob
        for k, v in zip(cols, (state[0], psi[0], pi_nov[0], pi_comp[0], int(a_rob[0]), int(a[0]),
                               I, eligible, pt, ct, lt, any_int)):
            cols[k].append(v)
        used += I
        any_int |= bool(I)
        p, r, _, contact, done = env.step(p, r, z, a, done, cfg)
        contact_any |= bool(contact[0])
        state = env.pack_state(p, r, z)
    A = env.A
    return EpisodeLog(
        state=np.asarray(cols["state"]).reshape(-1, 6), psi=np.asarray(cols["psi"]).reshape(-1, A, 3),
        pi_nov=np.asarray(cols["pi_nov"]).reshape(-1, A), pi_comp=np.asarray(cols["pi_comp"]).reshape(-1, A),
        a_robot=np.asarray(cols["a_robot"], dtype=np.int64), a_exec=np.asarray(cols["a_exec"], dtype=np.int64),
        I=np.asarray(cols["I"], dtype=np.int8), eligible=np.asarray(cols["eligible"], dtype=bool),
        p=np.asarray(cols["p"], dtype=np.float64), cost=np.asarray(cols["cost"], dtype=np.float64),
        lapse=np.asarray(cols["lapse"], dtype=bool), post_intervention=np.asarray(cols["post"], dtype=bool),
        reached=bool(done[0]), contact=contact_any, n_interventions=used,
        budget_hit=budget is not None and used >= budget)


def autonomous_outcomes(states0: np.ndarray, w: np.ndarray, robot_u: np.ndarray, cfg: EnvConfig
                        ) -> tuple[np.ndarray, np.ndarray]:
    """(reached, contact), each (B,) bool, of B robot-only rollouts from ``states0`` (B, 6) with
    per-row mixture weights ``w`` (B,) and uniforms ``robot_u`` (B, T): the same steps as
    ``run_episode(..., supervisor=None)`` row by row (its actions never depend on psi), batched and
    without psi. Every operation is row-wise elementwise IEEE arithmetic (no transcendental calls),
    so a row's result does not depend on the batch; finished rows are frozen by ``env.step``'s done
    mask and report no contact. Tested equal to ``run_episode`` (tests/test_simulate.py)."""
    state = np.asarray(states0, dtype=np.float64).reshape(-1, 6).copy()
    w = np.asarray(w, dtype=np.float64).reshape(-1, 1)
    robot_u = np.asarray(robot_u, dtype=np.float64).reshape(state.shape[0], -1)
    done = env.at_goal(state[:, 0:2], cfg)
    contact_any = np.zeros(state.shape[0], dtype=bool)
    for t in range(cfg.horizon_T):
        if done.all():
            break
        p, r, z = env.unpack_state(state)
        pi_nov, pi_comp = policies.reference_policies(p, z, cfg)
        a = policies.sample_action(policies.mixture(w, pi_comp, pi_nov), robot_u[:, t])
        p, r, _, contact, done = env.step(p, r, z, a, done, cfg)
        contact_any |= contact
        state = env.pack_state(p, r, z)
    return done.copy(), contact_any


def autonomous_outcome(state0: np.ndarray, w: float, robot_u: np.ndarray, cfg: EnvConfig) -> tuple[bool, bool]:
    """(reached, contact) of ONE robot-only rollout (``autonomous_outcomes`` with B = 1)."""
    reached, contact = autonomous_outcomes(np.asarray(state0)[None], np.array([w]), np.asarray(robot_u)[None], cfg)
    return bool(reached[0]), bool(contact[0])


# ----------------------------------------------------------------------------- streams
def _uniforms(unit: UnitConfig, component: str, *sub: int) -> np.ndarray:
    """(T,) uniforms from the keyed stream (component, *sub)."""
    return rng.stream(unit.master_entropy, unit.seed, component, *sub).random(unit.env.horizon_T)


def _initial(unit: UnitConfig, component: str, *sub: int) -> np.ndarray:
    return env.sample_initial(rng.stream(unit.master_entropy, unit.seed, component, *sub), unit.env)


def episode_streams(unit: UnitConfig, e: int, probe_slot: int | None) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(initial state, robot uniforms, supervisor uniforms) for training episode e.

    Probe episodes (probe_slot j) take the matched probe_init(j) / robot_probe(j) streams.
    """
    if probe_slot is None:
        s0, ru = _initial(unit, "train_init", e), _uniforms(unit, "robot_train", e)
    else:
        s0, ru = _initial(unit, "probe_init", probe_slot), _uniforms(unit, "robot_probe", probe_slot)
    return s0, ru, _uniforms(unit, "sup_train", e)


def probe_schedule(unit: UnitConfig) -> tuple[int, ...]:
    """Probe rounds of this seed (empty without probes)."""
    proto = unit.protocol
    return rng.probe_rounds(unit.master_entropy, unit.seed, proto.thirds) if proto.probes else ()


def shadow_rollouts(unit: UnitConfig) -> list[EpisodeLog]:
    """The J autonomous probe-policy shadow trajectories (identical across rounds and conditions)."""
    w = unit.protocol.probe_weight
    th = np.asarray(unit.env.theta_star)
    return [run_episode(_initial(unit, "eval_init", j), w, _uniforms(unit, "robot_eval", j), unit.env, th)
            for j in range(unit.protocol.n_eval_states)]


def _shadow_labels(unit: UnitConfig, sup: Supervisor, shadow: EpisodeLog, mu: tuple[np.ndarray, np.ndarray],
                   r: int, j: int):
    """Held-out labels of shadow state j in round r with the supervisor's CURRENT belief and latent
    state (fatigue cost). Reads ``sup`` only (``decide`` does not mutate it); the labels are never
    fed back: no ``sup.update``, no training row, no belief or n_prev change (DESIGN §0 condition 1)."""
    n_j = shadow.n
    lat = _uniforms(unit, "label_eval_latent", r, j)[:n_j] if sup.uses_latent else None
    return sup.decide(shadow.psi, *mu, _uniforms(unit, "label_eval", r, j)[:n_j], lat)


def _check(unit: UnitConfig) -> None:
    e, pr = unit.env, unit.protocol
    assert len(e.checkpoint_weights) == e.n_rounds, "one checkpoint weight per round"
    assert pr.n_eval_states == len(pr.eval_slots), "one eval slot per shadow state"
    for slots in (pr.probe_slots, pr.eval_slots):
        assert all(0 <= s < e.episodes_per_round for s in slots), "slots inside a round"
    if pr.probes:
        assert all(0 <= k < e.n_rounds for part in pr.thirds for k in part), "thirds inside rounds"
    b = unit.supervisor.budget
    assert b is None or b >= 0


# ----------------------------------------------------------------------------- main entry
def simulate(unit: UnitConfig) -> data.SimResult:
    """Generate one dataset (training decisions, shadow held-out set, trace and truth)."""
    _check(unit)
    cfg, sup_cfg, proto = unit.env, unit.supervisor, unit.protocol
    theta = np.asarray(cfg.theta_star, dtype=np.float64)
    epr, K = cfg.episodes_per_round, cfg.n_rounds * cfg.episodes_per_round
    prounds = probe_schedule(unit)
    sup = make_supervisor(sup_cfg, theta)
    shadows = shadow_rollouts(unit)
    shadow_mu = [(_mu(s.pi_nov, s.psi), _mu(s.pi_comp, s.psi)) for s in shadows]

    logs: list[EpisodeLog] = []
    pending: list[tuple[int, np.ndarray, float, np.ndarray]] = []   # (e, s0, w, robot_u) to roll out
    ep_round = np.repeat(np.arange(cfg.n_rounds), epr)
    ep_probe = np.zeros(K, dtype=bool)
    belief = np.empty(K)
    eval_rows: list[tuple[int, int, int]] = []          # (r, j, attach episode)
    eval_dec = []
    for e in range(K):
        r, pos = divmod(e, epr)
        if pos in proto.eval_slots:                     # shadow labels with the supervisor state at e
            j = proto.eval_slots.index(pos)
            eval_dec.append(_shadow_labels(unit, sup, shadows[j], shadow_mu[j], r, j))
            eval_rows.append((r, j, e))
        slot = proto.probe_slots.index(pos) if (r in prounds and pos in proto.probe_slots) else None
        ep_probe[e] = slot is not None
        s0, ru, su = episode_streams(unit, e, slot)
        lu = _uniforms(unit, "sup_latent", e) if sup.uses_latent else None
        w = proto.probe_weight if slot is not None else cfg.checkpoint_weights[r]
        belief[e] = sup.belief()
        log = run_episode(s0, w, ru, cfg, theta, sup, su, lu, sup_cfg.budget)
        logs.append(log)
        sup.update(log.outcome, log.n_interventions)
        if log.n_interventions:                         # else the executed rollout IS the autonomous one
            pending.append((e, s0, w, ru))

    # evaluation-only counterfactual, after the loop: nothing above can depend on it
    auto = [(g.reached, g.contact) for g in logs]
    if pending:
        reached, contact = autonomous_outcomes(np.stack([x[1] for x in pending]), np.array([x[2] for x in pending]),
                                               np.stack([x[3] for x in pending]), cfg)
        for (e, *_), a, c in zip(pending, reached, contact):
            auto[e] = (bool(a), bool(c))
    return _assemble(unit, logs, ep_round, ep_probe, belief, shadows, eval_rows, eval_dec, prounds, auto)


def _cat(logs: list[EpisodeLog], name: str) -> np.ndarray:
    return np.concatenate([getattr(g, name) for g in logs], axis=0)


def _assemble(unit, logs, ep_round, ep_probe, belief, shadows, eval_rows, eval_dec, prounds, auto) -> data.SimResult:
    cfg, sup_cfg = unit.env, unit.supervisor
    lens = np.array([g.n for g in logs])
    episode = np.repeat(np.arange(len(logs)), lens)
    t = np.concatenate([np.arange(n) for n in lens])
    eligible = _cat(logs, "eligible")
    is_probe = ep_probe[episode]
    feats = data.make_features(_cat(logs, "psi"), _cat(logs, "pi_nov"), _cat(logs, "pi_comp"),
                               episode=episode, round=ep_round[episode], t=t, eligible=eligible,
                               is_probe=is_probe)
    outcome = np.array([g.outcome for g in logs], dtype=np.int8)
    train = data.TrainingData(features=feats, I=_cat(logs, "I"), outcome=outcome, ep_round=ep_round,
                              ep_is_probe=ep_probe, n_rounds=cfg.n_rounds)
    data.validate_training(train)

    sh = [shadows[j] for _, j, _ in eval_rows]
    m_len = np.array([s.n for s in sh], dtype=np.int64)
    ev_state = np.concatenate([s.state for s in sh]).reshape(-1, 6)
    p_ev, _, z_ev = env.unpack_state(ev_state)
    ev_feats = data.make_features(
        np.concatenate([s.psi for s in sh]).reshape(-1, env.A, 3),
        np.concatenate([s.pi_nov for s in sh]).reshape(-1, env.A),
        np.concatenate([s.pi_comp for s in sh]).reshape(-1, env.A),
        episode=np.repeat([e for _, _, e in eval_rows], m_len).astype(np.int64),
        round=np.repeat([r for r, _, _ in eval_rows], m_len).astype(np.int64),
        t=np.concatenate([np.arange(n) for n in m_len]) if len(m_len) else np.zeros(0, np.int64),
        eligible=np.ones(int(m_len.sum()), dtype=bool), is_probe=np.ones(int(m_len.sum()), dtype=bool))
    eval_features = data.EvalFeatures(
        features=ev_feats, shadow_id=np.repeat([j for _, j, _ in eval_rows], m_len).astype(np.int64),
        recovery_state=env.recovery_state(p_ev, z_ev, cfg))

    def dcat(name: str, dtype) -> np.ndarray:
        return np.concatenate([getattr(d, name) for d in eval_dec]).astype(dtype) if eval_dec else np.zeros(0, dtype)

    eval_labels = data.EvalLabels(I=dcat("I", np.int8))
    post = _cat(logs, "post_intervention")
    trace = data.Trace(
        state=_cat(logs, "state"), a_robot=_cat(logs, "a_robot"), a_exec=_cat(logs, "a_exec"),
        post_intervention=post, matched_prefix=is_probe & ~post,
        ep_reached=np.array([g.reached for g in logs]), ep_contact=np.array([g.contact for g in logs]),
        ep_n_interventions=np.array([g.n_interventions for g in logs], dtype=np.int64),
        ep_budget_hit=np.array([g.budget_hit for g in logs]),
        ep_autonomous_reached=np.array([a for a, _ in auto], dtype=bool),
        ep_autonomous_contact=np.array([c for _, c in auto], dtype=bool),
        ep_autonomous_success=np.array([a and not c for a, c in auto], dtype=bool), eval_state=ev_state)
    truth = data.Truth(
        theta_star=np.asarray(cfg.theta_star, dtype=np.float64), beta=float(sup_cfg.beta), c=float(sup_cfg.c),
        belief_train=belief, p_train=_cat(logs, "p"), p_eval=dcat("p", np.float64),
        cost_train=_cat(logs, "cost"), cost_eval=dcat("cost", np.float64),
        lapse_train=_cat(logs, "lapse"), lapse_eval=dcat("lapse", bool),
        probe_rounds=np.asarray(prounds, dtype=np.int64), supervisor_kind=sup_cfg.kind)
    return data.SimResult(train=train, eval_features=eval_features, eval_labels=eval_labels,
                          trace=trace, truth=truth)
