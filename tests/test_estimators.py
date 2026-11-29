import dataclasses
import inspect
import json

import numpy as np
import pytest

from _synthetic import make_sim, tiny
from supervisor_belief_drift import data, diagnostics as dg, estimators as est, model
from supervisor_belief_drift.config import EstimatorConfig
from supervisor_belief_drift.likelihood import objective, prepare, spec_from_config
from supervisor_belief_drift.metrics import angle_deg, cosine

CFG = EstimatorConfig()
FAST = EstimatorConfig(n_starts=4, maxiter=200)
BETA, C = 4.0, 0.5


def fit_all(sim, cfg=FAST):
    tr = sim.train
    return {"A": est.fit_stationary(tr, BETA, C, cfg), "B": est.fit_per_round(tr, BETA, C, cfg),
            "C": est.fit_dynamic(tr, BETA, C, cfg),
            "D": est.fit_oracle(tr, sim.truth.belief_train, BETA, C, cfg)}


@pytest.fixture(scope="module")
def recovery():
    """Well-conditioned matched recency dataset: 200 episodes x 30 decisions = 6000 decisions."""
    sim = make_sim(1000, b0=0.2, alpha=0.1)
    return sim, est.fit_dynamic(sim.train, BETA, C, CFG)


# ----------------------------------------------------------------------------- data access
def test_signatures_admit_no_truth():
    for fn in (est.fit_stationary, est.fit_per_round, est.fit_dynamic):
        assert list(inspect.signature(fn).parameters) == ["train", "beta", "c", "cfg"]
    assert list(inspect.signature(est.fit_oracle).parameters) == ["train", "belief_true", "beta", "c", "cfg"]
    sim = tiny(1000)
    for fn in (est.fit_stationary, est.fit_per_round, est.fit_dynamic):
        for bad in (sim, sim.truth, sim.trace, sim.eval_labels, sim.eval_features):
            with pytest.raises(TypeError):
                fn(bad, BETA, C, FAST)
        with pytest.raises(TypeError):
            fn(sim.train, BETA, C, FAST, belief_true=sim.truth.belief_train)
        with pytest.raises(TypeError):
            fn(sim.train, np.array([BETA]), C, FAST)
        with pytest.raises(TypeError):
            fn(sim.train, sim.truth, C, FAST)
    with pytest.raises(TypeError):
        est.fit_oracle(sim.train, sim.truth, BETA, C, FAST)
    with pytest.raises(ValueError):
        est.fit_oracle(sim.train, sim.truth.belief_train[:-1], BETA, C, FAST)


def test_fits_bit_identical_when_labels_trace_truth_perturbed():
    sim = tiny(1001, alpha=0.3)
    base = {k: v.to_dict() for k, v in fit_all(sim).items()}
    g = np.random.default_rng(5)
    t = sim.truth
    pert = dataclasses.replace(
        sim,
        eval_labels=data.EvalLabels(I=(1 - sim.eval_labels.I).astype(np.int8)),
        trace=dataclasses.replace(sim.trace, a_exec=g.integers(0, 4, sim.trace.a_exec.shape)),
        truth=dataclasses.replace(t, theta_star=-t.theta_star, p_eval=g.random(t.p_eval.shape),
                                  p_train=g.random(t.p_train.shape), beta=99.0, c=-3.0))
    again = {k: v.to_dict() for k, v in fit_all(pert).items()}
    assert again == base
    assert json.dumps(base, allow_nan=False)  # records are strict-JSON serialisable
    # determinism of repeated fits
    assert {k: v.to_dict() for k, v in fit_all(sim).items()} == base


def test_predict_rejects_truth_for_a_to_c_and_requires_it_for_d():
    sim = tiny(1002)
    fits = fit_all(sim)
    for k in "ABC":
        with pytest.raises(ValueError):
            est.predict_logit(fits[k], sim.eval_features, sim.train, belief_true=sim.truth.belief_train)
    with pytest.raises(ValueError):
        est.predict_logit(fits["D"], sim.eval_features, sim.train)
    with pytest.raises(TypeError):
        est.predict_logit(fits["A"], sim.eval_labels, sim.train)


# ----------------------------------------------------------------------------- starts / selection
def test_starts_identical_across_estimators():
    s = est.start_grid(16)
    assert len(s) == 16 and len({(x["b0"], x["alpha"]) for x in s}) == 16
    assert np.allclose(np.linalg.norm(est.fibonacci_sphere(16), axis=1), 1.0)
    for i, st in enumerate(s):
        xa, xb, xc, xd = (est.initial_point(e, st, 3) for e in "ABCD")
        assert np.array_equal(xa[:3], xd) and np.array_equal(xb[:4], xa) and np.array_equal(xc[:4], xa)
        assert np.all(xb[4:] == 0.0) and xc[4] == st["alpha"]
    assert est.start_grid(16)[3]["u"].tolist() == s[3]["u"].tolist()


def test_selection_is_min_objective_lowest_index():
    sim = tiny(1003)
    for f in fit_all(sim).values():
        objs = np.array([s["objective"] for s in f.starts])
        best = f.diagnostics["best_start"]
        assert best == int(np.flatnonzero(objs <= objs.min() + est.SELECT_TIE_TOL)[0])
        assert f.objective == objs[best]
        assert np.allclose(f.theta, f.starts[best]["theta"]) and np.isclose(np.linalg.norm(f.theta), 1.0)


# ----------------------------------------------------------------------------- recovery
def test_recovery_on_well_conditioned_recency_data(recovery):
    sim, f = recovery
    assert f.converged
    assert cosine(f.theta, sim.truth.theta_star) > 0.99
    assert abs(f.params["b0"] - 0.2) < 0.15
    assert abs(f.params["alpha"] - 0.1) < 0.05
    sa = f.diagnostics["start_agreement"]
    assert sa["n_within_tol"] == 16 and sa["max_angle_within_tol_deg"] < 0.5
    assert len(f.diagnostics["modes"]) == 1
    assert f.diagnostics["clarke"]["clarke_inf"] < 1e-2


