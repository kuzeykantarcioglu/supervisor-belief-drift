"""Shared intervention-model primitives used by BOTH the generator and the estimators.

Keeping one implementation guarantees that, in matched cells, the generator's logit equals the
estimator's logit at the true parameters (tested in tests/test_model.py and the integration tests).

    Q_theta(s, a)   = theta . psi(s, a)
    Delta(theta,b,s) = max_a Q_theta(s,a) - sum_a pi_b(a|s) Q_theta(s,a),
    pi_b            = b pi_comp + (1 - b) pi_nov
                    = max_a theta.psi_a - theta.mu_nov - b theta.(mu_comp - mu_nov)
    P(I = 1)        = sigmoid(beta (Delta - c))
"""
from __future__ import annotations

import numpy as np
from scipy.special import expit


def q_values(theta: np.ndarray, psi: np.ndarray, action_mask: np.ndarray | None = None) -> np.ndarray:
    """(..., A) action values; unavailable actions get -inf."""
    q = psi @ np.asarray(theta, dtype=np.float64)
    if action_mask is not None:
        q = np.where(action_mask, q, -np.inf)
    return q


def greedy_action(theta: np.ndarray, psi: np.ndarray, action_mask: np.ndarray | None = None) -> np.ndarray:
    """argmax_a Q_theta with the lowest-index tie-break (np.argmax convention)."""
    return np.argmax(q_values(theta, psi, action_mask), axis=-1)


def delta(theta: np.ndarray, psi: np.ndarray, mu_nov: np.ndarray, mu_comp: np.ndarray,
          b: np.ndarray | float, action_mask: np.ndarray | None = None) -> np.ndarray:
    """Expected value of taking over, Delta(theta, b, s), vectorised over decisions. Always >= 0."""
    theta = np.asarray(theta, dtype=np.float64)
    qmax = q_values(theta, psi, action_mask).max(axis=-1)
    q_nov = mu_nov @ theta
    q_comp = mu_comp @ theta
    return qmax - q_nov - np.asarray(b, dtype=np.float64) * (q_comp - q_nov)


def intervention_logit(theta, psi, mu_nov, mu_comp, b, beta: float, c, action_mask=None) -> np.ndarray:
    return beta * (delta(theta, psi, mu_nov, mu_comp, b, action_mask) - c)


def intervention_prob(theta, psi, mu_nov, mu_comp, b, beta: float, c, action_mask=None) -> np.ndarray:
    return expit(intervention_logit(theta, psi, mu_nov, mu_comp, b, beta, c, action_mask))


def recency_path(b0: float, alpha: float, outcome: np.ndarray) -> np.ndarray:
    """Causal recency beliefs: b[0] = b0, b[k+1] = (1-alpha) b[k] + alpha o[k]. Returns (K,), b[k] uses o[<k]."""
    outcome = np.asarray(outcome, dtype=np.float64)
    b = np.empty(outcome.shape[0], dtype=np.float64)
    cur = float(b0)
    for k in range(outcome.shape[0]):
        b[k] = cur
        cur = (1.0 - alpha) * cur + alpha * outcome[k]
    return b


def betabern_path(m0: float, strength: float, outcome: np.ndarray) -> np.ndarray:
    """Beta-Bernoulli posterior mean before each episode: (s m0 + sum_{j<k} o_j) / (s + k)."""
    outcome = np.asarray(outcome, dtype=np.float64)
    k = np.arange(outcome.shape[0], dtype=np.float64)
    prev = np.concatenate([[0.0], np.cumsum(outcome)[:-1]]) if outcome.size else outcome
    return (strength * m0 + prev) / (strength + k)
