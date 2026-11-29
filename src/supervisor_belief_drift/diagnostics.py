"""Fit diagnostics (docs/DESIGN.md §5.3, §6.2): stationarity at max ties, multi-start agreement,
mode clusters, bounds, near ties, calibration, observed Fisher information, likelihood profiles and
the feature-geometry report.

Nothing here reads truth. ``feature_geometry_report`` accepts an optional theta, which may be
theta* when it is called for logs only.
"""
from __future__ import annotations

from dataclasses import replace
from typing import TYPE_CHECKING, Sequence

import numpy as np
from scipy.optimize import lsq_linear, minimize
from scipy.special import expit

from . import model
from .config import EstimatorConfig
from .data import DecisionFeatures, TrainingData
from .likelihood import (ObjectiveSpec, Prepared, nll_grad, objective, param_bounds,
                         param_names, prepare, spec_from_config, theta_of, train_logits)

if TYPE_CHECKING:  # pragma: no cover
    from .estimators import FitResult

LBFGSB_OPTIONS = dict(ftol=1e-12, gtol=1e-6, maxcor=20)


# ----------------------------------------------------------------------------- small helpers
def angle_between_deg(a: np.ndarray, b: np.ndarray) -> float:
    """Angle in degrees between two vectors (atan2 form, accurate near 0)."""
    a = np.asarray(a, dtype=np.float64)
    b = np.asarray(b, dtype=np.float64)
    return float(np.degrees(np.arctan2(np.linalg.norm(np.cross(a, b)), a @ b)))


def tangent_basis(theta: np.ndarray) -> np.ndarray:
    """(3, 2) deterministic orthonormal basis of the plane orthogonal to theta."""
    _, _, vt = np.linalg.svd(np.asarray(theta, dtype=np.float64)[None, :])
    return vt[1:].T


def projected_grad_inf(x: np.ndarray, g: np.ndarray, bounds: Sequence[tuple[float | None, float | None]],
                       tol: float = 1e-10) -> float:
    """Inf-norm of the gradient with components zeroed where a bound blocks descent."""
    pg = np.array(g, dtype=np.float64)
    for i, (lo, hi) in enumerate(bounds):
        if lo is not None and x[i] <= lo + tol and pg[i] > 0:
            pg[i] = 0.0
        if hi is not None and x[i] >= hi - tol and pg[i] < 0:
            pg[i] = 0.0
    return float(np.max(np.abs(pg))) if pg.size else 0.0


def top2_gap(theta: np.ndarray, psi: np.ndarray, action_mask: np.ndarray | None = None) -> np.ndarray:
    """(n,) max_a Q - second-largest Q (inf if only one action is available)."""
    q = np.sort(model.q_values(theta, psi, action_mask), axis=1)
    if q.shape[1] < 2:
        return np.full(q.shape[0], np.inf)
    return q[:, -1] - q[:, -2]


def near_tie_fraction(theta: np.ndarray, psi: np.ndarray, action_mask: np.ndarray | None = None,
                      tol: float = 1e-6) -> float:
    """Fraction of decisions whose top-2 action values are within ``tol``."""
    gap = top2_gap(theta, psi, action_mask)
    return float(np.mean(gap < tol)) if gap.size else 0.0


def at_bound_flags(params: dict, tol: float = 1e-8) -> list[str]:
    """Names of belief parameters (b, b0, alpha) lying on the [0, 1] box."""
    out = []
    for name in ("b", "b0", "alpha"):
        if name in params and (params[name] <= tol or params[name] >= 1.0 - tol):
            out.append(name)
    return out


# ----------------------------------------------------------------------------- multi-start summaries
def _start_theta(s: dict) -> np.ndarray:
    return np.asarray(s["theta"], dtype=np.float64)


def start_agreement(starts: list[dict], best: int, tol: float = 1e-3) -> dict:
    """Starts whose final objective is within ``tol`` of the best, and the max angle among them."""
    objs = np.array([s["objective"] for s in starts])
    near = np.flatnonzero(objs <= objs[best] + tol)
    th = _start_theta(starts[best])
    ang = max(angle_between_deg(_start_theta(starts[j]), th) for j in near)
    return {"tol": tol, "n_within_tol": int(near.size), "max_angle_within_tol_deg": float(ang),
            "objective_range": float(objs.max() - objs.min())}


