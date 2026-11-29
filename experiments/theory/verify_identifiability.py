#!/usr/bin/env python
"""Numerical checks for docs/IDENTIFIABILITY.md (two-feature identifiability).

Run from the repository root:

    .venv/bin/python experiments/theory/verify_identifiability.py

Deterministic (fixed seeds), CPU only, numpy + scipy only. Every number quoted in
docs/IDENTIFIABILITY.md under "Numerical evidence" is printed by this script.

Model (see docs/SPEC.md, docs/THEORY.md):
    theta(phi) = (cos phi, sin phi),  Q_theta(s, a) = theta . psi(s, a)
    pi_b = b pi_C + (1 - b) pi_N
    Delta(eta; s, k) = max_a Q_theta(s, a) - sum_a pi_{b_k}(a|s) Q_theta(s, a)
    p = sigmoid(beta (Delta - c))
    b_{k+1} = (1 - alpha) b_k + alpha o_k,  eta = (phi, b0, alpha)
A "design" is a finite list of decision cells (state, episode index) together
with a fixed observed outcome history o_0, ..., o_{K-1}. Identifiability is
studied for the map eta -> (p_i(eta))_i over the cells (population probabilities,
conditional on the design and outcome history).
"""
from __future__ import annotations

import platform
from dataclasses import dataclass

import numpy as np
import scipy
from scipy.optimize import least_squares, minimize
from scipy.special import expit, log_expit

np.set_printoptions(precision=6, suppress=False, linewidth=110)

A_MAX = 3  # all states are padded to this many actions
RANK_TOL = 1e-9  # relative singular-value tolerance for numerical rank


# --------------------------------------------------------------------------
# Model
# --------------------------------------------------------------------------
@dataclass(frozen=True)
class Design:
    """Finite set of decision cells plus an observed outcome history."""

    psi: np.ndarray  # (n, A, 2) action features
    valid: np.ndarray  # (n, A) bool, which padded actions exist
    pi_c: np.ndarray  # (n, A) competent reference policy
    pi_n: np.ndarray  # (n, A) novice reference policy
    ep: np.ndarray  # (n,) episode index k of each cell
    sid: np.ndarray  # (n,) id of the distinct state of each cell
    outcomes: np.ndarray  # (K,) observed o_0..o_{K-1}

    @property
    def n(self) -> int:
        return self.psi.shape[0]


def make_state(actions, pi_c, pi_n):
    """Pad a state given as lists of feature vectors / probabilities to A_MAX actions."""
    actions = np.asarray(actions, float)
    m = len(actions)
    psi = np.zeros((A_MAX, actions.shape[1]))
    psi[:m] = actions
    valid = np.zeros(A_MAX, bool)
    valid[:m] = True
    pc = np.zeros(A_MAX)
    pn = np.zeros(A_MAX)
    pc[:m] = pi_c
    pn[:m] = pi_n
    return psi, valid, pc, pn


def build_design(cells, outcomes) -> Design:
    """cells: list of (state_tuple, episode, state_id)."""
    psi = np.stack([c[0][0] for c in cells])
    valid = np.stack([c[0][1] for c in cells])
    pc = np.stack([c[0][2] for c in cells])
    pn = np.stack([c[0][3] for c in cells])
    ep = np.array([c[1] for c in cells], int)
    sid = np.array([c[2] for c in cells], int)
    return Design(psi, valid, pc, pn, ep, sid, np.asarray(outcomes, float))


def theta(phi):
    return np.array([np.cos(phi), np.sin(phi)])


def theta_perp(phi):
    return np.array([-np.sin(phi), np.cos(phi)])


def belief_path(b0, alpha, outcomes):
    """b_0..b_K and analytic derivatives d b_k/d b0, d b_k/d alpha (recursion)."""
    K = len(outcomes)
    b = np.empty(K + 1)
    db0 = np.empty(K + 1)
    dal = np.empty(K + 1)
    b[0], db0[0], dal[0] = b0, 1.0, 0.0
    for k in range(K):
        b[k + 1] = (1 - alpha) * b[k] + alpha * outcomes[k]
        db0[k + 1] = (1 - alpha) * db0[k]
        dal[k + 1] = (1 - alpha) * dal[k] + (outcomes[k] - b[k])
    return b, db0, dal


def belief_closed_form(b0, alpha, outcomes, k):
    """b_k = (1-a)^k b0 + a sum_j (1-a)^(k-1-j) o_j and its alpha-derivative."""
    j = np.arange(k)
    w = (1 - alpha) ** (k - 1 - j)
    bk = (1 - alpha) ** k * b0 + alpha * np.sum(w * outcomes[:k])
    # direct differentiation of the closed form
    dk = (-k * (1 - alpha) ** (k - 1) * b0 if k > 0 else 0.0) + np.sum(w * outcomes[:k])
    dk -= alpha * np.sum((k - 1 - j) * (1 - alpha) ** np.maximum(k - 2 - j, 0)
                         * (k - 1 - j > 0) * outcomes[:k])
    return bk, dk


def _q(phi, D):
    Q = D.psi @ theta(phi)
    return Q, np.where(D.valid, Q, -np.inf)


def delta(eta, D: Design, nuisance=None):
    phi, b0, al = eta
    Q, Qm = _q(phi, D)
    b = belief_path(b0, al, D.outcomes)[0][D.ep]
    pib = b[:, None] * D.pi_c + (1 - b[:, None]) * D.pi_n
    out = Qm.max(1) - np.sum(pib * np.where(D.valid, Q, 0.0), 1)
    if nuisance is not None:
        out = out + nuisance[D.sid]
    return out


def top2_gap(phi, D: Design):
    """Gap between best and second-best valid action value at each cell."""
    _, Qm = _q(phi, D)
    s = np.sort(Qm, 1)[:, ::-1]
    second = np.where(np.isfinite(s[:, 1]), s[:, 1], -np.inf)
    return s[:, 0] - second


def jac_delta(eta, D: Design):
    """Analytic Jacobian dDelta/d(phi, b0, alpha), valid where the argmax is unique."""
    phi, b0, al = eta
    Q, Qm = _q(phi, D)
    Qp = D.psi @ theta_perp(phi)
    astar = np.argmax(Qm, 1)
    b_all, db0_all, dal_all = belief_path(b0, al, D.outcomes)
    b = b_all[D.ep]
    pib = b[:, None] * D.pi_c + (1 - b[:, None]) * D.pi_n
    rows = np.arange(D.n)
    dphi = Qp[rows, astar] - np.sum(pib * np.where(D.valid, Qp, 0.0), 1)  # x_i
    y = np.sum((D.pi_c - D.pi_n) * np.where(D.valid, Q, 0.0), 1)  # y_i = theta.h_i
    return np.column_stack([dphi, -y * db0_all[D.ep], -y * dal_all[D.ep]])


def prob(eta, D, beta, c, nuisance=None):
    return expit(beta * (delta(eta, D, nuisance) - c))


def fisher(eta, D, beta, c):
    p = prob(eta, D, beta, c)
    J = jac_delta(eta, D)
    W = beta**2 * p * (1 - p)
    return (J * W[:, None]).T @ J


def svals(M):
    return np.linalg.svd(M, compute_uv=False)


def num_rank(M, scale=None):
    """Numerical rank; tolerance RANK_TOL relative to `scale` (default: largest s.v.)."""
    s = svals(M)
    ref = s[0] if scale is None else scale
    return int(np.sum(s > RANK_TOL * ref)) if s.size else 0


def wrap(phi):
    return (phi + np.pi) % (2 * np.pi) - np.pi


def fd_jac(f, x, h=1e-6):
    x = np.asarray(x, float)
    cols = []
    for j in range(len(x)):
        e = np.zeros_like(x)
        e[j] = h
        cols.append((f(x + e) - f(x - e)) / (2 * h))
    return np.column_stack(cols)


def snap_to_bounds(resid, x, idx, lb, ub, tol=1e-6):
    """Polish a bounded least-squares solution whose belief coordinates sit near a bound.

    The bounded trust-region solver approaches a bound only asymptotically. Coordinates idx
    (belief parameters in [0, 1]) within tol of 0 or 1 are set to the bound and the remaining
    coordinates are re-solved with those held fixed. Callers accept the result as an exact
    solution only if its residual is < 1e-9."""
    x = np.array(x, float)
    fixed = []
    for i in idx:
        for bd in (0.0, 1.0):
            if abs(x[i] - bd) < tol:
                x[i] = bd
                fixed.append(i)
    if not fixed:
        return x
    free = [i for i in range(len(x)) if i not in fixed]

    def f(z):
        y = x.copy()
        y[free] = z
        return resid(y)
    r = least_squares(f, x[free], bounds=(np.asarray(lb, float)[free], np.asarray(ub, float)[free]),
                      xtol=1e-15, ftol=1e-15, gtol=1e-15)
    x[free] = r.x
    return x


def header(t):
    print("\n" + "=" * 78 + "\n" + t + "\n" + "=" * 78)


# --------------------------------------------------------------------------
# Concrete states used in the theorems
# --------------------------------------------------------------------------
def cal_state(v):
    """Calibration state: actions {v, 0}; both reference policies take action 0 (h = 0)."""
    return make_state([v, [0, 0]], [0, 1], [0, 1])


def probe_state(u):
    """Probe state: actions {u, 0}; competent takes u, novice takes 0 (g = h = u if theta.u>0)."""
    return make_state([u, [0, 0]], [1, 0], [0, 1])


def minimal_design(k, outcomes, u=(0, 1), v=(1, 0), q_state=None):
    """Cells: (A, k), (P, k), (Q, k+1); Q = P unless q_state is given."""
    A, P = cal_state(v), probe_state(u)
    Q = P if q_state is None else q_state
    return build_design([(A, k, 0), (P, k, 1), (Q, k + 1, 1 if q_state is None else 2)],
                        outcomes)


def closed_form_minor(eta, k, outcomes, u=(0, 1), v=(1, 0)):
    """Theorem 1 / Corollary 1: det = (theta_perp.v)(theta.u)^2 (1-alpha)^k (o_k - b_k)."""
    phi, b0, al = eta
    b = belief_path(b0, al, outcomes)[0]
    return (theta_perp(phi) @ np.asarray(v, float)) * (theta(phi) @ np.asarray(u, float)) ** 2 \
        * (1 - al) ** k * (outcomes[k] - b[k])


