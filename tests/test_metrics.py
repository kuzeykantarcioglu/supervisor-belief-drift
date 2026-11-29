import dataclasses

import numpy as np
import pytest
from scipy.special import expit

from _synthetic import tiny
from supervisor_belief_drift import data, metrics as mt
from supervisor_belief_drift.estimators import FitResult

E0, E1 = np.array([1.0, 0.0, 0.0]), np.array([0.0, 1.0, 0.0])


def _psi(qstar_rows, qhat_rows):
    """psi whose feature 0 gives Q* (theta* = e0) and feature 1 gives Q_hat (theta_hat = e1)."""
    qs, qh = np.asarray(qstar_rows, float), np.asarray(qhat_rows, float)
    return np.stack([qs, qh, np.zeros_like(qs)], axis=-1)


def test_ranking_accuracy_tie_conventions():
    # state 0: Q* = [3,1,1] -> pair (1,2) is a true tie and excluded; Q_hat = [1,1,0]:
    #   pair (0,1) predicted tie -> 0.5; pair (0,2) agrees -> 1
    # state 1: Q* = [0,1,2], Q_hat = [2,1,0] -> all three pairs reversed -> 0
    psi = _psi([[3, 1, 1], [0, 1, 2]], [[1, 1, 0], [2, 1, 0]])
    assert mt.ranking_accuracy(E1, E0, psi, mask=np.array([True, False])) == pytest.approx(0.75)
    assert mt.ranking_accuracy(E1, E0, psi) == pytest.approx(1.5 / 5)
    assert mt.ranking_accuracy(E0, E0, psi) == 1.0
    # an unavailable action drops its pairs: only (0,1) remains in state 0 -> 0.5
    am = np.array([[True, True, False], [True, True, True]])
    assert mt.ranking_accuracy(E1, E0, psi, action_mask=am, mask=np.array([True, False])) == pytest.approx(0.5)
    # all-tied true values -> no valid pair
    assert np.isnan(mt.ranking_accuracy(E1, E0, _psi([[1, 1, 1]], [[0, 1, 2]])))


def test_decision_regret_normalised_with_ties_and_masks():
    # state 0: Q_hat ties actions 0 and 1 -> mean Q* = 2; (3 - 2) / (3 - 1) = 0.5
    # state 1: Q_hat picks action 2, the true worst -> regret 1
    # state 2: Q* constant -> undefined, skipped
    psi = _psi([[3, 1, 1], [5, 4, 0], [2, 2, 2]], [[1, 1, 0], [0, 0, 9], [1, 0, 0]])
    assert mt.decision_regret(E1, E0, psi) == pytest.approx(0.75)
    assert mt.decision_regret(E1, E0, psi, mask=np.array([True, False, True])) == pytest.approx(0.5)
    assert mt.decision_regret(E0, E0, psi) == 0.0
    # masking action 2 in state 1: Q_hat argmax among {0, 1} is a tie -> mean Q* 4.5; (5-4.5)/(5-4)
    am = np.array([[True] * 3, [True, True, False], [True] * 3])
    assert mt.decision_regret(E1, E0, psi, action_mask=am, mask=np.array([False, True, False])) == pytest.approx(0.5)
    assert np.isnan(mt.decision_regret(E1, E0, psi, mask=np.array([False, False, True])))


def test_probability_metrics_and_masks():
    z = np.array([0.0, 2.0, -1.0, 30.0])
    I = np.array([1, 0, 0, 1])
    m = np.array([True, True, True, False])
    want_nll = np.mean([np.log(2), np.log1p(np.exp(2.0)), np.log1p(np.exp(-1.0))])
    assert mt.nll(z, I, m) == pytest.approx(want_nll)
    assert mt.brier(z, I, m) == pytest.approx(np.mean([0.25, expit(2.0) ** 2, expit(-1.0) ** 2]))
    p = np.array([0.5, 0.3, 0.9, 0.2])
    q = expit(z)
    kl = p * np.log(p / q) + (1 - p) * np.log((1 - p) / (1 - q))
    assert mt.excess_nll(z, p, m) == pytest.approx(kl[m].mean())
    assert mt.excess_nll(np.log(p / (1 - p)), p) == pytest.approx(0.0, abs=1e-12)
    assert np.isfinite(mt.nll(np.array([-1e4, 1e4]), np.array([0, 1])))
    assert mt.bernoulli_entropy(np.array([0.0, 1.0])).tolist() == [0.0, 0.0]


def test_cosine_and_angle():
    assert mt.cosine([1, 0, 0], [3, 0, 0]) == pytest.approx(1.0)
    assert mt.angle_deg([1, 0, 0], [0, 2, 0]) == pytest.approx(90.0)
    assert mt.angle_deg([1, 0, 0], [-1, 0, 0]) == pytest.approx(180.0)
    assert mt.angle_deg([1, 0, 0], [1, 1e-9, 0]) == pytest.approx(np.degrees(1e-9), rel=1e-6)


def _true_oracle_fit(sim):
    return FitResult(estimator="D", theta=np.asarray(sim.truth.theta_star), params={}, objective=0.0, nll=0.0,
                     beta_assumed=sim.truth.beta, c_assumed=sim.truth.c, converged=True)


def test_evaluate_at_truth_and_eligibility():
    sim = tiny(1000)
    row = mt.evaluate(_true_oracle_fit(sim), sim.eval_features, sim.eval_labels, sim.truth, sim.train)
    assert row["cosine"] == pytest.approx(1.0) and row["angle_deg"] == pytest.approx(0.0, abs=1e-6)
    assert row["ranking_accuracy"] == 1.0 and row["regret"] == 0.0
    assert row["excess_nll"] == pytest.approx(0.0, abs=1e-12)   # logits equal the generator's
    assert row["nll"] == pytest.approx(row["nll_true_p"], abs=1e-12)
    assert row["n_eval_eligible"] == sim.eval_features.features.n
    # marking rows ineligible and flipping their labels leaves metrics over the rest unchanged
    f = sim.eval_features.features
    elig = np.ones(f.n, bool)
    elig[::3] = False
    f2 = dataclasses.replace(f, eligible=elig)
    I2 = sim.eval_labels.I.copy()
    I2[~elig] = 1 - I2[~elig]
    ev2 = dataclasses.replace(sim.eval_features, features=f2)
    row2 = mt.evaluate(_true_oracle_fit(sim), ev2, data.EvalLabels(I=I2), sim.truth, sim.train)
    z = np.log(sim.truth.p_eval / (1 - sim.truth.p_eval))
    assert row2["n_eval_eligible"] == int(elig.sum())
    assert row2["nll"] == pytest.approx(mt.nll(z, sim.eval_labels.I, elig), abs=1e-12)
