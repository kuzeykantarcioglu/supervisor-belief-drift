"""Estimators A-D: multi-start penalised maximum likelihood (docs/DESIGN.md §5.3).

    A fit_stationary(train, beta, c, cfg)              constant belief b
    B fit_per_round(train, beta, c, cfg)               b + ridge round intercepts gamma_r
    C fit_dynamic(train, beta, c, cfg)                 recency path from (b0, alpha) on train.outcome
    D fit_oracle(train, belief_true, beta, c, cfg)     true belief path (belief oracle, NOT reward oracle)

A-C accept a ``TrainingData`` and scalars only; anything else (Truth, Trace, EvalLabels, SimResult,
arrays for beta/c) raises TypeError, so ground truth cannot reach them. ``beta`` and ``c`` are the
ASSUMED values. Every fit runs the same deterministic starts (Fibonacci-sphere directions x fixed
(b0, alpha) grid, no RNG), L-BFGS-B with [0, 1] boxes on belief parameters, and selects the start
with the lowest training objective (ties within 1e-9 -> lowest start index). Truth is never used.

If cfg.tau > 0 each start is first fitted with tau-logsumexp smoothing and then polished with the
hard max; selection uses the hard-max objective. Prediction always uses the hard max.
"""
from __future__ import annotations

import numbers
from dataclasses import dataclass, field, replace

import numpy as np
from scipy.optimize import minimize

from . import diagnostics as dg
from . import model
from .config import EstimatorConfig
from .data import DecisionFeatures, EvalFeatures, TrainingData
from .likelihood import (BELIEF_PARAMS, Estimator, ObjectiveSpec, Prepared, objective, param_bounds,
                         param_names, prepare, spec_from_config, theta_of, train_logits)

B0_GRID: tuple[float, ...] = (0.125, 0.375, 0.625, 0.875)
ALPHA_GRID: tuple[float, ...] = (0.02, 0.08, 0.2, 0.5)
SELECT_TIE_TOL = 1e-9
START_AGREEMENT_TOL = 1e-3
MODE_SEPARATION_DEG = 5.0
CLARKE_TIE_TOL = 1e-4
CLARKE_CONVERGED_TOL = 1e-3   # clarke_inf below this also counts as converged (kinks stop L-BFGS-B)
LBFGSB_OPTIONS = dict(ftol=1e-12, gtol=1e-6, maxcor=20)
MAX_PASSES = 3                # L-BFGS-B passes per start (renormalise u / fresh memory between passes)
RADIAL_TOL = 1e-4             # | |u| - 1 | accepted without another pass


@dataclass
class FitResult:
    """One estimator fit. ``objective``/``nll`` are training sums over eligible decisions."""

    estimator: str
    theta: np.ndarray                  # (3,) unit norm
    params: dict                       # A/B: b (+ gamma (R,)); C: b0, alpha; D: {}
    objective: float                   # penalised training objective at the selected start
    nll: float                         # unpenalised training NLL (sum)
    beta_assumed: float
    c_assumed: float
    starts: list[dict] = field(default_factory=list)
    diagnostics: dict = field(default_factory=dict)
    converged: bool = False

    def to_dict(self) -> dict:
        """JSON-safe representation."""
        return _jsonable({"estimator": self.estimator, "theta": self.theta, "params": self.params,
                          "objective": self.objective, "nll": self.nll, "beta_assumed": self.beta_assumed,
                          "c_assumed": self.c_assumed, "starts": self.starts,
                          "diagnostics": self.diagnostics, "converged": self.converged})


