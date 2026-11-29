"""Per-seed evaluation metrics (docs/DESIGN.md §5.2).

All decision-level metrics are means over ELIGIBLE held-out decisions. ``evaluate`` is the only
function in the package that reads ``EvalLabels`` or ``Truth`` (besides the oracle's belief input).

Tie conventions (TIE_TOL = 1e-9 on action-value differences):
  * ranking_accuracy: unordered action pairs (both available) with |Q*(a) - Q*(a')| > TIE_TOL,
    pooled over states; a pair scores 1 if sign(Q_hat diff) == sign(Q* diff), 0.5 if
    |Q_hat diff| <= TIE_TOL, else 0.
  * decision_regret: the learner picks uniformly from its TIE_TOL-argmax set of Q_hat;
    reg(s) = [max Q*(s) - mean_{a in argmax_hat} Q*(s,a)] / (max Q*(s) - min Q*(s)) over available
    actions; states with max Q* - min Q* <= TIE_TOL have undefined normalised regret and are skipped.
"""
from __future__ import annotations

import numpy as np
from scipy.special import expit, xlog1py, xlogy

from . import model
from .data import EvalFeatures, EvalLabels, TrainingData, Truth
from .estimators import FitResult, predict_logit

TIE_TOL = 1e-9


def _mask(n: int, mask: np.ndarray | None) -> np.ndarray:
    return np.ones(n, dtype=bool) if mask is None else np.asarray(mask, dtype=bool)


def _mean(v: np.ndarray) -> float:
    return float(np.mean(v)) if v.size else float("nan")


def nll(z: np.ndarray, I: np.ndarray, mask: np.ndarray | None = None) -> float:
    """Mean softplus(z) - I z (nats per decision)."""
    m = _mask(z.shape[0], mask)
    z, y = np.asarray(z, dtype=np.float64)[m], np.asarray(I, dtype=np.float64)[m]
    return _mean(np.logaddexp(0.0, z) - y * z)


def bernoulli_entropy(p: np.ndarray) -> np.ndarray:
    p = np.asarray(p, dtype=np.float64)
    return -(xlogy(p, p) + xlog1py(1.0 - p, -p))


def cross_entropy(z: np.ndarray, p_true: np.ndarray, mask: np.ndarray | None = None) -> float:
    """Mean softplus(z) - p z: expected NLL under the generator's probability."""
    m = _mask(z.shape[0], mask)
    z, p = np.asarray(z, dtype=np.float64)[m], np.asarray(p_true, dtype=np.float64)[m]
    return _mean(np.logaddexp(0.0, z) - p * z)


def excess_nll(z: np.ndarray, p_true: np.ndarray, mask: np.ndarray | None = None) -> float:
    """Mean KL(Bern(p*) || Bern(sigmoid z)) = cross_entropy - mean H(p*) >= 0."""
    m = _mask(z.shape[0], mask)
    return cross_entropy(z, p_true, m) - _mean(bernoulli_entropy(np.asarray(p_true)[m]))


def brier(z: np.ndarray, I: np.ndarray, mask: np.ndarray | None = None) -> float:
    m = _mask(z.shape[0], mask)
    return _mean((expit(np.asarray(z, dtype=np.float64)[m]) - np.asarray(I, dtype=np.float64)[m]) ** 2)


def cosine(a: np.ndarray, b: np.ndarray) -> float:
    a = np.asarray(a, dtype=np.float64)
    b = np.asarray(b, dtype=np.float64)
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))


def angle_deg(a: np.ndarray, b: np.ndarray) -> float:
    """Angle in degrees, atan2(|a x b|, a.b): accurate for small angles where arccos(cos) is not."""
    a = np.asarray(a, dtype=np.float64)
    b = np.asarray(b, dtype=np.float64)
    return float(np.degrees(np.arctan2(np.linalg.norm(np.cross(a, b)), a @ b)))