# --------------------------------------------------------------------------
# Protocol-like random designs (for Fisher information / profiles)
# --------------------------------------------------------------------------
PHI_TRUE = 0.9
BETA, C = 4.0, 0.5


def softmax(z, axis=-1):
    z = z - z.max(axis, keepdims=True)
    e = np.exp(z)
    return e / e.sum(axis, keepdims=True)


def sample_states(rng, n, scale, disagree, tau=3.0):
    """n random 3-action states. disagree[i]: pi_C soft-optimal (tau) under the
    fixed reference direction theta(PHI_TRUE); otherwise pi_C = pi_N = uniform (h = 0)."""
    psi = rng.normal(size=(n, A_MAX, 2)) * np.asarray(scale).reshape(-1, 1, 1)
    uni = np.full((n, A_MAX), 1.0 / A_MAX)
    pc = np.where(np.asarray(disagree)[:, None], softmax(tau * psi @ theta(PHI_TRUE)), uni)
    return psi, pc, uni


ARMS = ("none", "probe", "fresh", "fresh_rs")


def protocol_design(seed, kind, arm, R=10, E=20, T=30, n_probe_eps=5):
    """Toy protocol-like design. kind in {'generic', 'vanishing', 'uninformative_probes'}.

    arm (what occupies the first n_probe_eps episodes of one round per third):
      'none'     ordinary episodes (no probes);
      'probe'    n_probe_eps matched probe trajectories, REPLAYED identically in each
                 probe round (repeated states);
      'fresh'    control: states from the same distribution as the probe states (scale 1,
                 same disagreement flag) but drawn independently per round (no repeats);
      'fresh_rs' control: like 'fresh' but at the ordinary round-matched scale 1-0.05 r.
    Ordinary episode states are drawn once (common random numbers). The outcome history
    is held fixed across arms (controlled comparison of the state design only).
    Toy RNG seeds (numpy default_rng) are unrelated to the simulator's seed streams."""
    assert arm in ARMS
    rng = np.random.default_rng(seed)
    K = R * E
    succ = np.linspace(0.2, 0.85, R)
    outcomes = (rng.random(K) < np.repeat(succ, E)).astype(float)
    thirds = [range(0, 3), range(3, 6), range(6, 10)]
    probe_rounds = [int(rng.choice(list(t))) for t in thirds]
    rounds = np.repeat(np.arange(R), E * T)
    scale = 1.0 - 0.05 * rounds
    if kind == "vanishing":
        q = np.clip(1.0 - rounds / 2.0, 0.0, 1.0)  # disagreement states vanish after round 1
        disagree = rng.random(K * T) < q
    else:
        disagree = np.ones(K * T, bool)
    psi, pc, pn = sample_states(rng, K * T, scale, disagree)
    ep = np.repeat(np.arange(K), T)
    sid = np.arange(K * T)
    # probe trajectories: n_probe_eps matched initial states x T decision states
    n_pt = n_probe_eps * T
    probe_dis = np.full(n_pt, kind != "uninformative_probes")
    ppsi, ppc, ppn = sample_states(rng, n_pt, np.ones(n_pt), probe_dis)
    frng = np.random.default_rng(10_000 + seed)  # separate stream: arms 'none'/'probe' unchanged
    for r in probe_rounds:
        if arm == "none":
            break
        if arm == "probe":
            rpsi, rpc, rpn = ppsi, ppc, ppn
        else:
            sc = np.full(n_pt, 1.0 if arm == "fresh" else 1.0 - 0.05 * r)
            rpsi, rpc, rpn = sample_states(frng, n_pt, sc, probe_dis)
        for j in range(n_probe_eps):
            k = r * E + j
            sl = slice(k * T, (k + 1) * T)
            psl = slice(j * T, (j + 1) * T)
            psi[sl], pc[sl], pn[sl] = rpsi[psl], rpc[psl], rpn[psl]
            if arm == "probe":  # replayed states share an id across probe rounds
                sid[sl] = K * T + np.arange(j * T, (j + 1) * T)
    valid = np.ones((K * T, A_MAX), bool)
    return Design(psi, valid, pc, pn, ep, sid, outcomes), probe_rounds


def crb_se(I):
    """Cramer-Rao standard errors sqrt(diag(I^-1)); inf if singular."""
    if num_rank(I) < I.shape[0]:
        return np.full(I.shape[0], np.inf)
    return np.sqrt(np.diag(np.linalg.inv(I)))


def nuisance_fisher(eta, D, beta, c):
    """Fisher information for eta after profiling a free additive nuisance e(s)
    per distinct state: sum_s sum_{i in s} w_i (J_i - Jbar_s^w)(J_i - Jbar_s^w)^T."""
    p = prob(eta, D, beta, c)
    W = beta**2 * p * (1 - p)
    J = jac_delta(eta, D)
    _, inv = np.unique(D.sid, return_inverse=True)
    S = inv.max() + 1
    wsum = np.bincount(inv, W, S)
    Jbar = np.column_stack([np.bincount(inv, W * J[:, j], S) for j in range(3)]) / wsum[:, None]
    R = J - Jbar[inv]
    return (R * W[:, None]).T @ R


# --------------------------------------------------------------------------
# Population likelihood (cross-entropy against the true probabilities)
# --------------------------------------------------------------------------
def pop_nll_and_grad(eta, D, p_true, beta, c):
    d = delta(eta, D)
    ell = beta * (d - c)
    nll = -np.mean(p_true * log_expit(ell) + (1 - p_true) * log_expit(-ell))
    p = expit(ell)
    J = jac_delta(eta, D)
    grad = np.mean(((p - p_true) * beta)[:, None] * J, 0)
    return nll, grad


def fit_population(D, p_true, beta, c, starts, fixed=None, return_all=False):
    """Minimise population NLL over eta; `fixed` = (index, value) to profile."""
    best = (np.inf, None)
    allsol = []
    free = [0, 1, 2] if fixed is None else [i for i in range(3) if i != fixed[0]]
    bounds_all = [(None, None), (0.0, 1.0), (0.0, 1.0)]
    for s in starts:
        def f(z):
            eta = np.empty(3)
            eta[free] = z
            if fixed is not None:
                eta[fixed[0]] = fixed[1]
            v, g = pop_nll_and_grad(eta, D, p_true, beta, c)
            return v, g[free]
        res = minimize(f, np.asarray(s, float)[free], jac=True, method="L-BFGS-B",
                       bounds=[bounds_all[i] for i in free],
                       options=dict(maxiter=500, ftol=1e-15, gtol=1e-11))
        eta = np.empty(3)
        eta[free] = res.x
        if fixed is not None:
            eta[fixed[0]] = fixed[1]
        eta[0] = wrap(eta[0])
        allsol.append((res.fun, eta))
        if res.fun < best[0]:
            best = (res.fun, eta)
    return (best, allsol) if return_all else best


# --------------------------------------------------------------------------
# Sections
# --------------------------------------------------------------------------
def section_jacobian():
    header("1. Analytic belief derivatives and Jacobian vs finite differences")
    rng = np.random.default_rng(0)
    o = (rng.random(12) < 0.5).astype(float)
    err_b = err_d = 0.0
    for b0 in [0.0, 0.3, 1.0]:
        for al in [0.0, 0.05, 0.3, 1.0]:
            b, db0, dal = belief_path(b0, al, o)
            for k in range(13):
                bk, dk = belief_closed_form(b0, al, o, k)
                err_b = max(err_b, abs(bk - b[k]))
                err_d = max(err_d, abs(dk - dal[k]))
            fd = (belief_path(b0, al + 1e-6, o)[0] - belief_path(b0, al - 1e-6, o)[0]) / 2e-6
            err_d = max(err_d, np.max(np.abs(fd - dal)))
    print(f"max |b_k recursion - closed form|              = {err_b:.3e}")
    print(f"max |d_k recursion - closed-form deriv / FD|    = {err_d:.3e}")
    # random 3-action design over 6 episodes, interior parameters
    cells = []
    for i in range(18):
        psi = rng.normal(size=(3, 2))
        cells.append((make_state(psi, rng.dirichlet(np.ones(3)), rng.dirichlet(np.ones(3))),
                      i % 6, i))
    D = build_design(cells, o[:6])
    worst = worst_p = 0.0
    min_gap = np.inf
    for eta in [(0.4, 0.3, 0.05), (2.0, 0.7, 0.3), (-1.0, 0.1, 0.9)]:
        min_gap = min(min_gap, top2_gap(eta[0], D).min())
        Ja = jac_delta(eta, D)
        Jn = fd_jac(lambda x: delta(x, D), eta)
        worst = max(worst, np.max(np.abs(Ja - Jn)))
        p = prob(eta, D, BETA, C)
        Jp = (BETA * p * (1 - p))[:, None] * Ja
        Jpn = fd_jac(lambda x: prob(x, D, BETA, C), eta)
        worst_p = max(worst_p, np.max(np.abs(Jp - Jpn)))
    print(f"random design: 18 cells, 6 episodes; min top-2 action gap = {min_gap:.3f}")
    print(f"max |analytic dDelta/deta - central FD|         = {worst:.3e}")
    print(f"max |beta p(1-p) dDelta/deta - FD of p|         = {worst_p:.3e}")


