"""Penalised Bernoulli likelihood and analytic gradients for estimators A-D (docs/DESIGN.md §5.3).

Values of Delta and of the recency belief path come from ``model`` (shared with the generator);
this module adds the gradient machinery, the eligible-only cached views and the penalties.

Parameter vectors (u is an unconstrained reward vector, theta = u / |u|):

    A  x = [u0, u1, u2, b]
    B  x = [u0, u1, u2, b, gamma_0, ..., gamma_{R-1}]
    C  x = [u0, u1, u2, b0, alpha]
    D  x = [u0, u1, u2]                     (beliefs supplied: true path, oracle only)

Objective (minimised):

    f(x) = NLL(x) + rho (|u|^2 - 1)^2 + sum_{v in belief params} (v - m)^2 / (2 s^2)
           [+ sum_r gamma_r^2 / (2 sigma_gamma^2)     for B]
    NLL(x) = sum over ELIGIBLE training decisions of softplus(z_n) - I_n z_n
    z_n    = beta (Delta(theta, b_n, s_n) - c) [+ gamma_{round(n)}]

NLL is invariant to the scale of u, so the anchor only fixes |u| = 1 at the optimum and does not
move theta. ``tau = 0`` uses the hard max with the first-argmax subgradient (np.argmax tie
convention). ``tau > 0`` replaces max_a q_a by tau * logsumexp(q / tau) (sensitivity analysis).
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

import numpy as np
from scipy.signal import lfilter
from scipy.special import expit

from . import model
from .config import EstimatorConfig
from .data import TrainingData

Estimator = Literal["A", "B", "C", "D"]
ESTIMATORS: tuple[str, ...] = ("A", "B", "C", "D")
BELIEF_PARAMS: dict[str, tuple[str, ...]] = {"A": ("b",), "B": ("b",), "C": ("b0", "alpha"), "D": ()}


# ----------------------------------------------------------------------------- cached data views
@dataclass(frozen=True, eq=False)
class Prepared:
    """Eligible-only training views, computed once per dataset. Ineligible rows are dropped here,
    so nothing downstream can see them."""

    psi: np.ndarray                  # (n, A, 3) eligible decisions only
    action_mask: np.ndarray | None   # (n, A) or None when every action is available
    mu_nov: np.ndarray               # (n, 3)
    mu_comp: np.ndarray              # (n, 3)
    dmu: np.ndarray                  # (n, 3) mu_comp - mu_nov
    I: np.ndarray                    # (n,) float64 labels
    episode: np.ndarray              # (n,) int64
    round: np.ndarray                # (n,) int64
    outcome: np.ndarray              # (K,) float64 observed outcomes of ALL training episodes
    n_episodes: int
    n_rounds: int
    n_total: int                     # decisions before the eligibility filter

    @property
    def n(self) -> int:
        return int(self.I.shape[0])


def prepare(train: TrainingData) -> Prepared:
    """Eligible-only cached views of ``train`` (labels, features, episode/round indices, outcomes)."""
    f = train.features
    m = np.asarray(f.eligible, dtype=bool)
    mask = np.asarray(f.action_mask, dtype=bool)[m]
    return Prepared(
        psi=np.ascontiguousarray(f.psi[m], dtype=np.float64),
        action_mask=None if bool(mask.all()) else mask,
        mu_nov=np.ascontiguousarray(f.mu_nov[m], dtype=np.float64),
        mu_comp=np.ascontiguousarray(f.mu_comp[m], dtype=np.float64),
        dmu=np.ascontiguousarray(f.mu_comp[m] - f.mu_nov[m], dtype=np.float64),
        I=np.asarray(train.I[m], dtype=np.float64),
        episode=np.asarray(f.episode[m], dtype=np.int64),
        round=np.asarray(f.round[m], dtype=np.int64),
        outcome=np.asarray(train.outcome, dtype=np.float64),
        n_episodes=train.n_episodes,
        n_rounds=int(train.n_rounds),
        n_total=f.n,
    )


# ----------------------------------------------------------------------------- objective spec
@dataclass(frozen=True, eq=False)
class ObjectiveSpec:
    """Everything that defines one estimator's training objective except the data."""

    estimator: Estimator
    beta: float                      # ASSUMED inverse noise
    c: float                         # ASSUMED intervention cost
    tau: float = 0.0
    prior_mean: float = 0.5
    prior_sd: float = 1.0
    anchor_rho: float = 1.0
    sigma_gamma: float = 1.0
    belief_true: np.ndarray | None = None   # (K,) true belief path, oracle D only


