"""Simulator tests. Tiny configs use pilot seeds; the two full-size datasets use pilot seed 1000."""
from dataclasses import fields, is_dataclass, replace

import numpy as np
import pytest
from scipy.special import expit

from supervisor_belief_drift import data, env, model, rng
from supervisor_belief_drift import simulate as S
from supervisor_belief_drift.config import EnvConfig, ProtocolConfig, SupervisorConfig, UnitConfig

TINY_ENV = EnvConfig(n_rounds=4, episodes_per_round=6, checkpoint_weights=(0.0, 1 / 3, 2 / 3, 1.0))
TINY_PROTO = ProtocolConfig(thirds=((0, 1), (2,), (3,)), probe_slots=(1, 4), eval_slots=(2, 5), n_eval_states=2)


def tiny(seed=1001, probes=False, **sup) -> UnitConfig:
    return UnitConfig(env=TINY_ENV, supervisor=SupervisorConfig(**sup),
                      protocol=replace(TINY_PROTO, probes=probes), seed=seed)


def arrays(obj, prefix=""):
    """Flatten a (nested) result dataclass into {name: value}."""
    out = {}
    for f in fields(obj):
        v = getattr(obj, f.name)
        if is_dataclass(v):
            out.update(arrays(v, prefix + f.name + "."))
        else:
            out[prefix + f.name] = v
    return out


def ep_rows(res, e):
    return np.flatnonzero(res.train.features.episode == e)


@pytest.fixture(scope="module")
def full_pair():
    sup = SupervisorConfig(kind="recency", b0=0.2, alpha=0.3)
    base = UnitConfig(supervisor=sup, seed=1000)
    return S.simulate(base), S.simulate(replace(base, protocol=ProtocolConfig(probes=True)))


# ----------------------------------------------------------------------------- basic contract
def test_determinism_bit_identical():
    u = tiny(kind="lapse", budget=3, probes=True)
    a, b = arrays(S.simulate(u)), arrays(S.simulate(u))
    assert a.keys() == b.keys()
    for k in a:
        if isinstance(a[k], np.ndarray):
            assert a[k].dtype == b[k].dtype and np.array_equal(a[k], b[k], equal_nan=a[k].dtype.kind == "f"), k
        else:
            assert a[k] == b[k], k


def test_shapes_and_validation():
    res = S.simulate(tiny(probes=True, kind="betabern"))
    data.validate_training(res.train)
    data.validate_features(res.eval_features.features)
    K, N, M = res.train.n_episodes, res.train.features.n, res.eval_features.features.n
    assert K == 24 and res.train.n_rounds == 4
    tr, th = res.trace, res.truth
    assert tr.state.shape == (N, 6) and tr.a_robot.shape == tr.a_exec.shape == (N,)
    assert th.belief_train.shape == (K,) and th.p_train.shape == th.cost_train.shape == (N,)
    assert th.p_eval.shape == th.cost_eval.shape == th.lapse_eval.shape == res.eval_labels.I.shape == (M,)
    assert tr.eval_state.shape == (M, 6) and res.eval_features.shadow_id.shape == (M,)
    assert res.train.I.dtype == np.int8 and res.train.outcome.dtype == np.int8
    assert np.all(res.train.features.t <= TINY_ENV.horizon_T - 1)


def test_no_truth_fields_in_training_data():
    assert {f.name for f in fields(data.TrainingData)} == {"features", "I", "outcome", "ep_round", "ep_is_probe",
                                                           "n_rounds"}
    assert {f.name for f in fields(data.DecisionFeatures)} == {
        "psi", "action_mask", "pi_nov", "pi_comp", "mu_nov", "mu_comp", "episode", "round", "t", "eligible", "is_probe"}
    res = S.simulate(tiny(kind="recency", alpha=0.3, b0=0.2))
    train = arrays(res.train)
    for k, v in train.items():
        if isinstance(v, np.ndarray) and v.dtype.kind == "f":
            for secret in (res.truth.belief_train, res.truth.p_train):
                assert v.shape != secret.shape or not np.array_equal(v, secret), k