def mode_clusters(starts: list[dict], deg: float = 5.0) -> list[dict]:
    """Greedy clusters of start solutions by theta: visit starts by objective (ties by index);
    a start founds a new mode if it is more than ``deg`` degrees from every existing mode."""
    order = sorted(range(len(starts)), key=lambda i: (starts[i]["objective"], i))
    best_obj = starts[order[0]]["objective"]
    modes: list[dict] = []
    for i in order:
        th = _start_theta(starts[i])
        for m in modes:
            if angle_between_deg(th, m["theta"]) <= deg:
                m["start_indices"].append(i)
                break
        else:
            modes.append({"theta": th, "objective": starts[i]["objective"],
                          "objective_gap": starts[i]["objective"] - best_obj, "start_indices": [i]})
    best_th = modes[0]["theta"]
    for m in modes:
        m["angle_to_best_deg"] = angle_between_deg(m["theta"], best_th)
        m["theta"] = m["theta"].tolist()
        m["n_members"] = len(m["start_indices"])
    return modes


# ----------------------------------------------------------------------------- Clarke stationarity
def clarke_stationarity(x: np.ndarray, P: Prepared, spec: ObjectiveSpec, tie_tol: float = 1e-4) -> dict:
    """Min-norm element of the (eps-)Clarke subdifferential of the hard-max objective at x,
    restricted to 2-way ties (first vs second-best action) plus bound multipliers.

    For a decision with top-2 gap <= tie_tol, qmax may use psi_first + lam (psi_second - psi_first),
    lam in [0, 1]. Active bounds add multipliers mu >= 0. ``clarke_inf`` = inf-norm of
    min ||g + A lam||; since only 2-way combinations are used it is an UPPER bound on the true
    min-norm subgradient (a conservative stationarity certificate).
    """
    if spec.tau != 0.0:
        raise ValueError("Clarke stationarity is defined for the hard-max objective (tau = 0)")
    x = np.asarray(x, dtype=np.float64)
    _, g, _ = objective(x, P, spec)
    bnds = param_bounds(spec.estimator, P.n_rounds)
    theta = theta_of(x)
    nu = float(np.linalg.norm(x[:3]))
    q = model.q_values(theta, P.psi, P.action_mask)
    idx = np.arange(P.n)
    first = np.argmax(q, axis=1)
    q2 = q.copy()
    q2[idx, first] = -np.inf
    second = np.argmax(q2, axis=1)
    gap = q[idx, first] - q2[idx, second]
    tied = np.flatnonzero(gap <= tie_tol)
    n_multi = int(np.sum(np.sum(q >= q[idx, first][:, None] - tie_tol, axis=1)[tied] > 2)) if tied.size else 0
    cols, lb, ub = [], [], []
    if tied.size:
        z = train_logits(x, P, spec)  # r_n is the same for either tied action
        r = expit(z[tied]) - P.I[tied]
        Pt = (np.eye(3) - np.outer(theta, theta)) / nu
        dpsi = P.psi[tied, second[tied]] - P.psi[tied, first[tied]]
        tc = (spec.beta * r[:, None] * dpsi) @ Pt.T          # (n_tied, 3)
        for v in tc:
            col = np.zeros_like(x)
            col[:3] = v
            cols.append(col)
            lb.append(0.0)
            ub.append(1.0)
    for i, (lo, hi) in enumerate(bnds):
        if lo is not None and x[i] <= lo + 1e-10:
            col = np.zeros_like(x); col[i] = -1.0
            cols.append(col); lb.append(0.0); ub.append(np.inf)
        if hi is not None and x[i] >= hi - 1e-10:
            col = np.zeros_like(x); col[i] = 1.0
            cols.append(col); lb.append(0.0); ub.append(np.inf)
    if cols:
        A = np.array(cols).T
        sol = lsq_linear(A, -g, bounds=(np.array(lb), np.array(ub)), method="bvls")
        res = g + A @ sol.x
    else:
        res = g
    return {"tie_tol": tie_tol, "n_tied": int(tied.size), "n_multiway_tied": n_multi,
            "grad_inf": float(np.max(np.abs(g))), "projected_grad_inf": projected_grad_inf(x, g, bnds),
            "clarke_inf": float(np.max(np.abs(res))), "clarke_l2": float(np.linalg.norm(res))}