def spec_from_config(estimator: Estimator, beta: float, c: float, cfg: EstimatorConfig, *,
                     tau: float | None = None, belief_true: np.ndarray | None = None) -> ObjectiveSpec:
    """ObjectiveSpec from an EstimatorConfig; ``tau`` overrides cfg.tau (two-stage fits)."""
    if estimator not in ESTIMATORS:
        raise ValueError(f"unknown estimator {estimator!r}")
    if (estimator == "D") != (belief_true is not None):
        raise ValueError("belief_true is required for D and forbidden for A-C")
    return ObjectiveSpec(
        estimator=estimator, beta=float(beta), c=float(c), tau=float(cfg.tau if tau is None else tau),
        prior_mean=float(cfg.belief_prior_mean), prior_sd=float(cfg.belief_prior_sd),
        anchor_rho=float(cfg.anchor_rho), sigma_gamma=float(cfg.sigma_gamma),
        belief_true=None if belief_true is None else np.asarray(belief_true, dtype=np.float64))


def param_names(estimator: Estimator, n_rounds: int) -> list[str]:
    names = ["u0", "u1", "u2", *BELIEF_PARAMS[estimator]]
    if estimator == "B":
        names += [f"gamma_{r}" for r in range(n_rounds)]
    return names


def param_bounds(estimator: Estimator, n_rounds: int) -> list[tuple[float | None, float | None]]:
    """L-BFGS-B box: u free, belief parameters in [0, 1], gamma free."""
    bnds: list[tuple[float | None, float | None]] = [(None, None)] * 3
    bnds += [(0.0, 1.0)] * len(BELIEF_PARAMS[estimator])
    if estimator == "B":
        bnds += [(None, None)] * n_rounds
    return bnds


def theta_of(x: np.ndarray) -> np.ndarray:
    """Unit reward direction u / |u|."""
    u = np.asarray(x[:3], dtype=np.float64)
    return u / np.linalg.norm(u)


# ----------------------------------------------------------------------------- primitives
def softplus(z: np.ndarray) -> np.ndarray:
    """log(1 + exp(z)), overflow-free."""
    return np.logaddexp(0.0, z)