def _jsonable(v):
    if isinstance(v, dict):
        return {str(k): _jsonable(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [_jsonable(x) for x in v]
    if isinstance(v, np.ndarray):
        return _jsonable(v.tolist())
    if isinstance(v, (np.bool_,)):
        return bool(v)
    if isinstance(v, np.integer):
        return int(v)
    if isinstance(v, np.floating):
        return float(v)
    return v


# ----------------------------------------------------------------------------- starts
def fibonacci_sphere(n: int) -> np.ndarray:
    """(n, 3) deterministic, near-uniform unit directions."""
    i = np.arange(n, dtype=np.float64) + 0.5
    polar = np.arccos(1.0 - 2.0 * i / n)
    azim = np.pi * (1.0 + 5.0 ** 0.5) * i
    return np.stack([np.cos(azim) * np.sin(polar), np.sin(azim) * np.sin(polar), np.cos(polar)], axis=1)


def start_grid(n_starts: int) -> list[dict]:
    """Start i: direction i of the Fibonacci sphere, b0 = B0_GRID[i % 4], alpha = ALPHA_GRID[(i // 4) % 4].
    Identical for all estimators and seeds (A and B use b = b0; B starts gamma = 0; D uses u only)."""
    dirs = fibonacci_sphere(n_starts)
    return [{"u": dirs[i], "b0": B0_GRID[i % len(B0_GRID)],
             "alpha": ALPHA_GRID[(i // len(B0_GRID)) % len(ALPHA_GRID)]} for i in range(n_starts)]


def initial_point(estimator: Estimator, start: dict, n_rounds: int) -> np.ndarray:
    u = np.asarray(start["u"], dtype=np.float64)
    if estimator == "A":
        return np.r_[u, start["b0"]]
    if estimator == "B":
        return np.r_[u, start["b0"], np.zeros(n_rounds)]
    if estimator == "C":
        return np.r_[u, start["b0"], start["alpha"]]
    return u.copy()


def unpack_params(estimator: Estimator, x: np.ndarray) -> dict:
    x = np.asarray(x, dtype=np.float64)
    out = {name: float(x[3 + k]) for k, name in enumerate(BELIEF_PARAMS[estimator])}
    if estimator == "B":
        out["gamma"] = x[4:].copy()
    return out


# ----------------------------------------------------------------------------- optimisation
def _lbfgsb(x0: np.ndarray, P: Prepared, spec: ObjectiveSpec, maxiter: int):
    """L-BFGS-B, then renormalise u and restart (at most MAX_PASSES passes in total).

    NLL is invariant to |u| and only the weak anchor curves the radial direction, so a pass can
    stop (relative-reduction test) with |u| far from 1. Renormalising leaves the NLL unchanged and
    strictly lowers the anchor penalty, after which the restart re-polishes the remaining params.
    A pass that ends abnormally (line search failing at a max kink) is also restarted with fresh
    L-BFGS memory. Each pass starts from the previous end point, so the objective never increases."""
    bnds = param_bounds(spec.estimator, P.n_rounds)
    x = np.asarray(x0, dtype=np.float64)
    nit = nfev = 0
    for npass in range(1, MAX_PASSES + 1):
        r = minimize(lambda v: objective(v, P, spec)[:2], x, jac=True, method="L-BFGS-B", bounds=bnds,
                     options=dict(maxiter=maxiter, **LBFGSB_OPTIONS))
        x = np.asarray(r.x, dtype=np.float64)
        nit += int(r.nit)
        nfev += int(r.nfev)
        nu = float(np.linalg.norm(x[:3]))
        if (r.success and abs(nu - 1.0) <= RADIAL_TOL) or npass == MAX_PASSES:
            break
        x = x.copy()
        x[:3] /= nu
    polished = False
    if not r.success and x.size > 3:
        x = _polish_nuisance(x, P, spec, bnds, maxiter)
        polished = True
    f, g, nll = objective(x, P, spec)
    rec = {"objective": float(f), "nll": float(nll), "success": bool(r.success), "status": int(r.status),
           "message": str(r.message), "nit": nit, "nfev": nfev, "passes": npass, "nuisance_polish": polished,
           "u_norm": float(np.linalg.norm(x[:3])), "projected_grad_inf": dg.projected_grad_inf(x, g, bnds)}
    return x, rec


def _polish_nuisance(x: np.ndarray, P: Prepared, spec: ObjectiveSpec, bnds, maxiter: int) -> np.ndarray:
    """Optimise x[3:] (beliefs, gamma) with u fixed. The objective is smooth in these coordinates,
    so this removes residual non-theta gradient left when a line search fails at a theta kink.
    Accepted only if it does not increase the objective."""
    u = x[:3].copy()

    def fun(v):
        f, g, _ = objective(np.concatenate([u, v]), P, spec)
        return f, g[3:]

    r = minimize(fun, x[3:], jac=True, method="L-BFGS-B", bounds=bnds[3:],
                 options=dict(maxiter=maxiter, **LBFGSB_OPTIONS))
    xn = np.concatenate([u, r.x])
    return xn if objective(xn, P, spec)[0] <= objective(x, P, spec)[0] else x


def _run_start(i: int, x0: np.ndarray, P: Prepared, spec: ObjectiveSpec, cfg: EstimatorConfig) -> tuple[np.ndarray, dict]:
    hard = replace(spec, tau=0.0)
    rec: dict = {"index": i, "x0": x0.tolist()}
    if spec.tau > 0.0:
        xs, rs = _lbfgsb(x0, P, spec, cfg.maxiter)
        rec["smoothed"] = {**rs, "x": xs.tolist(), "theta": theta_of(xs).tolist()}
        x0 = xs
    x, r = _lbfgsb(x0, P, hard, cfg.maxiter)
    rec.update(r)
    rec["x"] = x.tolist()
    rec["theta"] = theta_of(x).tolist()
    return x, rec


def _fit(estimator: Estimator, train: TrainingData, beta: float, c: float, cfg: EstimatorConfig,
         belief_true: np.ndarray | None = None) -> FitResult:
    P = prepare(train)
    if P.n == 0:
        raise ValueError("no eligible training decisions")
    spec = spec_from_config(estimator, beta, c, cfg, belief_true=belief_true)
    hard = replace(spec, tau=0.0)
    xs, starts = [], []
    for i, s in enumerate(start_grid(cfg.n_starts)):
        x, rec = _run_start(i, initial_point(estimator, s, P.n_rounds), P, spec, cfg)
        xs.append(x)
        starts.append(rec)
    objs = np.array([s["objective"] for s in starts])
    best = int(np.flatnonzero(objs <= objs.min() + SELECT_TIE_TOL)[0])
    xb = xs[best]
    theta = theta_of(xb)
    params = unpack_params(estimator, xb)
    clarke = dg.clarke_stationarity(xb, P, hard, CLARKE_TIE_TOL)
    z = train_logits(xb, P, hard)
    diag = {
        "x_best": xb.tolist(), "param_names": param_names(estimator, P.n_rounds),
        "u_norm": float(np.linalg.norm(xb[:3])), "best_start": best, "n_starts": len(starts),
        "tau": spec.tau, "n_total": P.n_total, "n_eligible": P.n,
        "nll_per_decision": float(starts[best]["nll"] / P.n),
        "start_agreement": dg.start_agreement(starts, best, START_AGREEMENT_TOL),
        "modes": dg.mode_clusters(starts, MODE_SEPARATION_DEG),
        "at_bound": dg.at_bound_flags(params),
        "near_tie_frac_1e-6": dg.near_tie_fraction(theta, P.psi, P.action_mask, 1e-6),
        "near_tie_frac_1e-4": dg.near_tie_fraction(theta, P.psi, P.action_mask, 1e-4),
        "clarke": clarke,
        "calibration": dg.training_calibration(z, P.I, P.round),
        "fisher": dg.observed_fisher(xb, P, hard),
    }
    converged = bool(np.isfinite(objs[best]) and (starts[best]["success"]
                                                 or clarke["clarke_inf"] <= CLARKE_CONVERGED_TOL))
    return FitResult(estimator=estimator, theta=theta, params=params, objective=float(objs[best]),
                     nll=float(starts[best]["nll"]), beta_assumed=float(beta), c_assumed=float(c),
                     starts=starts, diagnostics=diag, converged=converged)


# ----------------------------------------------------------------------------- public fits
def _check_inputs(train: object, beta: object, c: object, cfg: object) -> None:
    if not isinstance(train, TrainingData):
        raise TypeError(f"train must be TrainingData, got {type(train).__name__}")
    for name, v in (("beta", beta), ("c", c)):
        if isinstance(v, (bool, np.bool_)) or not isinstance(v, numbers.Real):
            raise TypeError(f"{name} must be a real scalar, got {type(v).__name__}")
        if not np.isfinite(float(v)):
            raise ValueError(f"{name} must be finite")
    if float(beta) <= 0:
        raise ValueError("beta must be > 0")
    if not isinstance(cfg, EstimatorConfig):
        raise TypeError(f"cfg must be EstimatorConfig, got {type(cfg).__name__}")


def fit_stationary(train: TrainingData, beta: float, c: float, cfg: EstimatorConfig) -> FitResult:
    """Estimator A: shared theta and one constant belief b in [0, 1]."""
    _check_inputs(train, beta, c, cfg)
    return _fit("A", train, beta, c, cfg)


def fit_per_round(train: TrainingData, beta: float, c: float, cfg: EstimatorConfig) -> FitResult:
    """Estimator B: shared theta, b in [0, 1] and round intercepts gamma_r ~ N(0, cfg.sigma_gamma^2)."""
    _check_inputs(train, beta, c, cfg)
    return _fit("B", train, beta, c, cfg)


def fit_dynamic(train: TrainingData, beta: float, c: float, cfg: EstimatorConfig) -> FitResult:
    """Estimator C: theta and recency (b0, alpha) in [0, 1]^2 filtered causally over train.outcome."""
    _check_inputs(train, beta, c, cfg)
    return _fit("C", train, beta, c, cfg)


def fit_oracle(train: TrainingData, belief_true: np.ndarray, beta: float, c: float,
               cfg: EstimatorConfig) -> FitResult:
    """Estimator D (belief oracle): theta only; beliefs are the supplied (K,) true path
    (Truth.belief_train). It is NOT a reward oracle and is exposed to beta/c mismatch."""
    _check_inputs(train, beta, c, cfg)
    if not isinstance(belief_true, np.ndarray):
        raise TypeError("belief_true must be the (K,) ndarray Truth.belief_train, not "
                        f"{type(belief_true).__name__}")
    bt = np.asarray(belief_true, dtype=np.float64)
    if bt.shape != (train.n_episodes,) or not np.all(np.isfinite(bt)):
        raise ValueError(f"belief_true must be finite with shape ({train.n_episodes},)")
    return _fit("D", train, beta, c, cfg, belief_true=bt)


# ----------------------------------------------------------------------------- prediction
def logits_on(fit: FitResult, features: DecisionFeatures, outcome: np.ndarray,
              belief_true: np.ndarray | None = None) -> np.ndarray:
    """(n,) hard-max logits on any DecisionFeatures whose ``episode`` indexes training episodes.

    A: b; B: b + gamma[round]; C: recency path from (b0, alpha) on the TRAINING ``outcome``, so
    the belief at episode e uses o_<e only; D: belief_true[episode]."""
    e = fit.estimator
    if (e == "D") != (belief_true is not None):
        raise ValueError("belief_true is required for D and forbidden for A-C")
    ep = np.asarray(features.episode)
    if e in ("A", "B"):
        b = np.full(features.n, fit.params["b"])
    elif e == "C":
        b = model.recency_path(fit.params["b0"], fit.params["alpha"], outcome)[ep]
    else:
        b = np.asarray(belief_true, dtype=np.float64)[ep]
    z = model.intervention_logit(fit.theta, features.psi, features.mu_nov, features.mu_comp, b,
                                 fit.beta_assumed, fit.c_assumed, features.action_mask)
    if e == "B":
        z = z + np.asarray(fit.params["gamma"])[np.asarray(features.round)]
    return z


def predict_logit(fit: FitResult, eval: EvalFeatures, train: TrainingData,
                  belief_true: np.ndarray | None = None) -> np.ndarray:
    """(M,) held-out logits (all rows; metrics mask ineligible ones).

    ``eval.features.episode`` is the attachment training episode e. B uses the same-round
    intercept gamma[round] (fit on training data only). ``belief_true`` is accepted for D only."""
    if not isinstance(eval, EvalFeatures):
        raise TypeError(f"eval must be EvalFeatures, got {type(eval).__name__}")
    if not isinstance(train, TrainingData):
        raise TypeError(f"train must be TrainingData, got {type(train).__name__}")
    ep = np.asarray(eval.features.episode)
    if ep.size and (ep.min() < 0 or ep.max() >= train.n_episodes):
        raise ValueError("eval attachment episodes must index training episodes")
    return logits_on(fit, eval.features, train.outcome, belief_true)


FITTERS = {"A": fit_stationary, "B": fit_per_round, "C": fit_dynamic}

__all__ = ["FitResult", "fit_stationary", "fit_per_round", "fit_dynamic", "fit_oracle", "predict_logit",
           "logits_on", "start_grid", "fibonacci_sphere", "initial_point", "unpack_params", "FITTERS",
           "B0_GRID", "ALPHA_GRID"]