# ----------------------------------------------------------------------------- calibration
def training_calibration(z: np.ndarray, I: np.ndarray, rounds: np.ndarray | None = None,
                         n_bins: int = 10) -> dict:
    """Equal-width probability bins: counts, mean predicted, mean observed, ECE; optional per round."""
    p = expit(np.asarray(z, dtype=np.float64))
    y = np.asarray(I, dtype=np.float64)
    k = np.minimum((p * n_bins).astype(int), n_bins - 1)
    cnt = np.bincount(k, minlength=n_bins)
    sp = np.bincount(k, weights=p, minlength=n_bins)
    sy = np.bincount(k, weights=y, minlength=n_bins)
    # empty bins are None (JSON-safe, and comparable for bit-identity checks)
    mp = [float(a / n) if n else None for a, n in zip(sp, cnt)]
    my = [float(a / n) if n else None for a, n in zip(sy, cnt)]
    ece = float(np.sum(np.abs(sp - sy)) / max(p.size, 1))
    out = {"mean_p": float(p.mean()) if p.size else float("nan"),
           "mean_I": float(y.mean()) if y.size else float("nan"), "ece": ece,
           "bin_count": cnt.tolist(), "bin_mean_p": mp, "bin_mean_I": my}
    if rounds is not None and p.size:
        R = int(np.max(rounds)) + 1
        rc = np.bincount(rounds, minlength=R)
        out["round_mean_p"] = (np.bincount(rounds, weights=p, minlength=R) / np.maximum(rc, 1)).tolist()
        out["round_mean_I"] = (np.bincount(rounds, weights=y, minlength=R) / np.maximum(rc, 1)).tolist()
    return out


# ----------------------------------------------------------------------------- observed Fisher
def observed_fisher(x: np.ndarray, P: Prepared, spec: ObjectiveSpec, h: float = 1e-5) -> dict:
    """Observed information (Hessian of the unpenalised NLL) at x in coordinates
    (two tangent-space directions of theta, then belief params, then gamma for B).

    The argmax is frozen at its value at x, so this is the Hessian of the active smooth piece
    (computed by central differences of the analytic gradient). For C the efficient information
    for (b0, alpha) after profiling theta (Schur complement) is reported too.
    """
    hard = replace(spec, tau=0.0)
    x = np.asarray(x, dtype=np.float64)
    th0 = theta_of(x)
    E = tangent_basis(th0)
    frozen = model.greedy_action(th0, P.psi, P.action_mask)
    rest0 = x[3:].copy()
    d = 2 + rest0.size

    def grad_eta(eta: np.ndarray) -> np.ndarray:
        w = th0 + E @ eta[:2]
        nw = float(np.linalg.norm(w))
        u = w / nw
        _, gx = nll_grad(np.concatenate([u, eta[2:]]), P, hard, argmax=frozen)
        du_dv = (np.eye(3) - np.outer(u, u)) @ E / nw
        return np.concatenate([du_dv.T @ gx[:3], gx[3:]])

    eta0 = np.concatenate([np.zeros(2), rest0])
    H = np.empty((d, d))
    for j in range(d):
        e = np.zeros(d); e[j] = h
        H[:, j] = (grad_eta(eta0 + e) - grad_eta(eta0 - e)) / (2 * h)
    H = 0.5 * (H + H.T)
    names = ["theta_t1", "theta_t2"] + param_names(spec.estimator, P.n_rounds)[3:]
    out = {"names": names, "matrix": H.tolist(), "eigvals": np.linalg.eigvalsh(H).tolist(),
           "tangent_basis": E.T.tolist()}
    if spec.estimator == "C":
        Htt, Htb, Hbb = H[:2, :2], H[:2, 2:], H[2:, 2:]
        try:
            eff = Hbb - Htb.T @ np.linalg.solve(Htt, Htb)
            out["belief_efficient"] = eff.tolist()
            out["belief_efficient_eigvals"] = np.linalg.eigvalsh(0.5 * (eff + eff.T)).tolist()
        except np.linalg.LinAlgError:
            out["belief_efficient"] = None
    return out


# ----------------------------------------------------------------------------- profiles
def _minimise_subset(x0: np.ndarray, free: np.ndarray, P: Prepared, spec: ObjectiveSpec, maxiter: int):
    """L-BFGS-B over x[free] with the other coordinates held at x0."""
    bnds_all = param_bounds(spec.estimator, P.n_rounds)
    base = np.asarray(x0, dtype=np.float64).copy()

    def fun(v):
        xx = base.copy(); xx[free] = v
        f, g, _ = objective(xx, P, spec)
        return f, g[free]

    r = minimize(fun, base[free], jac=True, method="L-BFGS-B", bounds=[bnds_all[i] for i in free],
                 options=dict(maxiter=maxiter, **LBFGSB_OPTIONS))
    xx = base.copy(); xx[free] = r.x
    return xx, r