# ----------------------------------------------------------------------------- dynamics / outcome
def test_replay_outcome_and_intervention_execution():
    res = S.simulate(tiny(kind="recency", b0=0.0, budget=4))
    f, tr, cfg = res.train.features, res.trace, TINY_ENV
    theta = np.asarray(cfg.theta_star)
    greedy = model.greedy_action(theta, f.psi)
    assert np.array_equal(tr.a_exec, np.where(res.train.I == 1, greedy, tr.a_robot))
    for e in range(res.train.n_episodes):
        rows = ep_rows(res, e)
        p, r, z = env.unpack_state(tr.state[rows[:1]])
        done, contact_any = np.zeros(1, bool), False
        for n in rows:
            assert np.array_equal(env.pack_state(p, r, z)[0], tr.state[n])
            p, r, _, c, done = env.step(p, r, z, tr.a_exec[n:n + 1], done, cfg)
            contact_any |= bool(c[0])
        assert tr.ep_reached[e] == bool(done[0]) and tr.ep_contact[e] == contact_any
        assert res.train.outcome[e] == int(tr.ep_reached[e] and not tr.ep_contact[e])
        assert len(rows) == cfg.horizon_T or tr.ep_reached[e]        # stops only at goal or T
        I = res.train.I[rows]
        assert tr.ep_n_interventions[e] == I.sum()
        assert np.array_equal(tr.post_intervention[rows], np.cumsum(I) - I > 0)
    assert 0 < res.train.outcome.sum() < res.train.n_episodes


def test_budget_eligibility():
    for budget in (0, 1, 3):
        res = S.simulate(tiny(kind="recency", b0=0.0, budget=budget))
        f, I, tr = res.train.features, res.train.I, res.trace
        assert np.all(I[~f.eligible] == 0) and np.all(res.truth.p_train[~f.eligible] == 0)
        for e in range(res.train.n_episodes):
            rows = ep_rows(res, e)
            used_before = np.cumsum(I[rows]) - I[rows]
            assert np.array_equal(f.eligible[rows], used_before < budget)
            assert I[rows].sum() <= budget
            assert tr.ep_budget_hit[e] == (I[rows].sum() >= budget)
        assert (~f.eligible).any()
    res = S.simulate(tiny(kind="recency", b0=0.0, budget=None))
    assert res.train.features.eligible.all() and not res.trace.ep_budget_hit.any()


# ----------------------------------------------------------------------------- generator = shared primitives
@pytest.mark.parametrize("sup", [dict(kind="recency", b0=0.2, alpha=0.3), dict(kind="betabern", b0=0.5, strength=2.0)])
def test_p_train_matches_shared_primitive_and_uniforms(sup):
    u = tiny(**sup)
    res = S.simulate(u)
    f, th = res.train.features, res.truth
    want = model.intervention_prob(th.theta_star, f.psi, f.mu_nov, f.mu_comp, th.belief_train[f.episode],
                                   u.supervisor.beta, u.supervisor.c)
    assert np.array_equal(th.p_train[f.eligible], want[f.eligible])
    U = np.concatenate([rng.stream(u.master_entropy, u.seed, "sup_train", e).random(u.env.horizon_T)[:len(ep_rows(res, e))]
                        for e in range(res.train.n_episodes)])
    assert np.array_equal(res.train.I, (U < th.p_train).astype(np.int8))
    assert np.all(th.cost_train == u.supervisor.c) and not th.lapse_train.any()


def test_beliefs_update_after_every_episode_including_probes():
    u = tiny(probes=True, kind="recency", b0=0.2, alpha=0.3)
    res = S.simulate(u)
    o, b = res.train.outcome, res.truth.belief_train
    assert np.array_equal(b, model.recency_path(0.2, 0.3, o))
    probe_eps = np.flatnonzero(res.train.ep_is_probe)
    assert len(probe_eps) == 3 * 2
    for e in probe_eps:
        assert b[e + 1] == pytest.approx(0.7 * b[e] + 0.3 * o[e])
    assert not np.allclose(b, model.recency_path(0.2, 0.3, np.where(res.train.ep_is_probe, 1 - o, o)))
    bb = S.simulate(tiny(probes=True, kind="betabern", b0=0.5, strength=2.0))
    assert np.array_equal(bb.truth.belief_train, model.betabern_path(0.5, 2.0, bb.train.outcome))


