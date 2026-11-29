"""Synthetic SimResult builder for evaluation-layer tests (NOT the planar-push simulator).

Features are Gaussian psi(s, a) per decision; the reference policies are a fixed novice vector and a
competent softmax over a noisy copy of theta*. Labels come from the shared model primitives, so in
the matched case the estimator likelihood is correctly specified. Seeds default to the pilot range.
"""
from __future__ import annotations

import numpy as np
from scipy.special import softmax

from supervisor_belief_drift import data, model

THETA_STAR = np.array([2.0, 2.0, 1.0]) / 3.0


def make_sim(seed: int = 1000, *, n_rounds: int = 10, episodes_per_round: int = 20, T: int = 30,
             A: int = 6, beta: float = 4.0, c: float = 0.5, supervisor: str = "recency", b0: float = 0.2,
             alpha: float = 0.3, strength: float = 2.0, budget: int | None = None, n_eval: int = 5,
             psi_scale=(1.0, 0.7, 0.4), theta_star: np.ndarray = THETA_STAR,
             success_lo: float = 0.1, success_hi: float = 0.9) -> data.SimResult:
    """Build a self-consistent SimResult with K = R*E training episodes of T decisions each."""
    g = np.random.default_rng(seed)
    th = np.asarray(theta_star, dtype=np.float64)
    th = th / np.linalg.norm(th)
    R, E = n_rounds, episodes_per_round
    K = R * E
    scale = np.asarray(psi_scale, dtype=np.float64)
    pn_vec = g.dirichlet(np.full(A, 2.0))
    th_c = th + 0.25 * g.standard_normal(3)
    th_c /= np.linalg.norm(th_c)

    def refs(psi: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        pi_nov = np.broadcast_to(pn_vec, psi.shape[:-1]).copy()
        pi_comp = softmax((psi @ th_c) / 0.3, axis=-1)
        return pi_nov, pi_comp

    # ---- training
    psi = g.standard_normal((K, T, A, 3)) * scale
    p_succ = np.repeat(np.linspace(success_lo, success_hi, R), E)
    outcome = (g.random(K) < p_succ).astype(np.int8)
    if supervisor == "recency":
        belief = model.recency_path(b0, alpha, outcome)
    elif supervisor == "betabern":
        belief = model.betabern_path(b0, strength, outcome)
    else:
        raise ValueError(supervisor)
    pi_nov, pi_comp = refs(psi)
    N = K * T
    ep = np.repeat(np.arange(K), T)
    rnd = ep // E
    f_all = data.make_features(psi.reshape(N, A, 3), pi_nov.reshape(N, A), pi_comp.reshape(N, A),
                               episode=ep, round=rnd, t=np.tile(np.arange(T), K),
                               eligible=np.ones(N, bool), is_probe=np.zeros(N, bool))
    p = model.intervention_prob(th, f_all.psi, f_all.mu_nov, f_all.mu_comp, belief[ep], beta, c)
    u = g.random(N)
    I = np.zeros(N, np.int8)
    elig = np.ones(N, bool)
    for k in range(K):
        used = 0
        for t in range(T):
            n = k * T + t
            if budget is not None and used >= budget:
                elig[n] = False
                continue
            I[n] = u[n] < p[n]
            used += int(I[n])
    f_train = data.make_features(f_all.psi, f_all.pi_nov, f_all.pi_comp, episode=ep, round=rnd,
                                 t=f_all.t, eligible=elig, is_probe=np.zeros(N, bool))
    train = data.TrainingData(features=f_train, I=I, outcome=outcome, ep_round=np.arange(K) // E,
                              ep_is_probe=np.zeros(K, bool), n_rounds=R)

    # ---- shadow held-out episodes: identical trajectories every round, attached at fixed slots
    slots = np.array([(2 + 4 * j) % E for j in range(n_eval)])
    psi_e = g.standard_normal((n_eval, T, A, 3)) * scale
    pn_e, pc_e = refs(psi_e)
    M = R * n_eval * T
    att = (np.arange(R)[:, None] * E + slots[None, :])                        # (R, J)
    e_ep = np.repeat(att.reshape(-1), T)
    e_rnd = np.repeat(np.repeat(np.arange(R), n_eval), T)
    tile = lambda x: np.broadcast_to(x, (R,) + x.shape).reshape((M,) + x.shape[2:])
    f_eval = data.make_features(tile(psi_e), tile(pn_e), tile(pc_e), episode=e_ep, round=e_rnd,
                                t=np.tile(np.arange(T), R * n_eval), eligible=np.ones(M, bool),
                                is_probe=np.zeros(M, bool))
    p_eval = model.intervention_prob(th, f_eval.psi, f_eval.mu_nov, f_eval.mu_comp, belief[e_ep], beta, c)
    I_eval = (g.random(M) < p_eval).astype(np.int8)
    rec_state = tile(g.random((n_eval, T)) < 0.3)
    eval_features = data.EvalFeatures(features=f_eval, shadow_id=np.tile(np.repeat(np.arange(n_eval), T), R),
                                      recovery_state=rec_state)
    truth = data.Truth(theta_star=th, beta=float(beta), c=float(c), belief_train=belief,
                       p_train=np.where(elig, p, 0.0), p_eval=p_eval, cost_train=np.full(N, float(c)),
                       cost_eval=np.full(M, float(c)), lapse_train=np.zeros(N, bool),
                       lapse_eval=np.zeros(M, bool), probe_rounds=np.zeros(0, np.int64),
                       supervisor_kind=supervisor)
    trace = data.Trace(state=np.zeros((N, 6)), a_robot=np.zeros(N, np.int64), a_exec=np.zeros(N, np.int64),
                       post_intervention=np.zeros(N, bool), matched_prefix=np.zeros(N, bool),
                       ep_reached=outcome.astype(bool), ep_contact=np.zeros(K, bool),
                       ep_n_interventions=np.bincount(ep, weights=I, minlength=K).astype(np.int64),
                       ep_budget_hit=np.zeros(K, bool), ep_autonomous_reached=outcome.astype(bool),
                       ep_autonomous_contact=np.zeros(K, bool), ep_autonomous_success=outcome.astype(bool),
                       eval_state=np.zeros((M, 6)))
    return data.SimResult(train=train, eval_features=eval_features, eval_labels=data.EvalLabels(I=I_eval),
                          trace=trace, truth=truth)


def tiny(seed: int = 1000, **kw) -> data.SimResult:
    """Small dataset (4 rounds x 5 episodes x 8 steps = 160 decisions, 4 actions) for fast unit tests."""
    base = dict(n_rounds=4, episodes_per_round=5, T=8, A=4, n_eval=2)
    base.update(kw)
    return make_sim(seed, **base)