def ranking_accuracy(theta_hat: np.ndarray, theta_star: np.ndarray, psi: np.ndarray,
                     action_mask: np.ndarray | None = None, mask: np.ndarray | None = None,
                     tie_tol: float = TIE_TOL) -> float:
    """Pairwise action-ranking accuracy (module docstring conventions); nan if no valid pair."""
    m = _mask(psi.shape[0], mask)
    psi = np.asarray(psi, dtype=np.float64)[m]
    A = psi.shape[1]
    avail = np.ones(psi.shape[:2], dtype=bool) if action_mask is None else np.asarray(action_mask, bool)[m]
    qs, qh = psi @ np.asarray(theta_star, float), psi @ np.asarray(theta_hat, float)
    i, j = np.triu_indices(A, 1)
    ds, dh = qs[:, i] - qs[:, j], qh[:, i] - qh[:, j]
    valid = (np.abs(ds) > tie_tol) & avail[:, i] & avail[:, j]
    score = np.where(np.abs(dh) <= tie_tol, 0.5, (np.sign(dh) == np.sign(ds)).astype(np.float64))
    return float(score[valid].mean()) if valid.any() else float("nan")


def decision_regret(theta_hat: np.ndarray, theta_star: np.ndarray, psi: np.ndarray,
                    action_mask: np.ndarray | None = None, mask: np.ndarray | None = None,
                    tie_tol: float = TIE_TOL) -> float:
    """Mean normalised regret of acting greedily on Q_hat (module docstring); nan if no state."""
    m = _mask(psi.shape[0], mask)
    psi = np.asarray(psi, dtype=np.float64)[m]
    am = None if action_mask is None else np.asarray(action_mask, bool)[m]
    qs = model.q_values(theta_star, psi, am)
    qh = model.q_values(theta_hat, psi, am)
    pick = qh >= qh.max(axis=1, keepdims=True) - tie_tol
    if am is not None:
        pick &= am
    qmax = qs.max(axis=1)
    qmin = np.where(np.isfinite(qs), qs, np.inf).min(axis=1)
    val = np.where(pick, qs, 0.0).sum(axis=1) / pick.sum(axis=1)
    rng = qmax - qmin
    ok = rng > tie_tol
    return _mean((qmax[ok] - val[ok]) / rng[ok])


def evaluate(fit: FitResult, eval_features: EvalFeatures, eval_labels: EvalLabels, truth: Truth,
             train: TrainingData) -> dict:
    """Per-seed metric row for one fit. The only place labels and truth are read."""
    f = eval_features.features
    bt = truth.belief_train if fit.estimator == "D" else None
    z = predict_logit(fit, eval_features, train, belief_true=bt)
    m = np.asarray(f.eligible, dtype=bool)
    I = np.asarray(eval_labels.I, dtype=np.float64)
    p = np.asarray(truth.p_eval, dtype=np.float64)
    th, ts = fit.theta, np.asarray(truth.theta_star, dtype=np.float64)
    rec = m & np.asarray(eval_features.recovery_state, dtype=bool)
    am = f.action_mask
    return {
        "estimator": fit.estimator,
        "nll": nll(z, I, m),
        "excess_nll": excess_nll(z, p, m),
        "cross_entropy_true_p": cross_entropy(z, p, m),
        "nll_true_p": _mean(-(xlogy(I, p) + xlog1py(1.0 - I, -p))[m]),
        "brier": brier(z, I, m),
        "cosine": cosine(th, ts),
        "angle_deg": angle_deg(th, ts),
        "ranking_accuracy": ranking_accuracy(th, ts, f.psi, am, m),
        "regret": decision_regret(th, ts, f.psi, am, m),
        "regret_recovery": decision_regret(th, ts, f.psi, am, rec),
        "mean_pred_rate": float(expit(z[m]).mean()) if m.any() else float("nan"),
        "mean_label_rate": float(I[m].mean()) if m.any() else float("nan"),
        "n_eval": int(f.n), "n_eval_eligible": int(m.sum()), "n_recovery": int(rec.sum()),
        "converged": bool(fit.converged),
    }


__all__ = ["nll", "excess_nll", "cross_entropy", "bernoulli_entropy", "brier", "cosine", "angle_deg",
           "ranking_accuracy", "decision_regret", "evaluate", "TIE_TOL"]