def profile_nll(train: TrainingData, beta: float, c: float, cfg: EstimatorConfig,
                b0_grid: Sequence[float], alpha_grid: Sequence[float], theta_start: np.ndarray) -> dict:
    """Profile NLL of the dynamic model C over a (b0, alpha) grid, theta re-optimised at each
    point from the same warm start ``theta_start`` (order-independent, deterministic)."""
    P = prepare(train)
    spec = spec_from_config("C", beta, c, cfg, tau=0.0)
    b0g = np.asarray(b0_grid, dtype=np.float64)
    ag = np.asarray(alpha_grid, dtype=np.float64)
    nll = np.empty((b0g.size, ag.size))
    thetas = np.empty((b0g.size, ag.size, 3))
    ok = np.empty((b0g.size, ag.size), dtype=bool)
    u0 = np.asarray(theta_start, dtype=np.float64) / np.linalg.norm(theta_start)
    free = np.arange(3)
    for i, b0 in enumerate(b0g):
        for j, a in enumerate(ag):
            xx, r = _minimise_subset(np.r_[u0, b0, a], free, P, spec, cfg.maxiter)
            nll[i, j] = objective(xx, P, spec)[2]
            thetas[i, j] = theta_of(xx)
            ok[i, j] = bool(r.success)
    return {"b0": b0g.tolist(), "alpha": ag.tolist(), "nll": nll.tolist(), "theta": thetas.tolist(),
            "success": ok.tolist(), "n_eligible": P.n}


# Nuisance-optimisation check of the (b0, alpha) profile (DESIGN §6.6; reporting only, never changes a
# profile value). Code constants, not plan parameters: covered by the code hash (sweeps.resume_key).
PROFILE_CHI2_1, PROFILE_CHI2_2 = 3.841458820694124, 5.991464547107979   # 95% chi-square, 1 and 2 dof
NUISANCE_N_DIRS = 6          # extra theta starts per checked point: fibonacci_sphere(6), independent of the fit
NUISANCE_LATTICE_STEP = 8    # fixed sparse lattice: every 8th grid index on both axes, plus the last index
NUISANCE_TOL = 1e-3          # nats; a checked point improving by more than this flags the profile


def belief_prior_value(b0: float | np.ndarray, alpha: float | np.ndarray, cfg: EstimatorConfig):
    """C's weak N(mean, sd^2) prior penalty on (b0, alpha) (likelihood.penalty_grad), in nats."""
    prec = 1.0 / float(cfg.belief_prior_sd) ** 2
    m = float(cfg.belief_prior_mean)
    return 0.5 * prec * ((np.asarray(b0) - m) ** 2 + (np.asarray(alpha) - m) ** 2)


def nuisance_check_points(nll: np.ndarray, lattice_step: int = NUISANCE_LATTICE_STEP) -> dict:
    """Deterministic subset of (i, j) grid indices (b0 index, alpha index) for the nuisance check.

    Reasons (a point can have several; it is checked once):
      * ``contour2d``: on/near the joint 95% contour, i.e. a point of the region 2dNLL <= 5.99 with a
        4-neighbour outside it, or a point outside with a 4-neighbour inside;
      * ``contour1d``: the end points of each 1-D 95% interval (2dNLL <= 3.84) and the first grid point
        outside them, each at the other parameter's profile-minimising index;
      * ``lattice``: every ``lattice_step``-th index on both axes plus the last one;
      * ``argmin``: the grid minimum."""
    nll = np.asarray(nll, dtype=np.float64)
    n0, na = nll.shape
    dev = 2.0 * (nll - nll.min())
    inside = dev <= PROFILE_CHI2_2
    nb = np.zeros_like(inside)                      # some 4-neighbour has the other region status
    for ax in (0, 1):
        for sh in (1, -1):
            other = np.roll(inside, sh, axis=ax)
            valid = np.ones_like(inside)
            if ax == 0:
                valid[0 if sh == 1 else -1, :] = False
            else:
                valid[:, 0 if sh == 1 else -1] = False
            nb |= valid & (other != inside)
    reasons: dict[tuple[int, int], set[str]] = {}

    def add(i: int, j: int, why: str) -> None:
        reasons.setdefault((int(i), int(j)), set()).add(why)

    for i, j in zip(*np.nonzero(nb)):
        add(i, j, "contour2d")
    for axis, n in ((1, na), (0, n0)):              # axis = profiled parameter (1: alpha, 0: b0)
        prof = dev.min(axis=1 - axis)
        arg_other = dev.argmin(axis=1 - axis)
        idx = np.nonzero(prof <= PROFILE_CHI2_1)[0]
        lo, hi = int(idx.min()), int(idx.max())
        for k in {lo, hi, max(lo - 1, 0), min(hi + 1, n - 1)}:
            add(*((arg_other[k], k) if axis == 1 else (k, arg_other[k])), "contour1d")
    li = sorted(set(range(0, n0, lattice_step)) | {n0 - 1})
    lj = sorted(set(range(0, na, lattice_step)) | {na - 1})
    for i in li:
        for j in lj:
            add(i, j, "lattice")
    add(*np.unravel_index(int(np.argmin(nll)), nll.shape), "argmin")
    pts = sorted(reasons)
    counts = {w: sum(w in reasons[p] for p in pts) for w in ("contour2d", "contour1d", "lattice", "argmin")}
    return {"points": np.array(pts, dtype=np.int64).reshape(-1, 2), "reasons": [sorted(reasons[p]) for p in pts],
            "counts": counts}