def test_dynamic_prediction_is_causal_in_training_outcomes():
    sim = tiny(1004, alpha=0.3)
    f = est.fit_dynamic(sim.train, BETA, C, FAST)
    z = est.predict_logit(f, sim.eval_features, sim.train)
    ep = sim.eval_features.features.episode
    for k in (0, 3, 11, 19):
        o = sim.train.outcome.copy()
        o[k:] = 1 - o[k:]
        tr2 = dataclasses.replace(sim.train, outcome=o)
        z2 = est.predict_logit(f, sim.eval_features, tr2)
        keep = ep <= k
        assert np.array_equal(z[keep], z2[keep])


def test_prediction_formulas():
    sim = tiny(1005)
    fits = fit_all(sim)
    f = sim.eval_features.features
    ev = sim.eval_features

    def base(fit, b):
        return BETA * (model.delta(fit.theta, f.psi, f.mu_nov, f.mu_comp, b) - C)

    assert np.allclose(est.predict_logit(fits["A"], ev, sim.train), base(fits["A"], fits["A"].params["b"]))
    assert np.allclose(est.predict_logit(fits["B"], ev, sim.train),
                       base(fits["B"], fits["B"].params["b"]) + fits["B"].params["gamma"][f.round])
    bC = model.recency_path(fits["C"].params["b0"], fits["C"].params["alpha"], sim.train.outcome)[f.episode]
    assert np.allclose(est.predict_logit(fits["C"], ev, sim.train), base(fits["C"], bC))
    assert np.allclose(est.predict_logit(fits["D"], ev, sim.train, sim.truth.belief_train),
                       base(fits["D"], sim.truth.belief_train[f.episode]))


def test_two_stage_smoothed_fit_polishes_to_hard_max():
    sim = make_sim(1006, n_rounds=4, episodes_per_round=10, T=15)
    hard = est.fit_stationary(sim.train, BETA, C, FAST)
    smooth = est.fit_stationary(sim.train, BETA, C, dataclasses.replace(FAST, tau=0.05))
    assert all("smoothed" in s for s in smooth.starts)
    assert smooth.diagnostics["tau"] == 0.05
    P = prepare(sim.train)
    hard_spec = spec_from_config("A", BETA, C, FAST, tau=0.0)
    assert smooth.objective == pytest.approx(objective(np.asarray(smooth.diagnostics["x_best"]), P, hard_spec)[0])
    assert angle_deg(hard.theta, smooth.theta) < 1.0


# ----------------------------------------------------------------------------- diagnostics
def test_profiles_fisher_and_geometry(recovery):
    sim, f = recovery
    tr = sim.train
    b0g = [0.1, f.params["b0"], 0.5]
    ag = [0.0, f.params["alpha"], 0.3]
    prof = dg.profile_nll(tr, BETA, C, CFG, b0g, ag, f.theta)
    nll = np.asarray(prof["nll"])
    assert np.unravel_index(np.argmin(nll), nll.shape) == (1, 1)
    assert nll[1, 1] == pytest.approx(f.nll, abs=1e-3)
    gc = dg.profile_theta_great_circle(f, tr, CFG, angles_deg=[-5.0, -1.0, 0.0, 1.0, 5.0])
    assert int(np.argmin(gc["nll"])) == 2
    fis = f.diagnostics["fisher"]
    assert fis["names"] == ["theta_t1", "theta_t2", "b0", "alpha"]
    assert min(fis["eigvals"]) > 0 and min(fis["belief_efficient_eigvals"]) > 0
    rep = dg.feature_geometry_report(tr.features, theta=f.theta)
    assert len(rep["action_diff_singular_values"]) == 3 and rep["action_diff_condition"] < 10
    assert 0.0 <= rep["gap_frac_negative"] <= 1.0


def test_mode_clusters_and_clarke_on_constructed_cases():
    starts = [{"objective": 1.0, "theta": [1, 0, 0]}, {"objective": 1.0 + 1e-4, "theta": [np.cos(0.03), np.sin(0.03), 0]},
              {"objective": 3.0, "theta": [0, 1, 0]}, {"objective": 0.5, "theta": [-1, 0, 0]}]
    modes = dg.mode_clusters(starts, 5.0)
    assert [m["start_indices"] for m in modes] == [[3], [0, 1], [2]]
    assert modes[1]["objective_gap"] == 0.5 and modes[1]["angle_to_best_deg"] == pytest.approx(180.0)
    agree = dg.start_agreement(starts, 3, tol=1e-3)
    assert agree["n_within_tol"] == 1
    assert dg.at_bound_flags({"b0": 0.0, "alpha": 0.3}) == ["b0"]
    # Clarke: at a point with an exact 2-way tie in one decision the min-norm subgradient can be
    # smaller than the first-argmax gradient but never larger.
    sim = tiny(1007)
    P = prepare(sim.train)
    spec = spec_from_config("D", BETA, C, FAST, belief_true=sim.truth.belief_train)
    th = np.array([1.0, 0.2, 0.1])
    n0 = 0
    a, b = np.argsort(-(P.psi[n0] @ th))[:2]
    d = P.psi[n0, a] - P.psi[n0, b]
    th = th - d * (th @ d) / (d @ d)        # project onto the tie plane of decision 0
    cl = dg.clarke_stationarity(th, P, spec, tie_tol=1e-9)
    assert cl["n_tied"] >= 1 and cl["clarke_inf"] <= cl["grad_inf"] + 1e-12
