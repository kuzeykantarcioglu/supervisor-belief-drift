import numpy as np
import pytest

from _synthetic import make_sim, tiny
from supervisor_belief_drift import data, model
from supervisor_belief_drift.config import EstimatorConfig
from supervisor_belief_drift.diagnostics import top2_gap
from supervisor_belief_drift.likelihood import (bernoulli_nll_terms, nll_grad, objective, param_names, prepare,
                                                recency_filter, softplus, spec_from_config, theta_of,
                                                train_logits)

CFG = EstimatorConfig()
BETA, C = 4.0, 0.5


def _spec(est, sim, tau=0.0, cfg=CFG):
    bt = sim.truth.belief_train if est == "D" else None
    return spec_from_config(est, BETA, C, cfg, tau=tau, belief_true=bt)


def _point(est, R, g):
    u = g.standard_normal(3) * 1.3
    return {"A": np.r_[u, 0.4], "B": np.r_[u, 0.4, 0.3 * g.standard_normal(R)],
            "C": np.r_[u, 0.35, 0.15], "D": u}[est]


def _fd_grad(f, x, h=1e-6):
    return np.array([(f(x + h * e) - f(x - h * e)) / (2 * h) for e in np.eye(x.size)])


@pytest.mark.parametrize("est", list("ABCD"))
@pytest.mark.parametrize("tau", [0.0, 0.05])
def test_gradient_matches_finite_differences(est, tau):
    sim = make_sim(1000, n_rounds=4, episodes_per_round=10, T=10, alpha=0.2, budget=4)
    P = prepare(sim.train)
    spec = _spec(est, sim, tau)
    g = np.random.default_rng(7)
    worst = 0.0
    for _ in range(4):
        x = _point(est, P.n_rounds, g)
        if tau == 0.0:  # stay away from argmax ties so the hard max is differentiable at x
            assert top2_gap(theta_of(x), P.psi).min() > 1e-4
        f, gr, _ = objective(x, P, spec)
        gn = _fd_grad(lambda y: objective(y, P, spec)[0], x)
        worst = max(worst, float(np.max(np.abs(gr - gn)) / max(1.0, np.max(np.abs(gn)))))
    assert worst < 1e-6, worst


def test_recency_filter_values_and_sensitivities():
    o = (np.random.default_rng(3).random(60) < 0.5).astype(np.int8)
    for b0, a in [(0.3, 0.2), (0.9, 0.0), (0.1, 1.0), (0.5, 0.05)]:
        b, db0, da = recency_filter(b0, a, o)
        assert np.array_equal(b, model.recency_path(b0, a, o))
        h = 1e-6
        fd0 = (model.recency_path(b0 + h, a, o) - model.recency_path(b0 - h, a, o)) / (2 * h)
        fda = (model.recency_path(b0, a + h, o) - model.recency_path(b0, a - h, o)) / (2 * h)
        assert np.allclose(db0, fd0, atol=1e-7) and np.allclose(da, fda, atol=1e-7)


def test_recency_filter_is_causal():
    o = (np.random.default_rng(4).random(40) < 0.5).astype(np.int8)
    base = recency_filter(0.3, 0.25, o)
    for k in range(o.size):
        f = o.copy()
        f[k:] = 1 - f[k:]
        new = recency_filter(0.3, 0.25, f)
        for a, b in zip(base, new):
            assert np.array_equal(a[: k + 1], b[: k + 1])


def test_ineligible_rows_do_not_affect_nll():
    sim = tiny(1001, budget=1, c=0.2)
    tr = sim.train
    f = tr.features
    assert (~f.eligible).sum() > 20
    psi = f.psi.copy()
    g = np.random.default_rng(0)
    psi[~f.eligible] = 50.0 * g.standard_normal(psi[~f.eligible].shape)
    f2 = data.make_features(psi, f.pi_nov, f.pi_comp, episode=f.episode, round=f.round, t=f.t,
                            eligible=f.eligible, is_probe=f.is_probe)
    tr2 = data.TrainingData(features=f2, I=tr.I, outcome=tr.outcome, ep_round=tr.ep_round,
                            ep_is_probe=tr.ep_is_probe, n_rounds=tr.n_rounds)
    data.validate_training(tr2)
    P1, P2 = prepare(tr), prepare(tr2)
    assert P1.n == int(f.eligible.sum()) and P1.n_total == f.n
    for est in "ABCD":
        x = _point(est, tr.n_rounds, np.random.default_rng(1))
        o1, g1, n1 = objective(x, P1, _spec(est, sim))
        o2, g2, n2 = objective(x, P2, _spec(est, sim))
        assert o1 == o2 and n1 == n2 and np.array_equal(g1, g2)


def test_matched_logits_equal_generator_logits():
    sim = tiny(1002)
    P = prepare(sim.train)
    b = sim.truth.belief_train
    f = sim.train.features
    want = model.intervention_logit(sim.truth.theta_star, f.psi, f.mu_nov, f.mu_comp, b[f.episode], BETA, C)
    got = train_logits(np.asarray(sim.truth.theta_star), P, _spec("D", sim))
    assert np.array_equal(got, want[f.eligible])


def test_stationary_nested_in_per_round_and_dynamic():
    sim = tiny(1003, alpha=0.3)
    P = prepare(sim.train)
    u = np.array([0.6, -0.9, 0.4])
    for b in (0.0, 0.37, 1.0):
        oA, _, nA = objective(np.r_[u, b], P, _spec("A", sim))
        oB, _, nB = objective(np.r_[u, b, np.zeros(P.n_rounds)], P, _spec("B", sim))
        oC, _, nC = objective(np.r_[u, b, 0.0], P, _spec("C", sim))
        assert oA == oB and nA == nB
        assert nA == nC
        # C's objective differs from A's only by the weak prior on alpha evaluated at alpha = 0
        alpha_prior = 0.5 * (0.0 - CFG.belief_prior_mean) ** 2 / CFG.belief_prior_sd ** 2
        assert oC - oA == pytest.approx(alpha_prior, abs=1e-9)


def test_nll_is_scale_invariant_and_stable():
    sim = tiny(1004)
    P = prepare(sim.train)
    spec = _spec("C", sim)
    x = np.r_[0.3, 0.8, -0.2, 0.4, 0.1]
    n1, _ = nll_grad(x, P, spec)
    n2, _ = nll_grad(np.r_[5.0 * x[:3], x[3:]], P, spec)
    assert n1 == pytest.approx(n2, rel=1e-12)
    z = np.array([-800.0, -30.0, 0.0, 30.0, 800.0])
    assert np.all(np.isfinite(softplus(z)))
    assert np.allclose(bernoulli_nll_terms(z, np.array([0, 0, 1, 1, 1.0])), [0, np.log1p(np.exp(-30)),
                       np.log(2), np.log1p(np.exp(-30)), 0.0], atol=1e-12)


def test_param_names_and_spec_guards():
    assert param_names("B", 3) == ["u0", "u1", "u2", "b", "gamma_0", "gamma_1", "gamma_2"]
    assert param_names("C", 3) == ["u0", "u1", "u2", "b0", "alpha"]
    with pytest.raises(ValueError):
        spec_from_config("A", 1.0, 0.5, CFG, belief_true=np.zeros(3))
    with pytest.raises(ValueError):
        spec_from_config("D", 1.0, 0.5, CFG)