def profile_nuisance_check(train: TrainingData, beta: float, c: float, cfg: EstimatorConfig,
                           b0_grid: Sequence[float], alpha_grid: Sequence[float], nll: np.ndarray, *,
                           points: np.ndarray | None = None, n_dirs: int = NUISANCE_N_DIRS,
                           tol: float = NUISANCE_TOL) -> dict:
    """Is theta properly re-optimised in the warm-started profile ``nll`` (from ``profile_nll``)?

    At each checked point (default ``nuisance_check_points(nll)``) theta is re-optimised with (b0,
    alpha) fixed from ``n_dirs`` additional deterministic starts (``estimators.fibonacci_sphere``,
    truth-free, the same for every dataset), with the same objective and optimiser as the profile.
    improvement = profile NLL - best restart NLL (> 0: the warm-started profile missed a lower theta
    optimum at that point). Reporting only: the profile values are not replaced. ``flag`` is
    max improvement > ``tol``; ``flag_near_region`` restricts that to the contour / argmin points
    (``max_improvement_lattice_only`` covers the far lattice points, where a missed theta mode
    inflates deviances that are already far above the thresholds). ``n_*_changes`` count grid points
    (joint region) or grid values (1-D intervals) whose 95% membership would change if the checked
    points took their restart values (the deviance re-referenced to the corrected minimum)."""
    from .estimators import fibonacci_sphere

    nll = np.asarray(nll, dtype=np.float64)
    sel = nuisance_check_points(nll) if points is None else {"points": np.asarray(points, dtype=np.int64),
                                                             "reasons": None, "counts": None}
    pts = sel["points"]
    P = prepare(train)
    spec = spec_from_config("C", beta, c, cfg, tau=0.0)
    b0g, ag = np.asarray(b0_grid, dtype=np.float64), np.asarray(alpha_grid, dtype=np.float64)
    dirs = fibonacci_sphere(n_dirs)
    free = np.arange(3)
    best = np.empty(len(pts))
    n_ok = 0
    for k, (i, j) in enumerate(pts):
        vals = []
        for d in dirs:
            xx, r = _minimise_subset(np.r_[d, b0g[i], ag[j]], free, P, spec, cfg.maxiter)
            vals.append(objective(xx, P, spec)[2])
            n_ok += bool(r.success)
        best[k] = min(vals)
    impr = nll[pts[:, 0], pts[:, 1]] - best if len(pts) else np.zeros(0)
    km = int(np.argmax(impr)) if len(pts) else None
    mx = float(impr[km]) if km is not None else float("nan")
    # Would the corrected values change any reported 95% set at the checked points?
    old_min = float(nll.min())
    corr = nll.copy()
    if len(pts):
        corr[pts[:, 0], pts[:, 1]] = np.minimum(corr[pts[:, 0], pts[:, 1]], best)
    new_min = float(corr.min())
    dev_old, dev_new = 2.0 * (nll - old_min), 2.0 * (corr - new_min)
    prof_a_old, prof_b_old = dev_old.min(axis=0), dev_old.min(axis=1)
    prof_a_new, prof_b_new = dev_new.min(axis=0), dev_new.min(axis=1)
    near = (np.array([bool(set(r) & {"contour2d", "contour1d", "argmin"}) for r in sel["reasons"]], dtype=bool)
            if sel["reasons"] is not None else np.ones(len(pts), dtype=bool))
    mx_near = float(impr[near].max()) if near.any() else float("nan")
    mx_far = float(impr[~near].max()) if (~near).any() else float("nan")
    return {"n_points": int(len(pts)), "n_dirs": int(n_dirs), "tol": float(tol), "point_counts": sel["counts"],
            "max_improvement": mx, "flag": bool(mx > tol), "n_points_improved": int(np.sum(impr > tol)),
            "argmax_point": (None if km is None else {"b0": float(b0g[pts[km, 0]]), "alpha": float(ag[pts[km, 1]]),
                                                       "deviance": float(dev_old[pts[km, 0], pts[km, 1]])}),
            "max_improvement_near_region": mx_near, "max_improvement_lattice_only": mx_far,
            "flag_near_region": bool(mx_near > tol),
            "grid_min_improved": bool(new_min < old_min - tol),
            "n_joint95_membership_changes": int(np.sum((dev_old <= PROFILE_CHI2_2) != (dev_new <= PROFILE_CHI2_2))),
            "n_ci95_alpha_changes": int(np.sum((prof_a_old <= PROFILE_CHI2_1) != (prof_a_new <= PROFILE_CHI2_1))),
            "n_ci95_b0_changes": int(np.sum((prof_b_old <= PROFILE_CHI2_1) != (prof_b_new <= PROFILE_CHI2_1))),
            "restart_success_frac": float(n_ok / max(1, len(pts) * n_dirs)),
            "points": pts, "improvement": impr}