def section_minor():
    header("2. Theorem 1 / Corollary 1: closed-form 3x3 minor")
    rng = np.random.default_rng(1)
    o = (rng.random(8) < 0.5).astype(float)
    print("outcome history o =", o.astype(int))
    max_err = 0.0
    min_abs = np.inf
    n_zero_expected = n_zero_found = n_cells = 0
    for k in [0, 1, 3]:
        for phi in np.linspace(0.1, np.pi / 2 - 0.1, 8):
            for b0 in [0.05, 0.3, 0.7, 0.95]:
                for al in [0.0, 0.05, 0.3, 0.7, 1.0]:
                    D = minimal_design(k, o)
                    eta = (phi, b0, al)
                    det_num = np.linalg.det(jac_delta(eta, D))
                    det_cf = closed_form_minor(eta, k, o)
                    max_err = max(max_err, abs(det_num - det_cf))
                    n_cells += 1
                    if k >= 1 and al == 1.0:
                        n_zero_expected += 1
                        n_zero_found += abs(det_num) < 1e-12
                    else:
                        min_abs = min(min_abs, abs(det_num))
    print(f"grid cells = {n_cells}; max |det_numeric - det_closed_form| = {max_err:.3e}")
    print(f"min |det| over cells with (k = 0 or alpha < 1)       = {min_abs:.3e}  (>0: full rank)")
    print(f"cells with k>=1 and alpha=1 (predicted det=0): {n_zero_expected}, "
          f"numerically |det|<1e-12: {n_zero_found}")
    eta = (np.pi / 3, 0.3, 0.2)
    o1 = np.array([1.0, 0.0, 1.0])
    D = minimal_design(0, o1)
    print(f"worked example eta=(pi/3, 0.3, 0.2), k=0, o_0=1: det = "
          f"{np.linalg.det(jac_delta(eta, D)):.6f}, closed form "
          f"-sin^3(pi/3)*0.7 = {-np.sin(np.pi/3)**3*0.7:.6f}")
    # general form with arbitrary 3-action states A, P at episode k and Q at k+1
    err = 0.0
    for t in range(200):
        k = int(rng.integers(0, 5))
        st = [make_state(rng.normal(size=(3, 2)), rng.dirichlet(np.ones(3)),
                         rng.dirichlet(np.ones(3))) for _ in range(3)]
        oo = (rng.random(6) < 0.5).astype(float)
        D = build_design([(st[0], k, 0), (st[1], k, 1), (st[2], k + 1, 2)], oo)
        eta = (rng.uniform(-np.pi, np.pi), rng.uniform(0.05, 0.95), rng.uniform(0, 0.95))
        J = jac_delta(eta, D)
        b = belief_path(eta[1], eta[2], oo)[0]
        xA, xP = J[0, 0], J[1, 0]
        # y = theta.h recovered from the formulas in Lemma 2
        y = np.array([np.sum((s[2] - s[3]) * np.where(s[1], s[0] @ theta(eta[0]), 0)) for s in st])
        pred = (xA * y[1] - xP * y[0]) * y[2] * (1 - eta[2]) ** k * (oo[k] - b[k])
        err = max(err, abs(np.linalg.det(J) - pred) / max(1.0, abs(pred)))
    print(f"general form (x_A y_P - x_P y_A) y_Q (1-a)^k (o_k - b_k), 200 random "
          f"designs: max rel err = {err:.3e}")
    # non-probe variant: Q != P at episode k+1
    Qs = probe_state((0.6, 0.8))
    D = minimal_design(0, o1, q_state=Qs)
    eta = (np.pi / 3, 0.3, 0.2)
    print(f"no-repeat variant (Q != P at k+1): det = {np.linalg.det(jac_delta(eta, D)):.6f} "
          f"(nonzero: a repeated probe state is not necessary for Theorem 1)")
    # C1 / C2 can fail for EVERY phi (identically zero quadratic form / h_Q = 0)
    SP = make_state([[0.3, 1.0], [0.0, 0.0], [1.0, -0.2]], [0.7, 0.0, 0.3], [0.0, 1.0, 0.0])
    SA = (2.0 * SP[0],) + SP[1:]  # s_A = scaled copy of s_P: w_A = 2 w_P, h_A = 2 h_P
    SQ0 = make_state([[0.3, 1.0], [0.0, 0.0], [1.0, -0.2]], [0.0, 1.0, 0.0], [0.0, 1.0, 0.0])  # h_Q = 0
    Dc1 = build_design([(SA, 0, 0), (SP, 0, 1), (SP, 1, 1)], o1)
    Dc2 = build_design([(cal_state((1, 0)), 0, 0), (probe_state((0, 1)), 0, 1), (SQ0, 1, 2)], o1)
    m1 = m2 = 0.0
    n_phi = 0
    for phi in np.linspace(-np.pi, np.pi, 721):
        if min(top2_gap(phi, Dc1).min(), top2_gap(phi, Dc2).min()) < 1e-3:
            continue
        n_phi += 1
        m1 = max(m1, abs(np.linalg.det(jac_delta((phi, 0.3, 0.2), Dc1))))
        m2 = max(m2, abs(np.linalg.det(jac_delta((phi, 0.3, 0.2), Dc2))))
    print(f"C1 identically zero (s_A = 2 x s_P): max |det| over {n_phi} phi in [-pi, pi] = {m1:.2e}")
    print(f"C2 identically zero (h_Q = 0)      : max |det| over {n_phi} phi in [-pi, pi] = {m2:.2e}")


def ls_solutions(D, eta_true, n_phi=12, a_starts=(0.05, 0.5, 0.95)):
    """All exact solutions of Delta(eta) = Delta(eta*) on the full Theta from a fixed start grid."""
    target = delta(eta_true, D)
    sols = []
    for ph0 in np.linspace(-np.pi, np.pi, n_phi, endpoint=False):
        for b00 in [0.1, 0.5, 0.9]:
            for a0 in a_starts:
                r = least_squares(lambda x: delta(x, D) - target, [ph0, b00, a0],
                                  bounds=([-2 * np.pi, 0, 0], [2 * np.pi, 1, 1]),
                                  xtol=1e-15, ftol=1e-15, gtol=1e-15)
                x = snap_to_bounds(lambda z: delta(z, D) - target, r.x, [1, 2],
                                   [-2 * np.pi, 0, 0], [2 * np.pi, 1, 1])
                if np.max(np.abs(delta(x, D) - target)) < 1e-9:
                    x[0] = (x[0] + np.pi) % (2 * np.pi) - np.pi
                    if not any(np.max(np.abs(x - s)) < 1e-5 for s in sols):
                        sols.append(x)
    return sols