# ----------------------------------------------------------------------------- probes and CRN (full size)
def test_probe_schedule(full_pair):
    noprobe, probe = full_pair
    cfg, proto = EnvConfig(), ProtocolConfig()
    assert noprobe.train.n_episodes == probe.train.n_episodes == 200
    assert noprobe.truth.probe_rounds.size == 0 and not noprobe.train.ep_is_probe.any()
    pr = probe.truth.probe_rounds
    assert len(pr) == 3 and all(pr[i] in proto.thirds[i] for i in range(3))
    assert tuple(pr) == rng.probe_rounds(20261128, 1000, proto.thirds)
    want = np.zeros(200, bool)
    for r in pr:
        want[r * 20 + np.array(proto.probe_slots)] = True
    assert np.array_equal(probe.train.ep_is_probe, want)
    tr, f = probe.trace, probe.train.features
    theta = np.asarray(cfg.theta_star)
    for j, slot in enumerate(proto.probe_slots):
        eps = [r * 20 + slot for r in pr]
        starts = [tr.state[ep_rows(probe, e)[0]] for e in eps]
        assert all(np.array_equal(s, starts[0]) for s in starts)
        auto = S.run_episode(S._initial(UnitConfig(seed=1000), "probe_init", j), proto.probe_weight,
                             S._uniforms(UnitConfig(seed=1000), "robot_probe", j), cfg, theta)
        for e in eps:
            rows = ep_rows(probe, e)
            m = rows[tr.matched_prefix[rows]]
            assert len(m) >= 1 and np.array_equal(f.t[m], np.arange(len(m)))
            assert np.array_equal(tr.state[m], auto.state[:len(m)])
            assert np.array_equal(tr.a_robot[m], auto.a_robot[:len(m)])
            assert np.array_equal(f.psi[m], auto.psi[:len(m)])
    assert np.array_equal(tr.matched_prefix, f.is_probe & ~tr.post_intervention)


def test_common_random_numbers_across_arms(full_pair):
    noprobe, probe = full_pair
    e0 = int(probe.truth.probe_rounds[0]) * 20 + ProtocolConfig().probe_slots[0]
    n0 = ep_rows(noprobe, e0)[0]
    assert ep_rows(probe, e0)[0] == n0
    for name, a in arrays(noprobe.train.features).items():
        assert np.array_equal(a[:n0], getattr(probe.train.features, name.split(".")[-1])[:n0]), name
    assert np.array_equal(noprobe.train.I[:n0], probe.train.I[:n0])
    assert np.array_equal(noprobe.train.outcome[:e0], probe.train.outcome[:e0])
    assert np.array_equal(noprobe.truth.belief_train[:e0 + 1], probe.truth.belief_train[:e0 + 1])
    # ordinary-slot initial states are identical everywhere
    for e in np.flatnonzero(~probe.train.ep_is_probe):
        assert np.array_equal(noprobe.trace.state[ep_rows(noprobe, e)[0]], probe.trace.state[ep_rows(probe, e)[0]])
    # and the probe arm's beliefs eventually differ (alpha > 0)
    assert not np.array_equal(noprobe.truth.belief_train, probe.truth.belief_train)


# ----------------------------------------------------------------------------- shadow held-out set
def test_shadow_eval_identical_across_rounds_and_conditions():
    conds = [tiny(kind="recency", b0=0.2, alpha=0.3), tiny(kind="recency", b0=0.8, alpha=0.05, budget=1),
             tiny(kind="betabern", strength=20.0), tiny(kind="threshold_fatigue"), tiny(kind="lapse"),
             tiny(kind="recency", b0=0.2, alpha=0.3, probes=True)]
    res = [S.simulate(u) for u in conds]
    ref = res[0]
    ef = ref.eval_features
    for other in res[1:]:
        o = other.eval_features
        assert np.array_equal(other.trace.eval_state, ref.trace.eval_state)
        for name in ("psi", "pi_nov", "pi_comp", "episode", "round", "t", "eligible"):
            assert np.array_equal(getattr(o.features, name), getattr(ef.features, name)), name
        assert np.array_equal(o.shadow_id, ef.shadow_id) and np.array_equal(o.recovery_state, ef.recovery_state)
    R, epr = TINY_ENV.n_rounds, TINY_ENV.episodes_per_round
    blocks = np.split(ref.trace.eval_state, R)
    assert all(np.array_equal(b, blocks[0]) for b in blocks)
    u0 = conds[0]
    th = np.asarray(TINY_ENV.theta_star)
    for j, slot in enumerate(TINY_PROTO.eval_slots):
        auto = S.run_episode(S._initial(u0, "eval_init", j), TINY_PROTO.probe_weight, S._uniforms(u0, "robot_eval", j),
                             TINY_ENV, th)
        for r in range(R):
            m = (ef.shadow_id == j) & (ef.features.round == r)
            assert np.array_equal(ref.trace.eval_state[m], auto.state)
            assert np.all(ef.features.episode[m] == r * epr + slot)
    assert ef.features.eligible.all() and ef.features.is_probe.all()
    assert np.array_equal(ef.recovery_state, env.recovery_state(ref.trace.eval_state[:, :2],
                                                                ref.trace.eval_state[:, 4:], TINY_ENV))