# Profile with theta properly re-optimised (DESIGN §0 condition 11, §6.6). Code constants (code hash).
REFINE_MAX_SWEEPS = 25       # neighbour-continuation sweeps (stops earlier when no untried start is left)
REFINE_TOL = 1e-9            # nats; a start must lower a point's value by more than this to be adopted
NUISANCE_FINAL_N_DIRS = 11   # independent final check: fibonacci_sphere(11) (not the 6-direction seeding set)
_NEIGH = ((1, 0), (-1, 0), (0, 1), (0, -1))


def _restart_best(P: Prepared, spec: ObjectiveSpec, b0g: np.ndarray, ag: np.ndarray, pts: np.ndarray,
                  dirs: np.ndarray, maxiter: int) -> tuple[np.ndarray, np.ndarray, np.ndarray, int]:
    """Best theta re-optimisation from each direction in ``dirs`` at each grid point (i, j) of ``pts``:
    (best NLL, its theta, its optimiser success, number of successful runs)."""
    free = np.arange(3)
    best = np.full(len(pts), np.inf)
    th = np.zeros((len(pts), 3))
    ok = np.zeros(len(pts), dtype=bool)
    n_ok = 0
    for k, (i, j) in enumerate(pts):
        for d in dirs:
            xx, r = _minimise_subset(np.r_[d, b0g[i], ag[j]], free, P, spec, maxiter)
            v = objective(xx, P, spec)[2]
            n_ok += bool(r.success)
            if v < best[k]:
                best[k], th[k], ok[k] = v, theta_of(xx), bool(r.success)
    return best, th, ok, n_ok