def section_global():
    header("3. Global identifiability (Theorem 2) and counterexamples")
    o = np.array([1.0, 0.0, 1.0, 1.0, 0.0, 1.0])
    # Theorem 2 inversion on the region phi in (0, pi/2)
    max_err = 0.0
    for k in [0, 2, 4]:
        D = minimal_design(k, o)
        for phi in np.linspace(0.05, np.pi / 2 - 0.05, 9):
            for b0 in [0.02, 0.3, 0.7, 0.98]:
                for al in [0.0, 0.05, 0.3, 0.9]:
                    d = delta((phi, b0, al), D)
                    ph = np.arccos(d[0])
                    bk, bk1 = 1 - d[1] / np.sin(ph), 1 - d[2] / np.sin(ph)
                    ah = (bk1 - bk) / (o[k] - bk)
                    j = np.arange(k)
                    b0h = (bk - ah * np.sum((1 - ah) ** (k - 1 - j) * o[:k])) / (1 - ah) ** k
                    max_err = max(max_err, abs(ph - phi), abs(b0h - b0), abs(ah - al))
    print(f"Theorem 2 closed-form inverse, 432 grid points: max recovery error = {max_err:.3e}")


    D6 = build_design([(cal_state((1, 0)), 0, 0)] +
                      [(probe_state((0, 1)), k, 1) for k in range(6)], o)
    for eta in [(np.pi / 3, 0.3, 0.2), (np.pi / 3, 0.3, 0.0)]:
        sols = ls_solutions(D6, eta)
        print(f"full-circle multistart (108 starts), design A@0 + P@0..5, true eta="
              f"({eta[0]:.4f}, {eta[1]}, {eta[2]}): exact solutions found:")
        for s in sols:
            print("    ", np.round(s, 6))
    # Theorem 2(b) at alpha* = 1 with k = 0 (fourth-quadrant alpha' is negative there too)
    D01 = minimal_design(0, o)
    sols = ls_solutions(D01, (np.pi / 3, 0.3, 1.0), a_starts=(0.05, 0.5, 0.95, 1.0))
    print("full-circle multistart (144 starts), design A@0 + P@0,1, true eta=(1.0472, 0.3, 1.0): "
          "exact solutions found:")
    for s in sols:
        print("    ", np.round(s, 6))
    # Theorem 2(d): the alpha* = 0 flip is design-specific
    A2 = cal_state((0, 1))
    D6b = build_design([(cal_state((1, 0)), 0, 0), (A2, 0, 2)] +
                       [(probe_state((0, 1)), k, 1) for k in range(6)], o)
    sols = ls_solutions(D6b, (np.pi / 3, 0.3, 0.0))
    print("full-circle multistart (108 starts), design A@0 + A2@0 (actions {(0,1),0}, h=0) + P@0..5,"
          "\n  true eta=(1.0472, 0.3, 0.0): exact solutions found:")
    for s in sols:
        print("    ", np.round(s, 6))

    print("\nCounterexample 1 (reward-sign / belief flip at alpha = 0):")
    e1, e2 = (np.pi / 3, 0.3, 0.0), (-np.pi / 3, 0.7, 0.0)
    print(f"  eta=(pi/3,0.3,0) vs eta'=(-pi/3,0.7,0): max|p-p'| = "
          f"{np.max(np.abs(prob(e1, D6, BETA, C) - prob(e2, D6, BETA, C))):.3e}")
    print(f"  rank J(eta) = {num_rank(jac_delta(e1, D6))}, rank J(eta') = "
          f"{num_rank(jac_delta(e2, D6))} (both locally identified)")

    print("\nCounterexample 2 (probes only in non-consecutive episodes 0 and 2):")
    o2 = np.array([1.0, 0.0])
    D02 = build_design([(cal_state((1, 0)), 0, 0), (probe_state((0, 1)), 0, 1),
                        (probe_state((0, 1)), 2, 1)], o2)
    e1, e2 = (np.pi / 3, 0.2, 0.25), (np.pi / 3, 0.2, 0.5)
    print(f"  b_2 path: alpha=0.25 -> {belief_path(0.2, 0.25, o2)[0]}, "
          f"alpha=0.5 -> {belief_path(0.2, 0.5, o2)[0]}")
    print(f"  max|p-p'| = {np.max(np.abs(prob(e1, D02, BETA, C) - prob(e2, D02, BETA, C))):.3e}; "
          f"|det J| = {abs(np.linalg.det(jac_delta(e1, D02))):.4f}, "
          f"{abs(np.linalg.det(jac_delta(e2, D02))):.4f}")
    D012 = build_design([(cal_state((1, 0)), 0, 0), (probe_state((0, 1)), 0, 1),
                         (probe_state((0, 1)), 1, 1), (probe_state((0, 1)), 2, 1)], o2)
    print(f"  adding the episode-1 probe cell: max|p-p'| = "
          f"{np.max(np.abs(prob(e1, D012, BETA, C) - prob(e2, D012, BETA, C))):.3e}")
    # third equivalent point: reward-sign flip with interior alpha' (0.2 a^2 + 0.6 a - 0.1 = 0)
    a3 = (-0.6 + np.sqrt(0.6**2 + 4 * 0.2 * 0.1)) / (2 * 0.2)
    e3 = (-np.pi / 3, 0.8, a3)
    print(f"  third point (-pi/3, 0.8, a'), a' = positive root of 0.2a^2 + 0.6a - 0.1 = {a3:.6f}: "
          f"b path {np.round(belief_path(0.8, a3, o2)[0], 6)}; max|p-p'| = "
          f"{np.max(np.abs(prob(e1, D02, BETA, C) - prob(e3, D02, BETA, C))):.3e}; "
          f"|det J| = {abs(np.linalg.det(jac_delta(e3, D02))):.4f}")
    sols = ls_solutions(D02, e1)
    print(f"  full-circle multistart (108 starts), design A@0 + P@0 + P@2: exact solutions found:")
    for x in sols:
        print("    ", np.round(x, 6))

    print("\nCounterexample 3 (feature-swap symmetric design; tie at phi = pi/4):")
    T = make_state([[1, 0], [0, 1]], [0.5, 0.5], [0.5, 0.5])
    u = np.array([1.0, 1.0]) / np.sqrt(2)
    oS = np.array([1.0, 0.0, 1.0])
    DS = build_design([(T, 0, 0), (probe_state(u), 0, 1), (probe_state(u), 1, 1),
                       (probe_state(u), 2, 1)], oS)
    e1, e2 = (0.5, 0.3, 0.2), (np.pi / 2 - 0.5, 0.3, 0.2)
    print(f"  global: eta=(0.5,0.3,0.2) vs (pi/2-0.5,0.3,0.2): max|p-p'| = "
          f"{np.max(np.abs(prob(e1, DS, BETA, C) - prob(e2, DS, BETA, C))):.3e}; "
          f"rank J = {num_rank(jac_delta(e1, DS))}, {num_rank(jac_delta(e2, DS))}")
    es = (np.pi / 4, 0.3, 0.2)
    p_star = prob(es, DS, BETA, C)
    for eps in [1e-1, 1e-2, 1e-3]:
        a, b = (np.pi / 4 + eps, 0.3, 0.2), (np.pi / 4 - eps, 0.3, 0.2)
        print(f"  near tie: eps={eps:.0e}: max|p(pi/4+eps)-p(pi/4-eps)| = "
              f"{np.max(np.abs(prob(a, DS, BETA, C) - prob(b, DS, BETA, C))):.3e} (pair collides); "
              f"max|p(pi/4+eps)-p(eta*)| = {np.max(np.abs(prob(a, DS, BETA, C) - p_star)):.3e}; "
              f"smallest sing. value of J at pi/4+eps = {svals(jac_delta(a, DS))[-1]:.4f}")
    sols = ls_solutions(DS, es, n_phi=24, a_starts=(0.01, 0.2, 0.5, 0.9))
    print(f"  at the tie eta*=(pi/4,0.3,0.2): exact solutions over full Theta (288 starts): "
          f"{[np.round(s, 6).tolist() for s in sols]}")
    srng = np.random.default_rng(4)
    tgt = delta(es, DS)
    for rad in [1e-1, 1e-2, 1e-3]:
        dirs = srng.normal(size=(20000, 3))
        pts = np.asarray(es) + rad * dirs / np.linalg.norm(dirs, axis=1, keepdims=True)
        pts = pts[(pts[:, 1] >= 0) & (pts[:, 1] <= 1) & (pts[:, 2] >= 0) & (pts[:, 2] <= 1)]
        best = min(np.max(np.abs(delta(x, DS) - tgt)) for x in pts)
        print(f"  sphere scan radius {rad:.0e} ({len(pts)} pts in Theta): "
              f"min max|Delta(eta)-Delta(eta*)| = {best:.3e} (> 0: no equivalent point)")
    DT = build_design([(T, 0, 0)], oS)
    h = 1e-6
    f = lambda ph: delta((ph, 0.3, 0.2), DT)[0]
    print(f"  tie-state Delta one-sided derivatives at pi/4: right = "
          f"{(f(np.pi/4+h)-f(np.pi/4))/h:.6f}, left = {(f(np.pi/4)-f(np.pi/4-h))/h:.6f}")

    print("\nCounterexample 4 (boundary b0 = 1 with all successes):")
    o1 = np.ones(5)
    D = build_design([(cal_state((1, 0)), 0, 0)] + [(probe_state((0, 1)), k, 1) for k in range(6)], o1)
    e1, e2 = (np.pi / 3, 1.0, 0.1), (np.pi / 3, 1.0, 0.6)
    print(f"  eta=(pi/3,1,0.1) vs (pi/3,1,0.6): max|p-p'| = "
          f"{np.max(np.abs(prob(e1, D, BETA, C) - prob(e2, D, BETA, C))):.3e}; "
          f"rank J = {num_rank(jac_delta(e1, D))}")

    print("\nCounterexample 5 (single repeated state, competent optimal, all successes):")
    D = build_design([(probe_state((0, 1)), k, 1) for k in range(8)], np.ones(8))
    e1 = (np.pi / 3, 0.3, 0.2)
    b0p = 1 - np.sin(np.pi / 3) * 0.7 / np.sin(np.pi / 4)
    e2 = (np.pi / 4, b0p, 0.2)
    print(f"  eta=(pi/3,0.3,0.2) vs (pi/4,{b0p:.6f},0.2): max|p-p'| = "
          f"{np.max(np.abs(prob(e1, D, BETA, C) - prob(e2, D, BETA, C))):.3e}; "
          f"sing. values J = {svals(jac_delta(e1, D))}")
    o_mixed = np.array([1.0, 0, 1, 1, 0, 1, 0, 1])
    D = build_design([(probe_state((0, 1)), k, 1) for k in range(8)], o_mixed)
    print(f"  same single repeated state, mixed outcomes {o_mixed.astype(int)}: "
          f"sing. values J = {svals(jac_delta(e1, D))}")


def section_degeneracy():
    header("4. Degeneracies: rank of the 3-column Jacobian")
    o = np.array([1.0, 0.0, 1.0, 1.0, 0.0, 1.0])
    eta = (np.pi / 3, 0.3, 0.2)
    th = theta(np.pi / 3)

    def show(name, D, e=eta):
        s = svals(jac_delta(e, D))
        print(f"  {name:<62s} rank {num_rank(jac_delta(e, D))}  sv={np.array2string(s, precision=4)}")

    show("baseline: A@0, P@0, P@1", minimal_design(0, o))
    show("alpha = 0 (boundary), probe at k=3,4", minimal_design(3, o), (np.pi / 3, 0.3, 0.0))
    show("alpha = 1 (boundary), probe at k=0,1", minimal_design(0, o), (np.pi / 3, 0.3, 1.0))
    show("alpha = 1 (boundary), probe at k=3,4", minimal_design(3, o), (np.pi / 3, 0.3, 1.0))
    show("alpha = 0.999, probe at k=3,4 (numerical rank, rel tol 1e-9)", minimal_design(3, o),
         (np.pi / 3, 0.3, 0.999))
    print("  alpha near 1, probe at k=3,4 (o_2 = o_3 = 1): J is mathematically rank 3; the small")
    print("  singular value tracks the minor (1-a)^k (o_k - b_k), with o_3 - b_3 = (1-a)(o_2 - b_2):")
    for al in (0.99, 0.999, 0.9999):
        e = (np.pi / 3, 0.3, al)
        J = jac_delta(e, minimal_design(3, o))
        b = belief_path(0.3, al, o)[0]
        print(f"    alpha={al:<6}: sv_min={svals(J)[-1]:.3e}  |det J|={abs(np.linalg.det(J)):.3e}  "
              f"closed form sin^3(phi)(1-a)^3|o_3-b_3| = "
              f"{abs(closed_form_minor(e, 3, o)):.3e}  (1-a)^3|o_3-b_3| = {(1-al)**3*abs(o[3]-b[3]):.3e}"
              f"  (1-a)^4 = {(1-al)**4:.1e}")
    P_same = make_state([[0, 1], [0, 0]], [0, 1], [0, 1])
    D = build_design([(cal_state((1, 0)), 0, 0), (P_same, 0, 1), (P_same, 1, 1)], o)
    show("indistinguishable references at P (pi_C = pi_N)", D)
    P_orth = make_state([[1, 1], [0, 0], -0.5 * theta_perp(np.pi / 3)], [0, 0, 1], [0, 1, 0])
    D = build_design([(cal_state((1, 0)), 0, 0), (P_orth, 0, 1), (P_orth, 1, 1)], o)
    show("theta.h_P = 0 (reference policies differ only along theta_perp)", D)
    D = build_design([(cal_state(th), 0, 0), (probe_state((0, 1)), 0, 1),
                      (probe_state((0, 1)), 1, 1)], o)
    show("calibration gap parallel to theta (theta_perp.g_A = 0)", D)
    sols = ls_solutions(D, eta)
    print(f"    ...rank 2, yet exact solutions over full Theta (108 starts): "
          f"{[np.round(x, 6).tolist() for x in sols]} (rank deficiency != non-identification)")
    show("b0 = 1 with o_0 = 1 (o_k = b_k)", minimal_design(0, o), (np.pi / 3, 1.0, 0.2))
    show("alpha = 1, k = 0, b0 = o_0 = 1 (o_0 = b_0; Prop. 2(d) case alpha=1, k=0)", minimal_design(0, o),
         (np.pi / 3, 1.0, 1.0))
    D = build_design([(cal_state((1, 0)), 0, 0), (probe_state((0, 1)), 0, 1),
                      (probe_state((0, 1)), 0, 1), (probe_state((0, 1)), 0, 1)], o)
    show("probe repeated 3x within the same episode (no repeat across k)", D)
    D = build_design([(cal_state((1, 0)), 0, 0), (probe_state((0, 1)), 0, 1),
                      (probe_state((0.6, 0.8)), 0, 2)], o)
    show("belief-sensitive cells only in episode 0", D)

    print("\n  Unknown c (augmented Jacobian columns phi, b0, alpha, c):")

    def aug_c(e, D):
        J = jac_delta(e, D)
        return np.column_stack([J, -np.ones(D.n)])

    h0 = np.array([0.3, -0.2])
    rng = np.random.default_rng(3)
    cells = []
    for i in range(12):
        w = np.array([1.0, 1.0]) + rng.normal(size=2) * 0.3
        cells.append((make_state([w, [0, 0], h0], [0, 0, 1], [0, 1, 0]), i % 6, i))
    Dh = build_design(cells, o)
    for al in [0.0, 0.2]:
        M = aug_c((np.pi / 3, 0.3, al), Dh)
        print(f"    common h at every state, alpha={al}: rank {num_rank(M)}/4  "
              f"sv={np.array2string(svals(M), precision=4)}")
    e1, e2 = (np.pi / 3, 0.3, 0.0), (np.pi / 3, 0.5, 0.0)
    yv = theta(np.pi / 3) @ h0
    d = np.max(np.abs(prob(e1, Dh, BETA, C) - prob(e2, Dh, BETA, C - 0.2 * yv)))
    print(f"    exact equivalence (b0,c)=(0.3,{C}) ~ (0.5,{C - 0.2*yv:.6f}) at alpha=0: max|p-p'| = {d:.3e}")

    print("\n  Unknown beta and c (logit Jacobian columns phi, b0, alpha, beta, c), competent optimal:")
    cells = [(probe_state(rng.normal(size=2) * 0.3 + np.array([1.0, 1.0])), i % 6, i)
             for i in range(12)]  # theta.u > 0 at every state, so g = h (competent optimal)
    assert np.all(theta(np.pi / 3) @ np.stack([c[0][0][0] for c in cells]).T > 0)
    Dg = build_design(cells, o)

    def aug_bc(e, D, beta, c):
        J = jac_delta(e, D)
        return np.column_stack([beta * J, delta(e, D) - c, -beta * np.ones(D.n)])

    for al in [0.0, 0.2]:
        M = aug_bc((np.pi / 3, 0.3, al), Dg, BETA, C)
        print(f"    alpha={al}: rank {num_rank(M)}/5  sv={np.array2string(svals(M), precision=4)}")
    bp = 5.0
    b0p = 1 - BETA * 0.7 / bp
    cp = BETA * C / bp
    d = np.max(np.abs(prob((np.pi / 3, 0.3, 0.0), Dg, BETA, C) - prob((np.pi / 3, b0p, 0.0), Dg, bp, cp)))
    print(f"    exact equivalence (beta,b0,c)=(4,0.3,0.5) ~ (5,{b0p:.2f},{cp:.2f}) at alpha=0: "
          f"max|p-p'| = {d:.3e}")