def test_shadow_labels_use_attach_episode_belief():
    u = tiny(kind="recency", b0=0.2, alpha=0.3)
    res = S.simulate(u)
    ef, th = res.eval_features.features, res.truth
    p = model.intervention_prob(th.theta_star, ef.psi, ef.mu_nov, ef.mu_comp, th.belief_train[ef.episode], 10.0, 0.5)
    assert np.array_equal(th.p_eval, p)
    U = np.empty(ef.n)
    for r in range(TINY_ENV.n_rounds):
        for j in range(TINY_PROTO.n_eval_states):
            m = np.flatnonzero((ef.round == r) & (res.eval_features.shadow_id == j))
            U[m] = rng.stream(u.master_entropy, u.seed, "label_eval", r, j).random(TINY_ENV.horizon_T)[:len(m)]
    assert np.array_equal(res.eval_labels.I, (U < th.p_eval).astype(np.int8))
    # labels change with the belief, trajectories do not
    other = S.simulate(tiny(kind="recency", b0=0.9, alpha=0.0))
    assert not np.array_equal(other.truth.p_eval, th.p_eval)


# ----------------------------------------------------------------------------- robustness supervisors
def test_threshold_fatigue_in_simulation():
    u = tiny(kind="threshold_fatigue", fatigue_kappa=5.0)
    res = S.simulate(u)
    f, th, tr = res.train.features, res.truth, res.trace
    n_prev = np.concatenate([[0], np.cumsum(tr.ep_n_interventions)[:-1]])
    c_ep = 0.5 * (1 + 5.0 * n_prev / 100)
    assert np.allclose(th.cost_train, c_ep[f.episode])
    dl = model.delta(th.theta_star, f.psi, f.mu_nov, f.mu_comp, th.belief_train[f.episode])
    assert np.array_equal(res.train.I, (dl > th.cost_train).astype(np.int8))
    assert np.array_equal(th.p_train, res.train.I.astype(float))
    assert np.array_equal(th.belief_train, model.betabern_path(0.5, 2.0, res.train.outcome))
    ev = res.eval_features.features
    assert np.allclose(th.cost_eval, c_ep[ev.episode])
    dle = model.delta(th.theta_star, ev.psi, ev.mu_nov, ev.mu_comp, th.belief_train[ev.episode])
    assert np.array_equal(res.eval_labels.I, (dle > th.cost_eval).astype(np.int8))
    assert np.ptp(c_ep) > 0


def test_lapse_in_simulation():
    u = tiny(kind="lapse", lapse_eps=0.3, budget=5)
    res = S.simulate(u)
    f, th = res.train.features, res.truth
    assert np.all(res.train.I[th.lapse_train] == 0) and not th.lapse_train[~f.eligible].any()
    assert f.eligible[th.lapse_train].all()                       # lapses are not flagged as ineligible
    lat = np.concatenate([rng.stream(u.master_entropy, u.seed, "sup_latent", e).random(30)[:len(ep_rows(res, e))]
                          for e in range(res.train.n_episodes)])
    assert np.array_equal(th.lapse_train, (lat < 0.3) & f.eligible)
    sig = expit(10.0 * (model.delta(th.theta_star, f.psi, f.mu_nov, f.mu_comp, th.belief_train[f.episode]) - 0.5))
    assert np.allclose(th.p_train[f.eligible], 0.7 * sig[f.eligible])
    assert th.lapse_eval.any() and np.all(res.eval_labels.I[th.lapse_eval] == 0)