def profile_nll_continuation(train: TrainingData, beta: float, c: float, cfg: EstimatorConfig,
                             b0_grid: Sequence[float], alpha_grid: Sequence[float], theta_start: np.ndarray, *,
                             n_seed_dirs: int = NUISANCE_N_DIRS, max_sweeps: int = REFINE_MAX_SWEEPS) -> dict:
    """Profile NLL of C over (b0, alpha) with theta re-optimised at every point from several starts.

    1. *Warm start*: ``profile_nll`` from ``theta_start`` (the fitted theta) at every point.
    2. *Seeding*: at ``nuisance_check_points`` of the warm-start surface (contour, interval ends,
       sparse lattice, minimum), theta is re-optimised from ``n_seed_dirs`` Fibonacci-sphere starts
       (truth-free, identical for all datasets); the best value is adopted where it is lower. This
       finds theta modes the single warm start misses, also in far regions where every point sits
       in the wrong mode.
    3. *Neighbour continuation*: each point is re-optimised from the current theta of each of its
       4 grid neighbours; a lower value (by > ``REFINE_TOL``) is adopted. Sweeps alternate forward and
       reverse row-major order (Gauss-Seidel) and repeat until no (point, neighbour-version) pair is
       left untried, or ``max_sweeps``. A neighbour's theta is retried only after it changed.

    Every adopted value is the unpenalised NLL at a theta returned by the same L-BFGS-B objective as
    the fit (the belief prior is constant at a fixed point), so each point's value is the minimum
    over all its starts and never exceeds the warm-start value. Deterministic and order-fixed."""
    from .estimators import fibonacci_sphere

    g = profile_nll(train, beta, c, cfg, b0_grid, alpha_grid, theta_start)
    P = prepare(train)
    spec = spec_from_config("C", beta, c, cfg, tau=0.0)
    b0g, ag = np.asarray(b0_grid, dtype=np.float64), np.asarray(alpha_grid, dtype=np.float64)
    nll0 = np.asarray(g["nll"], dtype=np.float64)
    nll, th = nll0.copy(), np.asarray(g["theta"], dtype=np.float64).copy()
    ok = np.asarray(g["success"], dtype=bool).copy()
    n0, na = nll.shape
    ver = np.zeros((n0, na), dtype=np.int64)                   # bumped whenever a point's theta changes
    # seeding
    pts = nuisance_check_points(nll0)["points"]
    sv, sth, sok, _ = _restart_best(P, spec, b0g, ag, pts, fibonacci_sphere(n_seed_dirs), cfg.maxiter)
    seed_gain = nll[pts[:, 0], pts[:, 1]] - sv
    for k, (i, j) in enumerate(pts):
        if seed_gain[k] > REFINE_TOL:
            nll[i, j], th[i, j], ok[i, j] = sv[k], sth[k], sok[k]
            ver[i, j] += 1
    # neighbour continuation
    tried = np.full((n0, na, 4), -1, dtype=np.int64)            # neighbour version last tried as a start
    free = np.arange(3)
    order = [(i, j) for i in range(n0) for j in range(na)]
    sweeps, n_opt, n_impr, last_gain = 0, 0, 0, []
    for s in range(max_sweeps):
        opt_this, impr_this, gmax = 0, 0, 0.0
        for i, j in (order if s % 2 == 0 else order[::-1]):
            for q, (di, dj) in enumerate(_NEIGH):
                k, l = i + di, j + dj
                if not (0 <= k < n0 and 0 <= l < na) or tried[i, j, q] == ver[k, l]:
                    continue
                tried[i, j, q] = ver[k, l]
                xx, r = _minimise_subset(np.r_[th[k, l], b0g[i], ag[j]], free, P, spec, cfg.maxiter)
                v = objective(xx, P, spec)[2]
                opt_this += 1
                if v < nll[i, j] - REFINE_TOL:
                    gmax = max(gmax, float(nll[i, j] - v))
                    nll[i, j], th[i, j], ok[i, j] = v, theta_of(xx), bool(r.success)
                    ver[i, j] += 1
                    impr_this += 1
        sweeps += 1
        n_opt += opt_this
        n_impr += impr_this
        last_gain.append(gmax)
        if opt_this == 0:
            break
    converged = bool(sweeps < max_sweeps or (last_gain and last_gain[-1] == 0.0))
    change = nll0 - nll
    dev0 = 2.0 * (nll0 - nll0.min())
    dev1 = 2.0 * (nll - nll.min())
    stats = {
        "n_seed_points": int(len(pts)), "n_seed_dirs": int(n_seed_dirs),
        "n_seed_improved": int(np.sum(seed_gain > REFINE_TOL)),
        "max_seed_gain": float(seed_gain.max()) if len(pts) else 0.0,
        "sweeps": int(sweeps), "max_sweeps": int(max_sweeps), "converged": converged,
        "n_neighbour_opts": int(n_opt), "n_neighbour_improved": int(n_impr),
        "sweep_max_gain": [float(x) for x in last_gain],
        "n_points_changed": int(np.sum(change > REFINE_TOL)),
        "max_change_vs_warm_start": float(change.max()),
        "max_change_vs_warm_start_near_region": float(change[(dev0 <= 20.0) | (dev1 <= 20.0)].max()),
        "min_nll_change_vs_warm_start": float(nll0.min() - nll.min()),
        "n_joint95_membership_changes_vs_warm_start": int(np.sum((dev0 <= PROFILE_CHI2_2) != (dev1 <= PROFILE_CHI2_2))),
    }
    return {"b0": b0g.tolist(), "alpha": ag.tolist(), "nll": nll.tolist(), "theta": th.tolist(),
            "success": ok.tolist(), "n_eligible": g["n_eligible"], "nll_warm_start": nll0.tolist(),
            "refinement": stats}