def section_fisher():
    header("5. Fisher information with vs without probes (protocol-like designs)")
    print("R=10 rounds x E=20 episodes x T=30 decisions; probes replace 5 episodes in one round per")
    print(f"third; beta={BETA}, c={C}, phi*={PHI_TRUE}, b0*=0.3; outcomes held fixed across arms; 20 seeds.")
    print("SE = sqrt(diag(I^-1)) per full dataset (Cramer-Rao, conditional on states and outcomes).")
    print("Control arms (same replaced episodes, NO repeated states): fresh = states from the probe")
    print("distribution drawn independently per probe round (scale 1); fresh_rs = same but at the")
    print("ordinary round-matched scale 1-0.05r. Ratios are medians over seeds of per-seed SE ratios;")
    print("'#X<Y' = number of seeds (of 20) where arm X has the smaller SE, per parameter (phi,b0,alpha).")
    min_gap = np.inf

    def tri(v, fmt="{:.3f}"):
        return "(" + ",".join(fmt.format(x) for x in v) + ")"

    for kind in ["generic", "vanishing", "uninformative_probes"]:
        for al in [0.0, 0.05, 0.3]:
            eta = (PHI_TRUE, 0.3, al)
            se = {a: [] for a in ARMS}
            lam = []
            for seed in range(20):
                Is = {}
                for a in ARMS:
                    D, _ = protocol_design(seed, kind, a)
                    min_gap = min(min_gap, top2_gap(PHI_TRUE, D).min())
                    Is[a] = fisher(eta, D, BETA, C)
                    se[a].append(crb_se(Is[a]))
                lam.append(np.linalg.eigvalsh(Is["probe"])[0] / np.linalg.eigvalsh(Is["none"])[0])
            se = {a: np.array(v) for a, v in se.items()}

            def rat(x, y):
                r = se[x] / se[y]
                return tri(np.median(r, 0)), tri(np.sum(r < 1, 0), "{:d}")

            se0, se1 = np.median(se["none"], 0), np.median(se["probe"], 0)
            print(f"  {kind:<21s} alpha={al:<4} median SE no-probe (phi,b0,alpha)={tri(se0, '{:.4f}')}"
                  f"  probe={tri(se1, '{:.4f}')}")
            print(f"  {'':<21s}            probe/none = {rat('probe', 'none')[0]}; #probe<none = "
                  f"{rat('probe', 'none')[1]}/20; median lambda_min ratio = {np.median(lam):.3f}")
            print(f"  {'':<21s}            fresh/none = {rat('fresh', 'none')[0]}; probe/fresh = "
                  f"{rat('probe', 'fresh')[0]}; #probe<fresh = {rat('probe', 'fresh')[1]}/20")
            print(f"  {'':<21s}            fresh_rs/none = {rat('fresh_rs', 'none')[0]}; probe/fresh_rs = "
                  f"{rat('probe', 'fresh_rs')[0]}; #probe<fresh_rs = {rat('probe', 'fresh_rs')[1]}/20")
    print(f"  min top-2 action gap over all designs at phi* = {min_gap:.2e} (no exact ties)")

    print("\n  Exact rank example: belief-sensitive states only in episode 0, + probe repeat at episode 1")
    o = np.array([1.0, 0.0, 1.0])
    D_np = build_design([(cal_state((1, 0)), 0, 0), (probe_state((0, 1)), 0, 1),
                         (probe_state((0.6, 0.8)), 0, 2)], o)
    D_p = build_design([(cal_state((1, 0)), 0, 0), (probe_state((0, 1)), 0, 1),
                        (probe_state((0, 1)), 1, 1)], o)
    eta = (np.pi / 3, 0.3, 0.2)
    print(f"    no probe: Fisher eigenvalues {np.linalg.eigvalsh(fisher(eta, D_np, BETA, C))}")
    print(f"    probe   : Fisher eigenvalues {np.linalg.eigvalsh(fisher(eta, D_p, BETA, C))}")
    print("  Exact counterexample: probe replaces a belief-sensitive ordinary cell Q@1 by a repeat A@1")
    D_q = build_design([(cal_state((1, 0)), 0, 0), (probe_state((0, 1)), 0, 1),
                        (probe_state((0.6, 0.8)), 1, 2)], o)
    D_r = build_design([(cal_state((1, 0)), 0, 0), (probe_state((0, 1)), 0, 1),
                        (cal_state((1, 0)), 1, 0)], o)
    print(f"    no probe (A@0,P@0,Q@1): rank {num_rank(jac_delta(eta, D_q))}, Fisher eigenvalues "
          f"{np.linalg.eigvalsh(fisher(eta, D_q, BETA, C))}")
    print(f"    probe    (A@0,P@0,A@1): rank {num_rank(jac_delta(eta, D_r))}, Fisher eigenvalues "
          f"{np.linalg.eigvalsh(fisher(eta, D_r, BETA, C))}")

    print("\n  Free additive per-state nuisance e(s) profiled out (Proposition 9), generic seed 0:")
    _, pr = protocol_design(0, "generic", "probe")
    print(f"    probe rounds (seed 0) = {pr}")
    for al in [0.0, 0.05, 0.3]:
        eta = (PHI_TRUE, 0.3, al)
        D0, _ = protocol_design(0, "generic", "none")
        D1, _ = protocol_design(0, "generic", "probe")
        D2, _ = protocol_design(0, "generic", "fresh")
        scale = np.linalg.norm(fisher(eta, D1, BETA, C), 2)  # un-profiled Fisher scale
        I0 = nuisance_fisher(eta, D0, BETA, C)
        I1 = nuisance_fisher(eta, D1, BETA, C)
        I2 = nuisance_fisher(eta, D2, BETA, C)
        ev1 = np.linalg.eigvalsh(I1)
        se1 = np.sqrt(np.diag(np.linalg.inv(I1))) if ev1[0] > 0 else np.full(3, np.inf)
        print(f"    alpha={al:<4}: ||I_nuis|| / ||I|| no-probe = {np.linalg.norm(I0, 2)/scale:.1e}; "
              f"fresh control = {np.linalg.norm(I2, 2)/scale:.1e}; "
              f"probe eigenvalues / ||I|| = {np.array2string(ev1/scale, precision=3)}")
        print(f"                 probe SE (phi,b0,alpha) = {np.array2string(se1, precision=4)}")


