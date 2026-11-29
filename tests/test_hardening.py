"""Regression tests added by the integrator after the Phase 1-2 code review (mutations M1-M4, M15).

They pin the confidence levels behind the confirmatory H1/H3 rules, the BCa formula, and the
fatigue bookkeeping across probe episodes.
"""
import dataclasses

import numpy as np
import pytest
from scipy import stats as sps

from supervisor_belief_drift import config as C
from supervisor_belief_drift import stats
from supervisor_belief_drift.simulate import simulate

ME = 20261128


def _skewed(n=20, seed=3):
    return np.random.default_rng(seed).lognormal(0.0, 1.0, n) - 1.0


def test_h1_uses_95_percentile_intervals_on_shared_indices():
    g = np.random.default_rng(0)
    nll_a, nll_c = g.normal(1.0, 0.1, 20), g.normal(0.9, 0.1, 20)
    cos_a, cos_c = g.normal(0.99, 0.01, 20), g.normal(0.995, 0.01, 20)
    res = stats.h1_decision(nll_a, nll_c, cos_a, cos_c, master_entropy=ME, comparison_id=7, n_boot=4000)
    idx = stats.bootstrap_indices(ME, 20, 7, 4000)
    for key, d in (("nll", nll_a - nll_c), ("cos", cos_c - cos_a)):
        want = np.quantile(d[idx].mean(1), [0.025, 0.975])
        assert np.allclose(res["intervals"][key]["percentile"], want)
        assert res["intervals"][key]["level"] == 0.95


def test_h3_uses_90_percentile_intervals_on_shared_indices():
    g = np.random.default_rng(1)
    cell = {k: g.normal(0.5, 0.01, 20) for k in ("nll_a", "nll_c", "cos_a", "cos_c")}
    res = stats.h3_decision({"x": cell}, master_entropy=ME, comparison_id=9, n_boot=4000)
    idx = stats.bootstrap_indices(ME, 20, 9, 4000)
    d = cell["nll_a"] - cell["nll_c"]
    assert np.allclose(res["intervals"]["x/nll"]["percentile"], np.quantile(d[idx].mean(1), [0.05, 0.95]))
    assert res["intervals"]["x/nll"]["level"] == 0.90


def test_bca_matches_scipy_on_skewed_data():
    d = _skewed()
    idx = stats.bootstrap_indices(ME, d.size, 11, 50_000)
    ours = stats.paired_bootstrap(d, idx, 0.95).bca
    ref = sps.bootstrap((d,), np.mean, confidence_level=0.95, n_resamples=50_000, method="BCa",
                        random_state=np.random.default_rng(0)).confidence_interval
    assert abs(ours[0] - ref.low) < 0.03 and abs(ours[1] - ref.high) < 0.06
    perc = stats.paired_bootstrap(d, idx, 0.95).percentile
    assert ours[0] > perc[0]  # right-skewed data: BCa shifts the interval to the right


@pytest.mark.parametrize("probes", [False, True])
def test_fatigue_cost_counts_all_previous_interventions_including_probes(probes):
    env = dataclasses.replace(C.EnvConfig(), n_rounds=3, episodes_per_round=8,
                              checkpoint_weights=(0.0, 0.5, 1.0))
    proto = C.ProtocolConfig(probes=probes, thirds=((0,), (1,), (2,)), probe_slots=(1, 5),
                             n_eval_states=2, eval_slots=(2, 6))
    sup = C.SupervisorConfig(kind="threshold_fatigue", b0=0.5, fatigue_kappa=0.5, c=0.3)
    sim = simulate(C.UnitConfig(env=env, supervisor=sup, protocol=proto, seed=1003))
    n_ep = sim.trace.ep_n_interventions
    prev = np.concatenate([[0], np.cumsum(n_ep)[:-1]])
    want_ep = sup.c * (1.0 + sup.fatigue_kappa * prev / 100.0)
    ep = sim.train.features.episode
    assert np.allclose(sim.truth.cost_train, want_ep[ep])
    if probes:
        assert sim.train.ep_is_probe.any() and n_ep[sim.train.ep_is_probe].sum() > 0
    # shadow labels use the fatigue state at their attachment episode
    assert np.allclose(sim.truth.cost_eval, want_ep[sim.eval_features.features.episode])