def profile_theta_great_circle(fit: "FitResult", train: TrainingData, cfg: EstimatorConfig,
                               angles_deg: Sequence[float] = tuple(np.linspace(-20.0, 20.0, 41)),
                               direction: np.ndarray | None = None,
                               belief_true: np.ndarray | None = None) -> dict:
    """NLL along the great circle theta(phi) = cos(phi) theta_hat + sin(phi) w, re-optimising the
    belief parameters (and gamma for B) at each phi from the fitted values.

    ``direction`` is projected onto the tangent plane; default is the least-informative tangent
    direction of the observed Fisher (truth-free)."""
    P = prepare(train)
    spec = spec_from_config(fit.estimator, fit.beta_assumed, fit.c_assumed, cfg, tau=0.0,
                            belief_true=belief_true)
    x_hat = np.asarray(fit.diagnostics["x_best"], dtype=np.float64)
    th = theta_of(x_hat)
    if direction is None:
        F = np.asarray(observed_fisher(x_hat, P, spec)["matrix"])[:2, :2]
        evals, evecs = np.linalg.eigh(F)
        w = tangent_basis(th) @ evecs[:, 0]
    else:
        w = np.asarray(direction, dtype=np.float64)
        w = w - th * (th @ w)
    w = w / np.linalg.norm(w)
    free = np.arange(3, x_hat.size)
    out_nll, ok = [], []
    for phi in np.radians(np.asarray(angles_deg, dtype=np.float64)):
        u = np.cos(phi) * th + np.sin(phi) * w
        x0 = np.concatenate([u, x_hat[3:]])
        if free.size:
            xx, r = _minimise_subset(x0, free, P, spec, cfg.maxiter)
            ok.append(bool(r.success))
        else:
            xx = x0
            ok.append(True)
        out_nll.append(objective(xx, P, spec)[2])
    return {"angles_deg": [float(a) for a in angles_deg], "direction": w.tolist(), "nll": out_nll,
            "success": ok}


# ----------------------------------------------------------------------------- feature geometry
def _quantiles(v: np.ndarray) -> dict:
    qs = (0.0, 0.05, 0.25, 0.5, 0.75, 0.95, 1.0)
    if v.size == 0:
        return {}
    return {f"q{int(q * 100):02d}": float(x) for q, x in zip(qs, np.quantile(v, qs))}


def feature_geometry_report(features: DecisionFeatures, theta: np.ndarray | None = None,
                            eligible_only: bool = True) -> dict:
    """Conditioning of the reward-identifying feature directions.

    * singular values (per sqrt(row)) of the centred action differences psi[n,a] - mean_a psi[n,.]
    * singular values of mu_comp - mu_nov (centred)
    * with theta (fitted, or theta* for logs only): distribution of theta.(mu_comp - mu_nov),
      top-2 action gap, Delta at b = 0 and b = 1, and argmax frequencies.
    """
    m = np.asarray(features.eligible, dtype=bool) if eligible_only else np.ones(features.n, dtype=bool)
    psi = features.psi[m]
    mask = features.action_mask[m]
    dmu = features.mu_comp[m] - features.mu_nov[m]
    cnt = mask.sum(axis=1, keepdims=True)
    mean_a = np.einsum("na,nad->nd", mask.astype(float), psi) / cnt
    cen = (psi - mean_a[:, None, :])[mask]
    sv = np.linalg.svd(cen, compute_uv=False) / np.sqrt(max(cen.shape[0], 1))
    dmc = dmu - dmu.mean(axis=0)
    svd_dmu = np.linalg.svd(dmc, compute_uv=False) / np.sqrt(max(dmc.shape[0], 1))
    out = {"n": int(m.sum()),
           "action_diff_singular_values": sv.tolist(),
           "action_diff_condition": float(sv[0] / sv[-1]) if sv[-1] > 0 else float("inf"),
           "dmu_mean": dmu.mean(axis=0).tolist(),
           "dmu_centred_singular_values": svd_dmu.tolist()}
    if theta is not None:
        th = np.asarray(theta, dtype=np.float64)
        s = dmu @ th
        gap = top2_gap(th, psi, None if mask.all() else mask)
        q = model.q_values(th, psi, mask)
        q_nov = features.mu_nov[m] @ th
        d0 = q.max(axis=1) - q_nov
        d1 = d0 - s
        A = psi.shape[1]
        out.update({
            "theta": th.tolist(),
            "gap_comp_minus_nov": _quantiles(s), "gap_mean": float(s.mean()) if s.size else float("nan"),
            "gap_frac_negative": float(np.mean(s < 0)) if s.size else float("nan"),
            "top2_gap": _quantiles(gap),
            "delta_b0": _quantiles(d0), "delta_b1": _quantiles(d1),
            "argmax_freq": (np.bincount(np.argmax(q, axis=1), minlength=A) / max(q.shape[0], 1)).tolist()})
    return out


__all__ = [
    "angle_between_deg", "tangent_basis", "projected_grad_inf", "top2_gap", "near_tie_fraction",
    "at_bound_flags", "start_agreement", "mode_clusters", "clarke_stationarity", "training_calibration",
    "observed_fisher", "profile_nll", "profile_theta_great_circle", "feature_geometry_report",
    "belief_prior_value", "nuisance_check_points", "profile_nuisance_check", "NUISANCE_N_DIRS",
    "NUISANCE_LATTICE_STEP", "NUISANCE_TOL",
]