def section_profiles():
    header("6. Population likelihood profiles with vs without probes (seed 0, alpha*=0.05)")
    print("Profile = min over the other two parameters of N*(population NLL - min NLL),")
    print("N = 6000 decisions; 1.92 = chi2_1(0.95)/2 (asymptotic 95% profile threshold).")
    print("Starting points are fixed grids that do not use the true values.")
    eta_true = (PHI_TRUE, 0.3, 0.05)
    phi_off = np.array([-0.3, -0.1, -0.05, -0.02, 0.0, 0.02, 0.05, 0.1, 0.3])
    al_grid = np.array([0.0, 0.01, 0.02, 0.03, 0.05, 0.08, 0.12, 0.2, 0.4])
    starts_ba = [(0.0, b, a) for b in (0.2, 0.5, 0.8) for a in (0.02, 0.2, 0.6)]
    starts_pb = [(p, b, 0.0) for p in np.linspace(-np.pi, np.pi, 6, endpoint=False)
                 for b in (0.2, 0.5, 0.8)]
    for kind in ["generic", "vanishing"]:
        for arm in ["none", "probe", "fresh"]:
            wp = arm != "none"
            D, pr = protocol_design(0, kind, arm)
            pt = prob(eta_true, D, BETA, C)
            N = D.n
            fbest, ebest = fit_population(D, pt, BETA, C,
                                          [(p, b, a) for p, b, _ in starts_pb for a in (0.05, 0.5)])
            prof_phi = [fit_population(D, pt, BETA, C, starts_ba, fixed=(0, PHI_TRUE + d))[0]
                        for d in phi_off]
            prof_al = [fit_population(D, pt, BETA, C, starts_pb, fixed=(2, a))[0] for a in al_grid]
            lab = f"{kind}, " + {"none": "no-probe", "probe": "probe",
                                 "fresh": "fresh-state control (same slots, no repeats)"}[arm]
            print(f"\n  [{lab}] replaced rounds {pr if wp else "-"}; global min fit eta = {np.round(ebest, 5)}, N*min NLL excess = "
                  f"{N*(fbest - pop_nll_and_grad(eta_true, D, pt, BETA, C)[0]):.2e}")
            print("    phi - phi*: " + " ".join(f"{d:+7.2f}" for d in phi_off))
            print("    N*profile : " + " ".join(f"{N*(v - fbest):7.2f}" for v in prof_phi))
            print("    alpha     : " + " ".join(f"{a:7.2f}" for a in al_grid))
            print("    N*profile : " + " ".join(f"{N*(v - fbest):7.2f}" for v in prof_al))


def section_misspec():
    header("7. Pseudo-true eta under misspecified (beta, c) (exploratory, generic seed 0, probes)")
    eta_true = (PHI_TRUE, 0.3, 0.05)
    D, _ = protocol_design(0, "generic", "probe")
    pt = prob(eta_true, D, BETA, C)
    starts = [(p, b, a) for p in np.linspace(-np.pi, np.pi, 6, endpoint=False)
              for b in (0.2, 0.5, 0.8) for a in (0.05, 0.5)]
    print("  Global minimum over 36 fixed starts. Diagnostic only (uses truth to label, not to")
    print("  select): best local minimum with cos<0 / cos>0 and its excess N*NLL over the global min.")
    print("  assumed/true beta c | phi_hat-phi*  cos      b0_hat  alpha_hat | other-sign local min: cos, N*excess")
    N = D.n
    for rb in [0.5, 1.0, 2.0]:
        for rc in [0.5, 1.0, 2.0]:
            (f, e), allsol = fit_population(D, pt, rb * BETA, rc * C, starts, return_all=True)
            cs = np.cos(e[0] - PHI_TRUE)
            other = [(fv, ev) for fv, ev in allsol if np.sign(np.cos(ev[0] - PHI_TRUE)) != np.sign(cs)]
            if other:
                fo, eo = min(other, key=lambda t: t[0])
                otxt = f"{np.cos(eo[0]-PHI_TRUE):+.4f}, {N*(fo-f):.2f}"
            else:
                otxt = "none found"
            print(f"              {rb:<4} {rc:<4}| {wrap(e[0]-PHI_TRUE):+.5f}     {cs:+.5f}  "
                  f"{e[1]:.4f}  {e[2]:.4f}    | {otxt}")

    print("\n  Multi-seed check (generic design, seeds 0-5, both arms; 192 fixed starts). Gap =")
    print("  N*(best reversed [cos<0] - best aligned [cos>0] population NLL); gap < 0 means the")
    print("  REVERSED reward is the global population optimum. Columns: assumed/true (beta, c).")
    starts192 = [(p, b, a) for p in np.linspace(-np.pi, np.pi, 12, endpoint=False)
                 for b in (0.05, 0.35, 0.65, 0.95) for a in (0.0, 0.05, 0.3, 0.8)]
    cells = [(2.0, 2.0), (1.0, 2.0), (0.5, 2.0)]
    print("  arm      seed | " + " | ".join(f"({rb},{rc}) gap  phi_rev-phi*" for rb, rc in cells))
    n_rev = {(arm, cl): 0 for arm in ("probe", "none") for cl in cells}
    for arm in ("probe", "none"):
        for seed in range(6):
            D, _ = protocol_design(seed, "generic", arm)
            pt = prob(eta_true, D, BETA, C)
            row = []
            for rb, rc in cells:
                _, allsol = fit_population(D, pt, rb * BETA, rc * C, starts192, return_all=True)
                fa = min((f for f, e in allsol if np.cos(e[0] - PHI_TRUE) > 0), default=np.inf)
                fr, er = min(((f, e) for f, e in allsol if np.cos(e[0] - PHI_TRUE) < 0),
                             key=lambda t: t[0], default=(np.inf, None))
                gap = D.n * (fr - fa)
                n_rev[(arm, (rb, rc))] += gap < 0
                row.append(f"{gap:+9.2f}  {wrap(er[0] - PHI_TRUE) if er is not None else np.nan:+.3f}")
            print(f"  {arm:<6} {seed:>4} | " + " | ".join(f"{r:<26s}" for r in row))
    for arm in ("probe", "none"):
        print(f"  {arm}: #seeds (of 6) with reversed global optimum: "
              + ", ".join(f"({rb},{rc}) {n_rev[(arm, (rb, rc))]}" for rb, rc in cells))


# --------------------------------------------------------------------------
# Three-feature extension (Section 8 of the doc)
# --------------------------------------------------------------------------
def theta3(t, f):
    """Unit reward on S^2 in spherical chart: polar t in (0, pi), azimuth f."""
    return np.array([np.sin(t) * np.cos(f), np.sin(t) * np.sin(f), np.cos(t)])


def theta3_dt(t, f):
    return np.array([np.cos(t) * np.cos(f), np.cos(t) * np.sin(f), -np.sin(t)])


def theta3_df(t, f):
    return np.array([-np.sin(t) * np.sin(f), np.sin(t) * np.cos(f), 0.0])


def chart_of(th):
    """(t, f) with theta3(t, f) = th / |th|."""
    th = np.asarray(th, float) / np.linalg.norm(th)
    return np.arccos(np.clip(th[2], -1, 1)), np.arctan2(th[1], th[0])


def betabern_belief(m0, s, outcomes):
    """Beta-Bernoulli means b_k = (s m0 + S_k)/(s + k), k = 0..K, and d b_k / d(m0, s)."""
    K = len(outcomes)
    k = np.arange(K + 1, dtype=float)
    S = np.concatenate([[0.0], np.cumsum(outcomes)])
    b = (s * m0 + S) / (s + k)
    return b, np.column_stack([s / (s + k), (k * m0 - S) / (s + k) ** 2])


def recency_belief(b0, al, outcomes):
    """Recency path b_0..b_K and d b_k / d(b0, alpha) (Lemma 1)."""
    b, db0, dal = belief_path(b0, al, outcomes)
    return b, np.column_stack([db0, dal])


def delta3(eta, D: Design, belief=recency_belief):
    """Delta for 3 features; eta = (t, f, lam1, lam2), belief(lam1, lam2, outcomes)."""
    th = theta3(eta[0], eta[1])
    Q = D.psi @ th
    b = belief(eta[2], eta[3], D.outcomes)[0][D.ep]
    pib = b[:, None] * D.pi_c + (1 - b[:, None]) * D.pi_n
    return np.where(D.valid, Q, -np.inf).max(1) - np.sum(pib * np.where(D.valid, Q, 0.0), 1)


def jac3(eta, D: Design, belief=recency_belief):
    """Analytic 4-column Jacobian dDelta/d(t, f, lam1, lam2) (Lemma 2 with S^2 chart)."""
    t, f = eta[0], eta[1]
    th = theta3(t, f)
    Q = D.psi @ th
    astar = np.argmax(np.where(D.valid, Q, -np.inf), 1)
    b_all, dB = belief(eta[2], eta[3], D.outcomes)
    b = b_all[D.ep]
    pib = b[:, None] * D.pi_c + (1 - b[:, None]) * D.pi_n
    rows = np.arange(D.n)

    def dir_col(v):  # v . w_i  with w_i = psi(a*) - sum pi_b psi
        Qv = D.psi @ v
        return Qv[rows, astar] - np.sum(pib * np.where(D.valid, Qv, 0.0), 1)

    y = np.sum((D.pi_c - D.pi_n) * np.where(D.valid, Q, 0.0), 1)
    return np.column_stack([dir_col(theta3_dt(t, f)), dir_col(theta3_df(t, f)),
                            -y * dB[D.ep, 0], -y * dB[D.ep, 1]])


def wh_vectors(eta, D: Design, belief=recency_belief):
    """Per-cell w_i = g_i - b_k h_i and h_i (3-vectors) at eta, with the fixed argmax."""
    th = theta3(eta[0], eta[1])
    Q = np.where(D.valid, D.psi @ th, -np.inf)
    astar = np.argmax(Q, 1)
    b = belief(eta[2], eta[3], D.outcomes)[0][D.ep]
    mC = np.einsum("na,nad->nd", D.pi_c, D.psi)
    mN = np.einsum("na,nad->nd", D.pi_n, D.psi)
    g = D.psi[np.arange(D.n), astar] - mN
    h = mC - mN
    return g - b[:, None] * h, h


def cyclic_detM(th, w, h):
    """sum_cyc (theta.h_i)(theta.(w_j x w_l)) over the 3 rows (orthonormal-frame det M)."""
    tot = 0.0
    for i, j, l in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
        tot += (th @ h[i]) * (th @ np.cross(w[j], w[l]))
    return tot


def cal3(v):
    """3-feature calibration state: actions {v, 0}; both references take action 0 (h = 0)."""
    return make_state([v, [0, 0, 0]], [0, 1], [0, 1])


def probe3(u):
    """3-feature probe state: actions {u, 0}; competent takes u, novice takes 0."""
    return make_state([u, [0, 0, 0]], [1, 0], [0, 1])


E1, E2, E3 = np.eye(3)