def bernoulli_nll_terms(z: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Per-decision -log P(y | logit z) = softplus(z) - y z (stable for any z)."""
    return softplus(z) - y * z


def first_argmax(theta: np.ndarray, psi: np.ndarray, action_mask: np.ndarray | None = None) -> np.ndarray:
    return model.greedy_action(theta, psi, action_mask)


def max_term(theta: np.ndarray, psi: np.ndarray, tau: float = 0.0, action_mask: np.ndarray | None = None,
             argmax: np.ndarray | None = None) -> tuple[np.ndarray, np.ndarray]:
    """(qmax (n,), d qmax / d theta (n, 3)).

    tau == 0: hard max; the (sub)gradient is psi of the first argmax, or of the frozen action
    ``argmax`` when given (smooth piece used for observed Fisher information).
    tau > 0 : tau * logsumexp(q / tau); gradient = softmax(q / tau)-weighted psi.
    """
    q = model.q_values(theta, psi, action_mask)
    idx = np.arange(q.shape[0])
    if tau == 0.0:
        a = np.argmax(q, axis=1) if argmax is None else argmax
        return q[idx, a], psi[idx, a]
    qs = q / tau
    mx = qs.max(axis=1, keepdims=True)
    w = np.exp(qs - mx)
    s = w.sum(axis=1, keepdims=True)
    w /= s
    return tau * (mx[:, 0] + np.log(s[:, 0])), np.einsum("na,nad->nd", w, psi)


def recency_filter(b0: float, alpha: float, outcome: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Causal recency beliefs and their sensitivities, each (K,).

    b[k] is the belief before episode k and uses outcome[:k] only (values from model.recency_path).
    d b[k] / d b0    = (1 - alpha)^k
    d b[k] / d alpha : g[0] = 0, g[k+1] = (1 - alpha) g[k] + (o[k] - b[k])
    """
    o = np.asarray(outcome, dtype=np.float64)
    b = model.recency_path(b0, alpha, o)
    K = o.shape[0]
    db0 = (1.0 - alpha) ** np.arange(K, dtype=np.float64)
    # y[k] = (1 - alpha) y[k-1] + x[k-1], i.e. g[k] = sum_{j<k} (1-alpha)^{k-1-j} (o_j - b_j)
    dalpha = lfilter([0.0, 1.0], [1.0, -(1.0 - alpha)], o - b) if K else np.zeros(0)
    return b, db0, np.asarray(dalpha, dtype=np.float64)


def decision_beliefs(x: np.ndarray, P: Prepared, spec: ObjectiveSpec) -> np.ndarray:
    """(n,) belief applied to each eligible decision."""
    e = spec.estimator
    if e in ("A", "B"):
        return np.full(P.n, float(x[3]))
    if e == "C":
        return recency_filter(float(x[3]), float(x[4]), P.outcome)[0][P.episode]
    return spec.belief_true[P.episode]


def delta_and_grad(theta: np.ndarray, P: Prepared, b: np.ndarray, tau: float = 0.0,
                   argmax: np.ndarray | None = None) -> tuple[np.ndarray, np.ndarray]:
    """(Delta (n,), d Delta / d theta (n, 3)). Hard-max values come from model.delta."""
    qmax, dqmax = max_term(theta, P.psi, tau, P.action_mask, argmax)
    if tau == 0.0 and argmax is None:
        d = model.delta(theta, P.psi, P.mu_nov, P.mu_comp, b, P.action_mask)
    else:
        q_nov = P.mu_nov @ theta
        d = qmax - q_nov - b * (P.mu_comp @ theta - q_nov)
    return d, dqmax - P.mu_nov - b[:, None] * P.dmu


def train_logits(x: np.ndarray, P: Prepared, spec: ObjectiveSpec) -> np.ndarray:
    """(n,) logits on eligible training decisions."""
    theta = theta_of(x)
    b = decision_beliefs(x, P, spec)
    d, _ = delta_and_grad(theta, P, b, spec.tau)
    z = spec.beta * (d - spec.c)
    if spec.estimator == "B":
        z = z + np.asarray(x[4:])[P.round]
    return z


# ----------------------------------------------------------------------------- NLL, penalties, objective
def nll_grad(x: np.ndarray, P: Prepared, spec: ObjectiveSpec,
             argmax: np.ndarray | None = None) -> tuple[float, np.ndarray]:
    """Unpenalised training NLL (sum over eligible decisions) and its gradient w.r.t. x."""
    x = np.asarray(x, dtype=np.float64)
    est = spec.estimator
    u = x[:3]
    nu = float(np.linalg.norm(u))
    theta = u / nu
    if est == "C":
        bpath, g0, ga = recency_filter(float(x[3]), float(x[4]), P.outcome)
        b = bpath[P.episode]
    else:
        b = decision_beliefs(x, P, spec)
    d, dd = delta_and_grad(theta, P, b, spec.tau, argmax)
    z = spec.beta * (d - spec.c)
    if est == "B":
        z = z + x[4:][P.round]
    nll = float(np.sum(bernoulli_nll_terms(z, P.I)))
    r = expit(z) - P.I                                   # d nll / d z
    g = np.zeros_like(x)
    g_theta = spec.beta * (r @ dd)
    g[:3] = (g_theta - theta * (theta @ g_theta)) / nu   # chain through theta = u / |u|
    if est != "D":
        gb = -spec.beta * r * (P.dmu @ theta)            # d nll / d b_n
        if est in ("A", "B"):
            g[3] = gb.sum()
        else:
            gb_ep = np.bincount(P.episode, weights=gb, minlength=P.n_episodes)
            g[3] = gb_ep @ g0
            g[4] = gb_ep @ ga
    if est == "B":
        g[4:] = np.bincount(P.round, weights=r, minlength=P.n_rounds)
    return nll, g


def penalty_grad(x: np.ndarray, spec: ObjectiveSpec) -> tuple[float, np.ndarray]:
    """Anchor (|u|^2-1)^2, weak belief prior and (B) ridge on gamma, with gradient."""
    x = np.asarray(x, dtype=np.float64)
    g = np.zeros_like(x)
    u = x[:3]
    s = float(u @ u) - 1.0
    pen = spec.anchor_rho * s * s
    g[:3] = 4.0 * spec.anchor_rho * s * u
    nb = len(BELIEF_PARAMS[spec.estimator])
    if nb:
        v = x[3:3 + nb] - spec.prior_mean
        prec = 1.0 / spec.prior_sd ** 2
        pen += 0.5 * prec * float(v @ v)
        g[3:3 + nb] = prec * v
    if spec.estimator == "B":
        gam = x[4:]
        prec = 1.0 / spec.sigma_gamma ** 2
        pen += 0.5 * prec * float(gam @ gam)
        g[4:] = prec * gam
    return pen, g


def objective(x: np.ndarray, P: Prepared, spec: ObjectiveSpec) -> tuple[float, np.ndarray, float]:
    """(penalised objective, its gradient, unpenalised NLL)."""
    nll, g = nll_grad(x, P, spec)
    pen, gp = penalty_grad(x, spec)
    return nll + pen, g + gp, nll