def corollary2_design(k, outcomes, extra=()):
    """A1@k ({e1,0}, h=0), A2@k ({e2,0}, h=0), P@k and P@k+1 ({e3,0}, g=h=e3), + extra cells."""
    return build_design([(cal3(E1), k, 0), (cal3(E2), k, 1), (probe3(E3), k, 2),
                         (probe3(E3), k + 1, 2)] + list(extra), outcomes)


def corollary2_det(eta, k, outcomes):
    """Closed form: (1-alpha)^k (o_k - b_k) sin t cos^3 t."""
    t, _, b0, al = eta
    b = belief_path(b0, al, outcomes)[0]
    return (1 - al) ** k * (outcomes[k] - b[k]) * np.sin(t) * np.cos(t) ** 3


def ls_solutions3(D, eta_true, n_dir=26):
    """All exact solutions of Delta3(eta) = Delta3(eta*) found from a fixed start grid."""
    target = delta3(eta_true, D)
    gold = np.pi * (3 - np.sqrt(5))
    sols = []
    for i in range(n_dir):  # Fibonacci sphere directions (deterministic, truth-free)
        z = 1 - 2 * (i + 0.5) / n_dir
        t0, f0 = np.arccos(z), wrap(gold * i)
        for b00 in [0.1, 0.5, 0.9]:
            for a0 in [0.05, 0.5, 0.95]:
                r = least_squares(lambda x: delta3(x, D) - target, [t0, f0, b00, a0],
                                  bounds=([0, -2 * np.pi, 0, 0], [np.pi, 2 * np.pi, 1, 1]),
                                  xtol=1e-15, ftol=1e-15, gtol=1e-15)
                xs = snap_to_bounds(lambda z: delta3(z, D) - target, r.x, [2, 3],
                                    [0, -2 * np.pi, 0, 0], [np.pi, 2 * np.pi, 1, 1])
                if np.max(np.abs(delta3(xs, D) - target)) < 1e-9:
                    x = np.concatenate([theta3(xs[0], xs[1]), xs[2:]])
                    if not any(np.max(np.abs(x - s)) < 1e-5 for s in sols):
                        sols.append(x)
    return sols, 9 * n_dir


def section_three_features():
    from supervisor_belief_drift import model as sbd_model  # shared generator/estimator primitives

    header("8. Three-feature extension: theta on S^2, eta = (t, f, b0, alpha), 4x4 minor")
    print("Chart theta(t,f) = (sin t cos f, sin t sin f, cos t); simulator theta* = (2,2,1)/3 has")
    t_s, f_s = chart_of([2, 2, 1])
    print(f"t* = arccos(1/3) = {t_s:.6f}, f* = pi/4 = {f_s:.6f}.")
    rng = np.random.default_rng(1000)
    o = (rng.random(10) < 0.5).astype(float)
    print("outcome history o =", o.astype(int))

    # (a) analytic Jacobians vs FD, and Delta vs the shared model.py primitives
    cells = [(make_state(rng.normal(size=(3, 3)), rng.dirichlet(np.ones(3)), rng.dirichlet(np.ones(3))),
              i % 8, i) for i in range(24)]
    D = build_design(cells, o)
    err_j = err_m = 0.0
    gap = np.inf
    for belief, lam in [(recency_belief, (0.3, 0.05)), (recency_belief, (0.7, 0.4)),
                        (betabern_belief, (0.5, 2.0)), (betabern_belief, (0.2, 20.0))]:
        for t, f in [(t_s, f_s), (2.0, -1.0), (0.6, 2.5)]:
            eta = (t, f) + lam
            gap = min(gap, top2_gap_vec(theta3(t, f), D).min())
            Ja = jac3(eta, D, belief)
            Jn = fd_jac(lambda x: delta3(x, D, belief), eta)
            err_j = max(err_j, np.max(np.abs(Ja - Jn)))
            path = (sbd_model.recency_path if belief is recency_belief else sbd_model.betabern_path)
            bm = path(lam[0], lam[1], o)[D.ep]
            mN = np.einsum("na,nad->nd", D.pi_n, D.psi)
            mC = np.einsum("na,nad->nd", D.pi_c, D.psi)
            dm = sbd_model.delta(theta3(t, f), D.psi, mN, mC, bm, D.valid)
            err_m = max(err_m, np.max(np.abs(dm - delta3(eta, D, belief))))
    print(f"random 3-feature design (24 cells, 8 episodes; min top-2 gap {gap:.3f}), recency and "
          f"Beta-Bernoulli:")
    print(f"  max |analytic 4-col Jacobian - central FD|          = {err_j:.3e}")
    print(f"  max |Delta here - supervisor_belief_drift.model.delta| = {err_m:.3e}")

    # (b) Theorem 3 closed form on random designs; Proposition 10 (Beta-Bernoulli) likewise
    err_cyc = err_rec = err_bb = 0.0
    n_ok = 0
    while n_ok < 300:
        k = int(rng.integers(0, 6))
        st = [make_state(rng.normal(size=(3, 3)), rng.dirichlet(np.ones(3)), rng.dirichlet(np.ones(3)))
              for _ in range(4)]
        oo = (rng.random(8) < 0.5).astype(float)
        D = build_design([(st[0], k, 0), (st[1], k, 1), (st[2], k, 2), (st[3], k + 1, 3)], oo)
        t, f = rng.uniform(0.2, np.pi - 0.2), rng.uniform(-np.pi, np.pi)
        if top2_gap_vec(theta3(t, f), D).min() < 1e-3:
            continue
        n_ok += 1
        th = theta3(t, f)
        for belief, lam in [(recency_belief, (rng.uniform(0.05, 0.95), rng.uniform(0, 0.95))),
                            (betabern_belief, (rng.uniform(0.05, 0.95), rng.uniform(0.5, 30)))]:
            eta = (t, f) + lam
            J = jac3(eta, D, belief)
            w, h = wh_vectors(eta, D, belief)
            M = np.column_stack([J[:3, :2], np.sum(h[:3] * th, 1)])
            dM = np.linalg.det(M)
            err_cyc = max(err_cyc, abs(dM - np.sin(t) * cyclic_detM(th, w[:3], h[:3])) / max(1, abs(dM)))
            b, dB = belief(lam[0], lam[1], oo)
            yQ = th @ h[3]
            pred = yQ * dM * np.linalg.det(dB[[k, k + 1]])
            rel = abs(np.linalg.det(J) - pred) / max(1.0, abs(pred))
            if belief is recency_belief:
                err_rec = max(err_rec, rel, abs(np.linalg.det(dB[[k, k + 1]])
                                                - (1 - lam[1]) ** k * (oo[k] - b[k])))
            else:
                s = lam[1]
                err_bb = max(err_bb, rel, abs(np.linalg.det(dB[[k, k + 1]])
                                              - s * (b[k] - oo[k]) / ((s + k) * (s + k + 1) ** 2)))
    print(f"300 random designs (S1,S2,S3)@k + Q@k+1, 3 actions each:")
    print(f"  det M = sin t * sum_cyc (theta.h_i)(theta.(w_j x w_l)): max rel err = {err_cyc:.3e}")
    print(f"  Theorem 3, recency: det J4 = (1-a)^k (o_k-b_k) y_Q det M:  max rel err = {err_rec:.3e}")
    print(f"  Prop. 10, Beta-Bernoulli (m0,s): det J4 = y_Q det M s(b_k-o_k)/((s+k)(s+k+1)^2): "
          f"max rel err = {err_bb:.3e}")

    # (c) Corollary 2 grid
    max_err = 0.0
    min_abs = np.inf
    n_cells = n_zero_exp = n_zero = 0
    for k in [0, 1, 3]:
        D = corollary2_design(k, o)
        for t in np.linspace(0.1, np.pi / 2 - 0.1, 6):
            for f in np.linspace(0.1, np.pi / 2 - 0.1, 4):
                for b0 in [0.05, 0.3, 0.7, 0.95]:
                    for al in [0.0, 0.05, 0.3, 0.7, 1.0]:
                        eta = (t, f, b0, al)
                        dn = np.linalg.det(jac3(eta, D))
                        max_err = max(max_err, abs(dn - corollary2_det(eta, k, o)))
                        n_cells += 1
                        if k >= 1 and al == 1.0:
                            n_zero_exp += 1
                            n_zero += abs(dn) < 1e-12
                        else:
                            min_abs = min(min_abs, abs(dn))
    print(f"Corollary 2 grid ({n_cells} points, t,f in (0,pi/2)): max |det - (1-a)^k (o_k-b_k) sin t cos^3 t|"
          f" = {max_err:.3e}")
    print(f"  min |det| over points with (k = 0 or alpha < 1) = {min_abs:.3e}; points with k>=1, alpha=1:"
          f" {n_zero_exp}, |det|<1e-12: {n_zero}")
    eta_s = (t_s, f_s, 0.3, 0.2)
    o1 = np.array([1.0, 0.0, 1.0, 1.0, 0.0, 1.0])
    D = corollary2_design(0, o1)
    print(f"  worked example theta*=(2,2,1)/3, b0=0.3, alpha=0.2, k=0, o_0=1: det = "
          f"{np.linalg.det(jac3(eta_s, D)):.6f}; closed form 0.7*sin t* cos^3 t* = "
          f"{0.7*np.sin(t_s)*np.cos(t_s)**3:.6f}; sing. values {np.array2string(svals(jac3(eta_s, D)), precision=4)}")

    # (d) Theorem 4: global solution sets on the full sphere
    cells6 = [(cal3(E1), 0, 0), (cal3(E2), 0, 1)] + [(probe3(E3), k, 2) for k in range(6)]
    D6 = build_design(cells6, o1)
    D6c = build_design(cells6 + [(cal3(E3), 0, 3)], o1)
    for lab, Dg, al in [("A1@0 + A2@0 + P@0..5", D6, 0.2), ("A1@0 + A2@0 + P@0..5", D6, 0.0),
                        ("A1@0 + A2@0 + A3@0 ({e3,0}, h=0) + P@0..5", D6c, 0.0)]:
        sols, ns = ls_solutions3(Dg, (t_s, f_s, 0.3, al))
        print(f"  full-sphere multistart ({ns} starts), {lab}, theta*=(2,2,1)/3, b0*=0.3, alpha*={al}:")
        for s in sols:
            print("     theta =", np.round(s[:3], 6), " b0 =", round(s[3], 6), " alpha =", round(s[4], 6))

    # (e) degeneracies in 3D
    def show3(name, D, e=eta_s):
        J = jac3(e, D)
        print(f"  {name:<66s} rank {num_rank(J)}/4  sv={np.array2string(svals(J), precision=4)}")
    show3("baseline Corollary 2 (k=0)", corollary2_design(0, o1))
    show3("A2 replaced by {2 e1, 0} (theta.(g_A1 x g_A2) = 0)",
          build_design([(cal3(E1), 0, 0), (cal3(2 * E1), 0, 1), (probe3(E3), 0, 2),
                        (probe3(E3), 1, 2)], o1))
    show3("belief-sensitive cells only in episode 0 (P@0 and P'@0)",
          build_design([(cal3(E1), 0, 0), (cal3(E2), 0, 1), (probe3(E3), 0, 2),
                        (probe3((0.3, 0.2, 1.0)), 0, 3)], o1))

    # (f) simulator-SHAPED random design (6 actions, fixed novice, 0.75-mode competent,
    #     eligibility mask from a budget); NOT the simulator.
    srng = np.random.default_rng(1001)
    K, T, A = 40, 10, 6
    n = K * T
    psi = srng.normal(size=(n, A, 3)) * 0.3
    pi_n = np.tile([0.40, 0.10, 0.10, 0.10, 0.05, 0.25], (n, 1))
    mode = srng.integers(0, A, n)
    pi_c = np.full((n, A), 0.05)
    pi_c[np.arange(n), mode] = 0.75
    ep = np.repeat(np.arange(K), T)
    oo = (srng.random(K) < np.linspace(0.1, 0.9, K)).astype(float)
    eligible = np.ones(n, bool)
    for e in range(K):  # pretend a budget was exhausted after a random step in some episodes
        if srng.random() < 0.4:
            eligible[e * T + int(srng.integers(3, T)):(e + 1) * T] = False
    Dsim = Design(psi[eligible], np.ones((eligible.sum(), A), bool), pi_c[eligible], pi_n[eligible],
                  ep[eligible], np.arange(eligible.sum()), oo)
    th_s = theta3(t_s, f_s)
    print(f"  simulator-shaped random design: K={K} episodes x T={T}, A={A}, {eligible.sum()}/{n} eligible "
          f"cells used; min top-2 gap {top2_gap_vec(th_s, Dsim).min():.2e}")
    for belief, lam, nm in [(recency_belief, (0.3, 0.05), "recency (b0,alpha)=(0.3,0.05)"),
                            (betabern_belief, (0.5, 2.0), "Beta-Bernoulli (m0,s)=(0.5,2)")]:
        eta = (t_s, f_s) + lam
        J = jac3(eta, Dsim, belief)
        path = sbd_model.recency_path if belief is recency_belief else sbd_model.betabern_path

        def p_model(x):
            bm = path(x[2], x[3], oo)[Dsim.ep]
            mN = np.einsum("na,nad->nd", Dsim.pi_n, Dsim.psi)
            mC = np.einsum("na,nad->nd", Dsim.pi_c, Dsim.psi)
            return sbd_model.intervention_prob(theta3(x[0], x[1]), Dsim.psi, mN, mC, bm, BETA, C)
        p = p_model(eta)
        Jp = fd_jac(p_model, eta)
        err = np.max(np.abs((BETA * p * (1 - p))[:, None] * J - Jp))
        I4 = (J * (BETA**2 * p * (1 - p))[:, None]).T @ J
        print(f"    {nm}: rank {num_rank(J)}/4, sv(J)={np.array2string(svals(J), precision=4)}, "
              f"max|beta p(1-p) J - FD of model.intervention_prob| = {err:.2e}, "
              f"Fisher eig min = {np.linalg.eigvalsh(I4)[0]:.3e}")

    section_three_features_frame()


def delta_th(th, lam, D: Design, belief=recency_belief):
    """Delta for an arbitrary unit reward vector th (no chart)."""
    Q = D.psi @ th
    b = belief(lam[0], lam[1], D.outcomes)[0][D.ep]
    pib = b[:, None] * D.pi_c + (1 - b[:, None]) * D.pi_n
    return np.where(D.valid, Q, -np.inf).max(1) - np.sum(pib * np.where(D.valid, Q, 0.0), 1)


def frame(th):
    """Orthonormal tangent frame (e1, e2) at th with e1 x e2 = th."""
    a = np.eye(3)[int(np.argmin(np.abs(th)))]
    e1 = np.cross(th, a)
    e1 /= np.linalg.norm(e1)
    return e1, np.cross(th, e1)


def jac_frame(th, lam, D: Design, belief=recency_belief):
    """FD Jacobian of Delta in the projection chart theta(v) = (th + E v)/|th + E v| (chart-free)."""
    e1, e2 = frame(th)

    def f(x):
        u = th + x[0] * e1 + x[1] * e2
        return delta_th(u / np.linalg.norm(u), x[2:], D, belief)
    return fd_jac(f, np.array([0.0, 0.0, lam[0], lam[1]]))


def section_three_features_frame():
    """Chart artefact of (t, f), chart-free C1', and one cell per episode (second review)."""
    rng = np.random.default_rng(1002)
    print("Chart (t,f) vs orthonormal tangent frame, Corollary 2 design (k=0, o_0=1), f=pi/4, b0=0.3, alpha=0.2:")
    o1 = np.array([1.0, 0.0, 1.0, 1.0, 0.0, 1.0])
    D = corollary2_design(0, o1)
    for t in [np.arccos(1 / 3), 0.1, 0.01, 0.001]:
        eta = (t, np.pi / 4, 0.3, 0.2)
        J = jac3(eta, D)
        Jo = J.copy()
        Jo[:, 1] /= np.sin(t)          # theta_f / sin t is the unit azimuthal direction
        print(f"  t={t:.6f}: det chart = {np.linalg.det(J):.4e}, det orthonormal = {np.linalg.det(Jo):.4e} "
              f"(closed form 0.7 cos^3 t = {0.7*np.cos(t)**3:.4e}); sv_min chart = {svals(J)[-1]:.3e}, "
              f"orthonormal = {svals(Jo)[-1]:.3e}; min top-2 gap = {top2_gap_vec(theta3(t, np.pi/4), D).min():.1e}")
    # Chart-free Theorem 3: det J4 (projection chart) = (1-a)^k (o_k-b_k) y_Q sum_cyc(...), incl. theta* = e3
    err, n_ok, n_pole = 0.0, 0, 0
    while n_ok < 200:
        k = int(rng.integers(0, 5))
        st = [make_state(rng.normal(size=(3, 3)), rng.dirichlet(np.ones(3)), rng.dirichlet(np.ones(3)))
              for _ in range(4)]
        oo = (rng.random(7) < 0.5).astype(float)
        Dd = build_design([(st[0], k, 0), (st[1], k, 1), (st[2], k, 2), (st[3], k + 1, 3)], oo)
        th = E3.copy() if n_ok % 4 == 0 else rng.normal(size=3)
        th /= np.linalg.norm(th)
        if top2_gap_vec(th, Dd).min() < 1e-3:
            continue
        lam = (rng.uniform(0.05, 0.95), rng.uniform(0, 0.95))
        J = jac_frame(th, lam, Dd)
        mC = np.einsum("na,nad->nd", Dd.pi_c, Dd.psi)
        mN = np.einsum("na,nad->nd", Dd.pi_n, Dd.psi)
        astar = np.argmax(np.where(Dd.valid, Dd.psi @ th, -np.inf), 1)
        b = belief_path(lam[0], lam[1], oo)[0]
        h = mC - mN
        w = Dd.psi[np.arange(Dd.n), astar] - mN - b[Dd.ep][:, None] * h
        pred = (1 - lam[1]) ** k * (oo[k] - b[k]) * (th @ h[3]) * cyclic_detM(th, w[:3], h[:3])
        err = max(err, abs(np.linalg.det(J) - pred) / max(1.0, abs(pred)))
        n_ok += 1
        n_pole += bool(np.all(th == E3))
    print(f"Chart-free Theorem 3 (projection chart, 200 random designs, {n_pole} with theta* = e3 exactly):")
    print(f"  det J4 = (1-a)^k (o_k-b_k) y_Q sum_cyc (theta.h_i)(theta.(w_j x w_l)): max rel err = {err:.3e}"
          f" (central FD, h=1e-6)")
    # One cell per episode: C1' (three same-episode cells) is sufficient, not necessary
    svs = []
    while len(svs) < 200:
        K = 4
        oo = (rng.random(K) < 0.5).astype(float)
        Dd = build_design([(make_state(rng.normal(size=(3, 3)), rng.dirichlet(np.ones(3)),
                                       rng.dirichlet(np.ones(3))), j, j) for j in range(K)], oo)
        t, f = rng.uniform(0.3, np.pi - 0.3), rng.uniform(-np.pi, np.pi)
        if top2_gap_vec(theta3(t, f), Dd).min() < 1e-3:
            continue
        J = jac3((t, f, rng.uniform(0.1, 0.9), rng.uniform(0.05, 0.9)), Dd)
        Jo = J.copy()
        Jo[:, 1] /= np.sin(t)
        svs.append(svals(Jo)[-1])
    svs = np.array(svs)
    print(f"One cell per episode (K=4 episodes, 4 cells, no two cells share an episode), 200 random designs:")
    print(f"  rank 4/4 (sv_min > 1e-8, orthonormal frame) in {int(np.sum(svs > 1e-8))}/200; "
          f"median sv_min = {np.median(svs):.3g}, min = {svs.min():.3g}")


def top2_gap_vec(th, D: Design):
    """top2_gap for an arbitrary reward vector th (any feature dimension)."""
    Qm = np.where(D.valid, D.psi @ th, -np.inf)
    s = np.sort(Qm, 1)[:, ::-1]
    return s[:, 0] - s[:, 1]


def main():
    print(f"python {platform.python_version()}, numpy {np.__version__}, scipy {scipy.__version__}")
    section_jacobian()
    section_minor()
    section_global()
    section_degeneracy()
    section_fisher()
    section_profiles()
    section_misspec()
    section_three_features()


if __name__ == "__main__":
    main()
