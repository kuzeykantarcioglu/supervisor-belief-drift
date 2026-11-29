"""Rank, conditioning and Cramer-Rao bounds of the intervention model on the ACTUAL simulator designs.

Numerical evidence (pilot). Answers docs/IDENTIFIABILITY.md §9-§10 open gap 1: on realised pilot-seed
designs of the SPEC pushing simulator (``supervisor_belief_drift.simulate``), is the population Jacobian
of the eligible-decision intervention probabilities with respect to

    eta = (v1, v2, b0, alpha),   theta(v) = (theta* + E v) / |theta* + E v|,   E = tangent_basis(theta*)

full rank at the truth, how well conditioned is it, and what Cramer-Rao standard errors does it imply?

Everything is evaluated at the TRUE parameters with the true argmax frozen (Lemma 2 of the theory needs
a locally fixed argmax; the near-tie fraction at theta* is reported as the A3 check). The design
(visited states, eligibility, outcomes) is the realised one. Each p_n is the probability of I_n given that
decision's own past (sequential conditioning, as in a partial likelihood; IDENTIFIABILITY A1 and §9); it is
not the law of I_n given later outcomes. The information reported is

    F = sum_{eligible n} p_n (1 - p_n) J_n J_n^T,   J_n = d z_n / d eta,  z_n = beta (Delta_n - c),

i.e. the conditional (predictable) information of the partial likelihood that estimators A-D maximise.
The probability Jacobian is G_n = p_n (1 - p_n) J_n. G is checked against central finite differences of
the UNMODIFIED shared primitives ``model.intervention_prob`` / ``model.recency_path`` (hard max, not
frozen), so the check also confirms that the argmax is locally fixed.

Arms (all at matched beta = 10, c = 0.5, recency supervisor):
  none         ``simulate`` with probes off.
  probe        ``simulate`` with probes on (5 matched frozen-policy probe slots in 3 rounds).
  fresh_probe  CONTROL built here: identical to ``probe`` except that each probe slot (round r, slot j)
               gets a NEW initial state and NEW robot uniforms, so the probe-policy (w = 0.5) states are
               drawn from the same distribution but never repeat across probe rounds.
  fresh_ord    CONTROL built here: identical to ``none`` except that the same 15 episodes (same rounds
               and slots as the probe arm) are ordinary round-policy episodes with NEW initial-state and
               robot streams. It measures how much merely resampling those 15 episodes moves the bound.
The controls call ``simulate.run_episode`` with the same supervisor uniforms ``sup_train(e)`` as the other
arms. The new streams are ``rng.stream(master_entropy, seed, 'fresh_init', e)`` for initial states and
``rng.stream(master_entropy, seed, 'fresh_robot', e)`` for robot uniforms, i.e. SeedSequence spawn keys
(seed, 200, e) and (seed, 201, e); these components are registered in ``rng.COMPONENT`` as diagnostic-only
theory streams and do not collide with any other id. The replica loop is asserted to reproduce
``simulate(unit).train`` bit-for-bit for the none and probe arms.
The fresh_probe / fresh_ord controls and every comparison against them are an ADDITIONAL EXPLORATORY
ANALYSIS MOTIVATED BY PILOT RESULTS (docs/DESIGN.md §0, condition 7), not part of the prespecified protocol.

Pilot seeds 1000-1009 only; main seeds are refused.

    .venv/bin/python experiments/theory/simulator_rank.py --workers 10
"""
from __future__ import annotations

import argparse
import csv
import sys
import time
from pathlib import Path

import numpy as np
from scipy import stats as sps
from scipy.special import expit

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from supervisor_belief_drift import config as C  # noqa: E402
from supervisor_belief_drift import data, env, likelihood as L, model, rng  # noqa: E402
from supervisor_belief_drift import simulate as S  # noqa: E402
from supervisor_belief_drift.diagnostics import top2_gap, tangent_basis  # noqa: E402
from supervisor_belief_drift.experiment import manifest, parallel_map, write_json, write_rows_csv  # noqa: E402
from supervisor_belief_drift.supervisors import make_supervisor  # noqa: E402

OUT = ROOT / "results" / "pilot" / "theory"
VALID = ROOT / "results" / "pilot" / "validation"
ALPHAS = (0.0, 0.05, 0.3)
B0S = (0.2, 0.8)
BUDGETS = (None, 3)
ARMS = ("none", "probe", "fresh_probe", "fresh_ord")
PARAMS = ("theta", "b0", "alpha")
FRESH_INIT, FRESH_ROBOT = "fresh_init", "fresh_robot"   # registered rng components (ids 200, 201)
FRESH_LABEL = "additional exploratory analysis motivated by pilot results"   # DESIGN §0 condition 7
FRESH_ARMS = ("fresh_probe", "fresh_ord")
FD_H = 1e-6
TIE_TOLS = (1e-9, 1e-6, 1e-4)
REL_RANK_TOL = 1e-10                      # sub-design rank: s_min / s_max above this counts as full rank


# ----------------------------------------------------------------------------- units and arms
def make_unit(alpha: float, b0: float, probes: bool, seed: int, budget: int | None) -> C.UnitConfig:
    """Same construction as experiments/validate_inference.recency_unit (so config hashes match)."""
    if seed not in C.PILOT_SEEDS:
        raise PermissionError(f"seed {seed} is not a pilot seed; theory numerics use pilot seeds only")
    sup = C.SupervisorConfig(kind="recency", b0=b0, alpha=alpha, budget=budget)
    return C.UnitConfig(supervisor=sup, protocol=C.ProtocolConfig(probes=probes), seed=seed)


def _fresh_streams(unit: C.UnitConfig, e: int) -> tuple[np.ndarray, np.ndarray]:
    g_init = rng.stream(unit.master_entropy, unit.seed, FRESH_INIT, e)
    g_robot = rng.stream(unit.master_entropy, unit.seed, FRESH_ROBOT, e)
    return env.sample_initial(g_init, unit.env), g_robot.random(unit.env.horizon_T)


def simulate_train(unit: C.UnitConfig, arm: str, prounds: tuple[int, ...]) -> tuple[data.TrainingData, np.ndarray]:
    """Replica of simulate.simulate's training loop (shadow episodes omitted: they never touch the
    supervisor's state) with the slot rule of ``arm``. ``prounds`` are the seed's probe rounds.
    Returns (TrainingData, true belief path)."""
    cfg, sup_cfg, proto = unit.env, unit.supervisor, unit.protocol
    theta = np.asarray(cfg.theta_star, dtype=np.float64)
    epr, K = cfg.episodes_per_round, cfg.n_rounds * cfg.episodes_per_round
    sup = make_supervisor(sup_cfg, theta)
    logs, belief = [], np.empty(K)
    ep_round = np.repeat(np.arange(cfg.n_rounds), epr)
    ep_probe = np.zeros(K, dtype=bool)
    for e in range(K):
        r, pos = divmod(e, epr)
        swapped = arm != "none" and r in prounds and pos in proto.probe_slots
        slot = proto.probe_slots.index(pos) if swapped else None
        if arm == "probe" and swapped:
            s0, ru, su = S.episode_streams(unit, e, slot)
        else:
            s0, ru, su = S.episode_streams(unit, e, None)
            if swapped:                                   # fresh_probe / fresh_ord: new state + robot draws
                s0, ru = _fresh_streams(unit, e)
        w = proto.probe_weight if (swapped and arm in ("probe", "fresh_probe")) else cfg.checkpoint_weights[r]
        ep_probe[e] = swapped and arm == "probe"
        belief[e] = sup.belief()
        log = S.run_episode(s0, w, ru, cfg, theta, sup, su, None, sup_cfg.budget)
        logs.append(log)
        sup.update(log.outcome, log.n_interventions)
    lens = np.array([g.n for g in logs])
    episode = np.repeat(np.arange(K), lens)
    cat = lambda k: np.concatenate([getattr(g, k) for g in logs], axis=0)
    feats = data.make_features(cat("psi"), cat("pi_nov"), cat("pi_comp"), episode=episode,
                               round=ep_round[episode], t=np.concatenate([np.arange(n) for n in lens]),
                               eligible=cat("eligible"), is_probe=ep_probe[episode])
    train = data.TrainingData(features=feats, I=cat("I"), outcome=np.array([g.outcome for g in logs], np.int8),
                              ep_round=ep_round, ep_is_probe=ep_probe, n_rounds=cfg.n_rounds)
    data.validate_training(train)
    return train, belief


def same_training(a: data.TrainingData, b: data.TrainingData) -> bool:
    fa, fb = a.features, b.features
    return all(np.array_equal(getattr(fa, k), getattr(fb, k)) for k in
               ("psi", "pi_nov", "pi_comp", "episode", "eligible", "is_probe", "t")) and \
        np.array_equal(a.I, b.I) and np.array_equal(a.outcome, b.outcome)


# ----------------------------------------------------------------------------- Jacobian and information
def jacobian_at_truth(P: L.Prepared, theta: np.ndarray, b0: float, alpha: float, beta: float, c: float) -> dict:
    """Analytic logit Jacobian J (n, 4) in (v1, v2, b0, alpha) with the true argmax frozen."""
    E = tangent_basis(theta)
    frozen = model.greedy_action(theta, P.psi, P.action_mask)
    bpath, db0, dal = L.recency_filter(b0, alpha, P.outcome)
    b = bpath[P.episode]
    d, dd = L.delta_and_grad(theta, P, b, 0.0, argmax=frozen)
    d_hard = model.delta(theta, P.psi, P.mu_nov, P.mu_comp, b, P.action_mask)
    y = P.dmu @ theta                                             # theta . h_n (belief sensitivity)
    dDelta = np.column_stack([dd @ E, -y * db0[P.episode], -y * dal[P.episode]])
    z = beta * (d - c)
    p = expit(z)
    return {"E": E, "J": beta * dDelta, "p": p, "z": z, "y": y, "b": b,
            "frozen_vs_hard_maxabs": float(np.max(np.abs(d - d_hard)))}


def probs_eta(eta: np.ndarray, P: L.Prepared, theta0: np.ndarray, E: np.ndarray, beta: float, c: float) -> np.ndarray:
    """Eligible-decision probabilities from the unmodified shared primitives (hard max)."""
    w = theta0 + E @ eta[:2]
    th = w / np.linalg.norm(w)
    b = model.recency_path(eta[2], eta[3], P.outcome)[P.episode]
    return model.intervention_prob(th, P.psi, P.mu_nov, P.mu_comp, b, beta, c, P.action_mask)


def fd_check(P, theta, b0, alpha, beta, c, G) -> dict:
    E = tangent_basis(theta)
    eta0 = np.array([0.0, 0.0, b0, alpha])
    Gfd = np.empty_like(G)
    for j in range(4):
        e = np.zeros(4); e[j] = FD_H
        Gfd[:, j] = (probs_eta(eta0 + e, P, theta, E, beta, c) - probs_eta(eta0 - e, P, theta, E, beta, c)) / (2 * FD_H)
    err = np.abs(Gfd - G)
    colmax = np.max(np.abs(G), axis=0)
    return {"fd_maxabs": float(err.max()), "fd_rel": float(np.max(err.max(axis=0) / colmax))}


def crb(F: np.ndarray) -> dict:
    """CRB SEs: theta (deg, sqrt trace of tangent block), b0, alpha; plus marginal SEs of sub-models."""
    out = {}
    ev = np.linalg.eigvalsh(F)
    out["fisher_eig"] = ev
    out["fisher_cond"] = float(ev[-1] / ev[0]) if ev[0] > 0 else float("inf")
    Cov = np.linalg.inv(F)
    sd = np.sqrt(np.diag(Cov))
    out["cov"] = Cov
    out["se_theta_deg"] = float(np.degrees(np.sqrt(Cov[0, 0] + Cov[1, 1])))
    te = np.linalg.eigvalsh(Cov[:2, :2])
    out["se_theta_minor_deg"], out["se_theta_major_deg"] = (float(np.degrees(np.sqrt(x))) for x in te)
    out["se_b0"], out["se_alpha"] = float(sd[2]), float(sd[3])
    corr = Cov / np.outer(sd, sd)
    out["corr"] = corr
    out["corr_cond"] = float(np.linalg.cond(corr))
    out["corr_b0_alpha"] = float(corr[2, 3])
    # D (beliefs known): theta block only.  A at alpha* = 0 (alpha fixed at 0): drop the alpha column.
    out["se_theta_deg_D"] = float(np.degrees(np.sqrt(np.trace(np.linalg.inv(F[:2, :2])))))
    CovA = np.linalg.inv(F[:3, :3])
    out["se_theta_deg_A0"] = float(np.degrees(np.sqrt(CovA[0, 0] + CovA[1, 1])))
    out["se_b_A0"] = float(np.sqrt(CovA[2, 2]))
    # alpha direction: efficient-information ratio = 1 / (F_aa Cov_aa) (1 = orthogonal to the rest)
    out["alpha_eff_ratio"] = float(1.0 / (F[3, 3] * Cov[3, 3]))
    out["b0_eff_ratio"] = float(1.0 / (F[2, 2] * Cov[2, 2]))
    out["theta_eff_ratio_min"] = float(np.linalg.eigvalsh(np.linalg.inv(Cov[:2, :2]) @ np.linalg.inv(F[:2, :2])).min())
    return out


def subdesign_rank(G: np.ndarray, episode: np.ndarray) -> dict:
    """Theorem-3-shaped sub-designs: rows of two consecutive episodes (k, k+1). Fraction full rank 4."""
    eps = np.unique(episode)
    full, ratios, npairs = 0, [], 0
    for k in eps:
        if k + 1 not in eps:
            continue
        sv = np.linalg.svd(G[(episode == k) | (episode == k + 1)], compute_uv=False)
        npairs += 1
        r = sv[3] / sv[0] if sv.size >= 4 and sv[0] > 0 else 0.0
        ratios.append(r)
        full += r > REL_RANK_TOL
    return {"pairs": npairs, "pairs_full_rank": int(full),
            "pairs_full_rank_frac": full / npairs if npairs else float("nan"),
            "pairs_relsv_median": float(np.median(ratios)) if ratios else float("nan")}


def analyse(train: data.TrainingData, unit: C.UnitConfig, belief_true: np.ndarray) -> dict:
    sup = unit.supervisor
    theta = np.asarray(unit.env.theta_star, dtype=np.float64)
    P = L.prepare(train)
    jac = jacobian_at_truth(P, theta, sup.b0, sup.alpha, sup.beta, sup.c)
    J, p = jac["J"], jac["p"]
    w = p * (1 - p)
    G = w[:, None] * J
    F = J.T @ (w[:, None] * J)
    sv = np.linalg.svd(G, compute_uv=False)
    Gn = G / np.linalg.norm(G, axis=0)
    svn = np.linalg.svd(Gn, compute_uv=False)
    gap = top2_gap(theta, P.psi, P.action_mask)
    q = model.q_values(theta, P.psi, P.action_mask)
    order = np.argsort(-q, axis=1)
    idx = np.arange(P.n)
    dpsi = np.linalg.norm(P.psi[idx, order[:, 0]] - P.psi[idx, order[:, 1]], axis=1)
    rec = {
        "n_total": P.n_total, "n_eligible": P.n, "n_probe_eligible": int(train.features.is_probe[train.features.eligible].sum()),
        "rank": int(np.linalg.matrix_rank(G)),
        **{f"sv{i + 1}": float(s) for i, s in enumerate(sv)},
        "cond_G": float(sv[0] / sv[-1]),
        **{f"svn{i + 1}": float(s) for i, s in enumerate(svn)},
        "cond_G_colnorm": float(svn[0] / svn[-1]),
        **{f"colnorm_{n}": float(x) for n, x in zip(("v1", "v2", "b0", "alpha"), np.linalg.norm(G, axis=0))},
        "frozen_vs_hard_maxabs": jac["frozen_vs_hard_maxabs"],
        "p_vs_generator_maxabs": float("nan"),
        "belief_vs_generator_maxabs": float(np.max(np.abs(model.recency_path(sup.b0, sup.alpha, P.outcome) - belief_true))),
        "min_top2_gap": float(gap.min()),
        **{f"tie_frac_{t:g}": float(np.mean(gap < t)) for t in TIE_TOLS},
        "tie_frac_1e-6_distinct_psi": float(np.mean((gap < 1e-6) & (dpsi > 1e-12))),
        "gap_q01": float(np.quantile(gap, 0.01)),
        "mean_p": float(p.mean()), "mean_w": float(w.mean()),
        "frac_y_small": float(np.mean(np.abs(jac["y"]) < 1e-3)),
    }
    rec.update(fd_check(P, theta, sup.b0, sup.alpha, sup.beta, sup.c, G))
    cb = crb(F)
    rec.update({k: v for k, v in cb.items() if np.isscalar(v)})
    rec["fisher_eig"] = cb["fisher_eig"].tolist()
    rec["fisher"] = F.tolist()
    rec["crb_corr"] = cb["corr"].tolist()
    rec.update(subdesign_rank(G, P.episode))
    rec["_E"] = jac["E"].tolist()
    return rec


# ----------------------------------------------------------------------------- per task
def run_task(task: tuple) -> list[dict]:
    alpha, b0, seed, budget = task
    out = []
    pr_unit = make_unit(alpha, b0, True, seed, budget)
    prounds = S.probe_schedule(pr_unit)
    for arm in ARMS:
        t0 = time.perf_counter()
        unit = make_unit(alpha, b0, arm in ("probe", "fresh_probe"), seed, budget)
        train, belief = simulate_train(unit, arm, prounds)
        rec = {"alpha_true": alpha, "b0_true": b0, "seed": seed, "budget": -1 if budget is None else budget,
               "arm": arm, "probe_rounds": list(prounds), "config_hash": C.config_hash(unit) if arm in ("none", "probe") else ""}
        replica_ok = None
        if arm in ("none", "probe"):
            sim = S.simulate(unit)
            replica_ok = same_training(sim.train, train) and np.array_equal(sim.truth.belief_train, belief)
            if not replica_ok:
                raise AssertionError(f"replica != simulate for {task} {arm}")
            mp = sim.trace.matched_prefix[sim.train.features.eligible]
            rec["n_matched_prefix_eligible"] = int(mp.sum())
            m = sim.train.features.eligible
            p_gen = sim.truth.p_train[m]
        rec["replica_matches_simulate"] = replica_ok
        a = analyse(train, unit, belief)
        if arm in ("none", "probe"):
            P = L.prepare(train)
            th = np.asarray(unit.env.theta_star)
            b = model.recency_path(b0, alpha, P.outcome)[P.episode]
            a["p_vs_generator_maxabs"] = float(np.max(np.abs(
                model.intervention_prob(th, P.psi, P.mu_nov, P.mu_comp, b, 10.0, 0.5, P.action_mask) - p_gen)))
        rec.update(a)
        rec["success_rate"] = float(train.outcome.mean())
        rec["wall_s"] = time.perf_counter() - t0
        out.append(rec)
    return out


# ----------------------------------------------------------------------------- empirical comparison
def read_rows(path: Path) -> list[dict]:
    with path.open() as fh:
        return list(csv.DictReader(fh))


def fnum(x) -> float:
    try:
        return float(x)
    except (TypeError, ValueError):
        return float("nan")


def empirical_compare(recs: list[dict]) -> tuple[list[dict], list[dict]]:
    """Compare CRB SEs with the spread of the fitted estimators in results/pilot/validation.

    Per (cell, budget, probes, estimator): RMS of per-seed CRB SEs, mean observed-information SE from
    the fit rows, empirical RMSE / SD over the 10 seeds, and the standardised Mahalanobis statistic
    sum_seeds (eta_hat - eta*)^T F (eta_hat - eta*) / (n_seeds * dim) with its chi^2 95% band.
    """
    by = {(r["alpha_true"], r["b0_true"], r["budget"], r["arm"], r["seed"]): r for r in recs}
    rows = read_rows(VALID / "recovery" / "rows.csv") + read_rows(VALID / "budget" / "rows.csv")
    seen, fits = set(), []
    for r in rows:                                   # budget/ repeats the (0.05, 0.2, inf) recovery fits
        if r["variant"] != "hard16":
            continue
        key = (r["alpha_true"], r["b0_true"], r["budget"], r["probes"], r["seed"], r["estimator"])
        if key in seen:
            continue
        seen.add(key)
        fits.append(r)
    groups: dict[tuple, list[dict]] = {}
    for r in fits:
        groups.setdefault((float(r["alpha_true"]), float(r["b0_true"]), int(r["budget"]), r["probes"] == "True",
                           r["estimator"]), []).append(r)
    summary, per_seed = [], []
    for (alpha, b0, budget, probes, est), rs in sorted(groups.items()):
        if est == "B" or (est == "A" and alpha != 0.0):
            continue                                  # no CRB counterpart (B: other model; A misspecified)
        arm = "probe" if probes else "none"
        crs, mahal, z2 = [], [], {"theta": [], "b0": [], "alpha": []}
        hash_ok = True
        for r in rs:
            rec = by.get((alpha, b0, budget, arm, int(r["seed"])))
            if rec is None:
                continue
            hash_ok &= rec["config_hash"] == r["config_hash"]
            F = np.asarray(rec["fisher"])
            E = np.asarray(rec["_E"])                 # (3, 2) tangent basis at theta*
            th_hat = np.array([fnum(r[f"theta_{i}"]) for i in range(3)])
            th_star = np.asarray(C.EnvConfig().theta_star)
            v = E.T @ th_hat / (th_star @ th_hat)     # exact inverse of the gnomonic tangent chart
            d = np.array([v[0], v[1], fnum(r["hat_b0"]) - b0, fnum(r["hat_alpha"]) - alpha]) if est == "C" else None
            if est == "C":
                idx = [0, 1, 2, 3] if alpha > 0 else [0, 1, 2]   # alpha* = 0 is a boundary: leave alpha out
                Cov = np.linalg.inv(F)[np.ix_(idx, idx)]
                dd = d[idx]
                mahal.append(float(dd @ np.linalg.solve(Cov, dd)))
                crs.append((rec["se_theta_deg"], rec["se_b0"], rec["se_alpha"]))
                Cv = np.linalg.inv(F)
                z2["theta"].append(float(v @ np.linalg.solve(Cv[:2, :2], v)) / 2)
                z2["b0"].append(d[2] ** 2 / Cv[2, 2])
                z2["alpha"].append(d[3] ** 2 / Cv[3, 3])
            elif est == "D":
                Ftt = F[:2, :2]
                mahal.append(float(v @ Ftt @ v))
                crs.append((rec["se_theta_deg_D"], float("nan"), float("nan")))
                z2["theta"].append(float(v @ Ftt @ v) / 2)
            else:                                      # A at alpha* = 0 == C with alpha fixed at 0
                d3 = np.array([v[0], v[1], fnum(r["hat_b"]) - b0])
                Fa = F[:3, :3]
                mahal.append(float(d3 @ Fa @ d3))
                crs.append((rec["se_theta_deg_A0"], rec["se_b_A0"], float("nan")))
                CovA = np.linalg.inv(Fa)
                z2["theta"].append(float(v @ np.linalg.solve(CovA[:2, :2], v)) / 2)
                z2["b0"].append((fnum(r["hat_b"]) - b0) ** 2 / CovA[2, 2])
            per_seed.append({"alpha_true": alpha, "b0_true": b0, "budget": budget, "probes": probes, "estimator": est,
                             "seed": int(r["seed"]), "angle_deg": fnum(r["angle_deg"]), "crb_se_theta_deg": crs[-1][0],
                             "obs_se_theta_deg": fnum(r["theta_se_deg"]),
                             "hat_b0": fnum(r["hat_b0"] if est != "A" else r["hat_b"]), "crb_se_b0": crs[-1][1],
                             "obs_se_b0": fnum(r["se_b0"] if est != "A" else r["se_b"]),
                             "hat_alpha": fnum(r["hat_alpha"]), "crb_se_alpha": crs[-1][2],
                             "obs_se_alpha": fnum(r["se_alpha"]), "mahalanobis": mahal[-1]})
        n = len(crs)
        if n == 0:
            continue
        crs = np.asarray(crs)
        ang = np.array([fnum(r["angle_deg"]) for r in rs])
        dim = {"C": 4 if alpha > 0 else 3, "D": 2, "A": 3}[est]
        df = n * dim
        lo, hi = sps.chi2.ppf([0.025, 0.975], df) / df
        rms = lambda x: float(np.sqrt(np.nanmean(np.square(x))))
        row = {"alpha_true": alpha, "b0_true": b0, "budget": budget, "probes": probes, "estimator": est, "n": n,
               "config_hash_match": bool(hash_ok),
               "theta_crb_rms_deg": rms(crs[:, 0]), "theta_obs_se_mean_deg": float(np.nanmean([fnum(r["theta_se_deg"]) for r in rs])),
               "theta_emp_rmse_deg": rms(ang), "theta_ratio_emp_crb": rms(ang) / rms(crs[:, 0]),
               "mahal_per_dim": float(np.sum(mahal) / df), "mahal_band95": [float(lo), float(hi)],
               "z2_theta_mean": float(np.mean(z2["theta"]))}
        if est in ("C", "A"):
            bh = np.array([fnum(r["hat_b0"] if est == "C" else r["hat_b"]) for r in rs])
            row.update({"b0_crb_rms": rms(crs[:, 1]), "b0_obs_se_mean": float(np.nanmean([fnum(r["se_b0"] if est == "C" else r["se_b"]) for r in rs])),
                        "b0_emp_rmse": rms(bh - b0), "b0_emp_sd": float(np.std(bh, ddof=1)),
                        "b0_ratio_emp_crb": rms(bh - b0) / rms(crs[:, 1]), "z2_b0_mean": float(np.mean(z2["b0"]))})
        if est == "C":
            ah = np.array([fnum(r["hat_alpha"]) for r in rs])
            row.update({"alpha_crb_rms": rms(crs[:, 2]), "alpha_obs_se_mean": float(np.nanmean([fnum(r["se_alpha"]) for r in rs])),
                        "alpha_emp_rmse": rms(ah - alpha), "alpha_emp_sd": float(np.std(ah, ddof=1)),
                        "alpha_ratio_emp_crb": rms(ah - alpha) / rms(crs[:, 2]),
                        "z2_alpha_mean": float(np.mean(z2["alpha"])),
                        "n_alpha_hat_zero": int(np.sum(ah <= 1e-8))})
            if alpha == 0.0:   # boundary: alpha_hat ~ max(0, N(0, se^2)) => RMSE = se / sqrt(2), P(0) = 1/2
                row["alpha_boundary_pred_rmse"] = rms(crs[:, 2]) / np.sqrt(2)
        summary.append(row)
    return summary, per_seed


# ----------------------------------------------------------------------------- aggregation
def agg(recs: list[dict]) -> tuple[list[dict], list[dict]]:
    cells: dict[tuple, list[dict]] = {}
    for r in recs:
        cells.setdefault((r["alpha_true"], r["b0_true"], r["budget"], r["arm"]), []).append(r)
    summ = []
    for (a, b0, bud, arm), rs in sorted(cells.items(), key=lambda kv: (kv[0][0], kv[0][1], kv[0][2], ARMS.index(kv[0][3]))):
        col = lambda k: np.array([r[k] for r in rs], dtype=float)
        s = {"alpha_true": a, "b0_true": b0, "budget": bud, "arm": arm,
             "category": FRESH_LABEL if arm in FRESH_ARMS else "numerical evidence (pilot)", "n_seeds": len(rs),
             "rank_min": int(col("rank").min()), "n_full_rank": int(np.sum(col("rank") == 4)),
             "n_eligible_mean": float(col("n_eligible").mean())}
        for k in ("sv4", "sv1", "cond_G", "cond_G_colnorm", "svn4", "fisher_cond", "corr_cond", "se_theta_deg",
                  "se_theta_major_deg", "se_theta_minor_deg", "se_b0", "se_alpha", "corr_b0_alpha", "alpha_eff_ratio",
                  "b0_eff_ratio", "se_theta_deg_D", "pairs_full_rank_frac", "pairs_relsv_median",
                  "tie_frac_1e-09", "tie_frac_1e-06", "tie_frac_0.0001", "tie_frac_1e-6_distinct_psi", "min_top2_gap",
                  "fd_rel", "fd_maxabs", "colnorm_alpha"):
            v = col(k)
            s[f"{k}_median"], s[f"{k}_min"], s[f"{k}_max"] = float(np.median(v)), float(v.min()), float(v.max())
        summ.append(s)
    # paired ratios vs none and probe vs fresh_probe
    idx = {(r["alpha_true"], r["b0_true"], r["budget"], r["arm"], r["seed"]): r for r in recs}
    pairs = []
    comps = (("probe", "none"), ("fresh_probe", "none"), ("probe", "fresh_probe"), ("fresh_ord", "none"))
    for a in ALPHAS:
        for b0 in B0S:
            for bud in (-1, 3):
                for num, den in comps:
                    seeds = [s for s in C.PILOT_SEEDS if (a, b0, bud, num, s) in idx and (a, b0, bud, den, s) in idx]
                    row = {"alpha_true": a, "b0_true": b0, "budget": bud, "comparison": f"{num}/{den}", "n": len(seeds),
                           "category": FRESH_LABEL if "fresh" in num + den else "numerical evidence (pilot)"}
                    for prm, key in zip(PARAMS, ("se_theta_deg", "se_b0", "se_alpha")):
                        rat = np.array([idx[(a, b0, bud, num, s)][key] / idx[(a, b0, bud, den, s)][key] for s in seeds])
                        row[f"{prm}_ratio_median"] = float(np.median(rat))
                        row[f"{prm}_ratio_min"], row[f"{prm}_ratio_max"] = float(rat.min()), float(rat.max())
                        row[f"{prm}_n_lt1"] = int(np.sum(rat < 1))
                    rat = np.array([idx[(a, b0, bud, num, s)]["sv4"] / idx[(a, b0, bud, den, s)]["sv4"] for s in seeds])
                    row["sv4_ratio_median"] = float(np.median(rat))
                    pairs.append(row)
    return summ, pairs


# ----------------------------------------------------------------------------- text tables
def table(rows: list[dict], cols: list[tuple[str, str, str]]) -> str:
    head = "  ".join(f"{h:>{len(h) if len(h) > 7 else 7}}" for h, _, _ in cols)
    lines = [head]
    for r in rows:
        cells = []
        for h, k, f in cols:
            v = r.get(k, float("nan"))
            w = len(h) if len(h) > 7 else 7
            cells.append(f"{v:>{w}{f}}" if isinstance(v, (int, float)) and not isinstance(v, bool) else f"{str(v):>{w}}")
        lines.append("  ".join(cells))
    return "\n".join(lines)


def text_report(summ, pairs, comp) -> str:
    out = ["Numerical evidence (pilot seeds 1000-1009). Population quantities at the TRUE parameters with the",
           "true argmax frozen, conditional on the realised eligible design. Not H1-H3 evidence.",
           f"Rows for arms fresh_probe / fresh_ord and comparisons against them: {FRESH_LABEL}",
           "(docs/DESIGN.md §0, condition 7); not part of the prespecified protocol.", ""]
    out.append("== Rank and conditioning of G = d p / d (v1, v2, b0, alpha) (medians over seeds; min/max where shown) ==")
    out.append(table(summ, [("alpha", "alpha_true", "g"), ("b0", "b0_true", "g"), ("bud", "budget", "d"), ("arm", "arm", "s"),
                            ("rank_min", "rank_min", "d"), ("n_elig", "n_eligible_mean", ".0f"),
                            ("s_min", "sv4_median", ".3g"), ("s_min_lo", "sv4_min", ".3g"), ("s_max", "sv1_median", ".3g"),
                            ("cond", "cond_G_median", ".3g"), ("cond_max", "cond_G_max", ".3g"),
                            ("cond_cn", "cond_G_colnorm_median", ".3g"), ("condF", "fisher_cond_median", ".3g"),
                            ("cond_corr", "corr_cond_median", ".3g"), ("pairs_fr", "pairs_full_rank_frac_median", ".3f"),
                            ("fd_rel_max", "fd_rel_max", ".1e")]))
    out.append("")
    out.append("== Cramer-Rao SEs (medians over seeds) ==")
    out.append(table(summ, [("alpha", "alpha_true", "g"), ("b0", "b0_true", "g"), ("bud", "budget", "d"), ("arm", "arm", "s"),
                            ("se_th_deg", "se_theta_deg_median", ".3f"), ("major", "se_theta_major_deg_median", ".3f"),
                            ("minor", "se_theta_minor_deg_median", ".3f"), ("se_th_D", "se_theta_deg_D_median", ".3f"),
                            ("se_b0", "se_b0_median", ".4f"), ("se_alpha", "se_alpha_median", ".2e"),
                            ("corr_b0a", "corr_b0_alpha_median", ".3f"), ("eff_alpha", "alpha_eff_ratio_median", ".3f"),
                            ("eff_b0", "b0_eff_ratio_median", ".3f")]))
    out.append("")
    out.append("== Near ties at theta* (A3), eligible decisions; medians [max] over seeds ==")
    out.append(table(summ, [("alpha", "alpha_true", "g"), ("b0", "b0_true", "g"), ("bud", "budget", "d"), ("arm", "arm", "s"),
                            ("tie<1e-9", "tie_frac_1e-09_max", ".2e"), ("tie<1e-6", "tie_frac_1e-06_max", ".2e"),
                            ("tie<1e-4", "tie_frac_0.0001_median", ".2e"), ("tie<1e-4max", "tie_frac_0.0001_max", ".2e"),
                            ("min_gap", "min_top2_gap_min", ".2e")]))
    out.append("")
    out.append("== Paired CRB SE ratios (per seed; median [min, max], #seeds ratio<1 of 10); comparisons with "
               f"fresh_probe / fresh_ord: {FRESH_LABEL} ==")
    pr = []
    for p in pairs:
        q = dict(p)
        for prm in PARAMS:
            q[prm] = f"{p[f'{prm}_ratio_median']:.3f} [{p[f'{prm}_ratio_min']:.3f},{p[f'{prm}_ratio_max']:.3f}] {p[f'{prm}_n_lt1']}"
        pr.append(q)
    out.append(table(pr, [("alpha", "alpha_true", "g"), ("b0", "b0_true", "g"), ("bud", "budget", "d"),
                          ("comparison", "comparison", "s"), ("theta" + " " * 25, "theta", "s"),
                          ("b0" + " " * 28, "b0", "s"), ("alpha" + " " * 25, "alpha", "s"),
                          ("s_min", "sv4_ratio_median", ".3f")]))
    out.append("")
    out.append("== CRB vs empirical spread of fitted estimators (results/pilot/validation, 10 seeds per row) ==")
    out.append("theta: RMS angle error vs RMS CRB SE (deg). mahal/dim: mean standardised squared error; ~1 if the CRB")
    out.append("describes the spread; band = chi^2 95% range for n*dim degrees of freedom. alpha* = 0 rows exclude alpha.")
    rows = []
    for r in comp:
        q = dict(r)
        q["band"] = f"[{r['mahal_band95'][0]:.2f},{r['mahal_band95'][1]:.2f}]"
        q["P"] = int(r["probes"])
        rows.append(q)
    out.append(table(rows, [("alpha", "alpha_true", "g"), ("b0", "b0_true", "g"), ("bud", "budget", "d"), ("P", "P", "d"),
                            ("est", "estimator", "s"), ("th_crb", "theta_crb_rms_deg", ".3f"),
                            ("th_obs", "theta_obs_se_mean_deg", ".3f"), ("th_emp", "theta_emp_rmse_deg", ".3f"),
                            ("b0_crb", "b0_crb_rms", ".4f"), ("b0_obs", "b0_obs_se_mean", ".4f"), ("b0_emp", "b0_emp_rmse", ".4f"),
                            ("a_crb", "alpha_crb_rms", ".2e"), ("a_obs", "alpha_obs_se_mean", ".2e"),
                            ("a_emp", "alpha_emp_rmse", ".2e"), ("a_bdry", "alpha_boundary_pred_rmse", ".2e"),
                            ("a_at0", "n_alpha_hat_zero", "g"),
                            ("mahal/dim", "mahal_per_dim", ".2f"), ("band", "band", "s"), ("hash_ok", "config_hash_match", "s")]))
    return "\n".join(out) + "\n"


# ----------------------------------------------------------------------------- figures
def figures(recs: list[dict], comp: list[dict]) -> list[str]:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    ink, ink2, grid, surface = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
    series = {"probe/none": "#2a78d6", "fresh_probe/none": "#eb6834", "fresh_ord/none": "#1baf7a"}
    plt.rcParams.update({"font.size": 9, "axes.edgecolor": ink2, "axes.labelcolor": ink, "xtick.color": ink2,
                         "ytick.color": ink2, "axes.facecolor": surface, "figure.facecolor": surface})
    idx = {(r["alpha_true"], r["b0_true"], r["budget"], r["arm"], r["seed"]): r for r in recs}
    cells = [(a, b0, bud) for bud in (-1, 3) for a in ALPHAS for b0 in B0S]
    labels = [f"α*={a:g}\nb0*={b0:g}\n{'B=∞' if bud < 0 else f'B={bud}'}" for a, b0, bud in cells]
    fig, axes = plt.subplots(3, 1, figsize=(10, 8.2), sharex=True)
    for ax, (prm, key) in zip(axes, zip(PARAMS, ("se_theta_deg", "se_b0", "se_alpha"))):
        ax.axhline(1.0, color=ink2, lw=1, zorder=1)
        for k, (comp_name, colr) in enumerate(series.items()):
            num, den = comp_name.split("/")
            for i, (a, b0, bud) in enumerate(cells):
                rat = [idx[(a, b0, bud, num, s)][key] / idx[(a, b0, bud, den, s)][key] for s in C.PILOT_SEEDS
                       if (a, b0, bud, num, s) in idx]
                x = i + (k - 1) * 0.24
                ax.scatter(np.full(len(rat), x), rat, s=14, color=colr, alpha=0.55, lw=0, zorder=2)
                ax.plot([x - 0.09, x + 0.09], [np.median(rat)] * 2, color=colr, lw=2, zorder=3,
                        label=comp_name if i == 0 else None)
        ax.set_ylabel({"theta": "CRB SE ratio, θ angle", "b0": "CRB SE ratio, b0", "alpha": "CRB SE ratio, α"}[prm])
        ax.grid(axis="y", color=grid, lw=0.8, zorder=0)
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].legend(frameon=False, ncol=3, loc="lower left", bbox_to_anchor=(0, 1.02))
    axes[-1].set_xticks(range(len(cells)), labels, fontsize=7.5)
    fig.suptitle("Paired Cramér–Rao SE ratios against the no-probe arm (dots: seeds; bar: median). "
                 "Numerical evidence (pilot seeds 1000–1009)", fontsize=9.5, color=ink, x=0.01, ha="left")
    fig.tight_layout()
    f1 = OUT / "crb_ratio_paired.png"
    fig.savefig(f1, dpi=150)
    plt.close(fig)

    # CRB vs empirical spread
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.6))
    est_col = {"C": "#2a78d6", "D": "#eb6834", "A": "#1baf7a"}
    specs = (("theta", "theta_crb_rms_deg", "theta_emp_rmse_deg", "θ angle (deg)"),
             ("b0", "b0_crb_rms", "b0_emp_rmse", "b0"), ("alpha", "alpha_crb_rms", "alpha_emp_rmse", "α (α*>0 cells)"))
    for ax, (prm, kx, ky, title) in zip(axes, specs):
        xs = []
        for est, colr in est_col.items():
            rows = [r for r in comp if r["estimator"] == est and kx in r and not (prm == "alpha" and r["alpha_true"] == 0)]
            if not rows:
                continue
            x = np.array([r[kx] for r in rows]); y = np.array([r[ky] for r in rows])
            mk = ["o" if not r["probes"] else "s" for r in rows]
            for xi, yi, m in zip(x, y, mk):
                ax.scatter(xi, yi, s=26, marker=m, color=colr, edgecolor=surface, lw=1.2, zorder=3)
            ax.scatter([], [], s=26, color=colr, label=f"estimator {est}" + (" (α*=0)" if est == "A" else ""))
            xs += list(x) + list(y)
        lo, hi = 0.0, max(xs) * 1.12
        ax.plot([lo, hi], [lo, hi], color=ink2, lw=1, zorder=1)
        ax.set_xlim(lo, hi); ax.set_ylim(lo, hi)
        ax.set_aspect("equal")
        ax.set_xlabel("RMS Cramér–Rao SE"); ax.set_ylabel("empirical RMSE over 10 seeds")
        ax.set_title(title, fontsize=9, color=ink)
        ax.grid(color=grid, lw=0.8, zorder=0)
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].scatter([], [], s=26, marker="o", color=ink2, label="no probes")
    axes[0].scatter([], [], s=26, marker="s", color=ink2, label="probes")
    axes[0].legend(frameon=False, fontsize=7.5)
    fig.suptitle("CRB vs empirical estimator spread (line: equality). Numerical evidence (pilot seeds 1000–1009)",
                 fontsize=9.5, color=ink, x=0.01, ha="left")
    fig.tight_layout()
    f2 = OUT / "crb_vs_empirical.png"
    fig.savefig(f2, dpi=150)
    plt.close(fig)
    return [str(f1.relative_to(ROOT)), str(f2.relative_to(ROOT))]


# ----------------------------------------------------------------------------- main
def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--workers", type=int, default=None)
    ap.add_argument("--seeds", type=int, nargs="*", default=list(C.PILOT_SEEDS))
    args = ap.parse_args(argv)
    if any(s not in C.PILOT_SEEDS for s in args.seeds):
        raise PermissionError("only pilot seeds 1000-1009 are allowed")
    t0 = time.perf_counter()
    tasks = [(a, b0, s, bud) for a in ALPHAS for b0 in B0S for bud in BUDGETS for s in args.seeds]
    recs = [r for rs in parallel_map(run_task, tasks, args.workers) for r in rs]
    summ, pairs = agg(recs)
    comp, comp_seed = empirical_compare(recs)
    OUT.mkdir(parents=True, exist_ok=True)
    flat = [{k: v for k, v in r.items() if k not in ("fisher", "crb_corr", "_E", "fisher_eig")} | {
        "fisher_eig": r["fisher_eig"]} for r in recs]
    write_rows_csv(flat, OUT / "simulator_rank_seeds.csv")
    write_json(recs, OUT / "simulator_rank_seeds.json")
    write_rows_csv(summ, OUT / "simulator_rank_cells.csv")
    write_rows_csv(pairs, OUT / "simulator_rank_paired.csv")
    write_rows_csv(comp, OUT / "crb_vs_empirical.csv")
    write_rows_csv(comp_seed, OUT / "crb_vs_empirical_seeds.csv")
    txt = text_report(summ, pairs, comp)
    (OUT / "tables.txt").write_text(txt)
    figs = figures(recs, comp)
    wall = time.perf_counter() - t0
    checks = {"n_units": len(recs), "all_full_rank": all(r["rank"] == 4 for r in recs),
              "replica_matches_simulate_all": all(r["replica_matches_simulate"] for r in recs if r["arm"] in ("none", "probe")),
              "fd_rel_max": max(r["fd_rel"] for r in recs), "fd_maxabs_max": max(r["fd_maxabs"] for r in recs),
              "frozen_vs_hard_maxabs_max": max(r["frozen_vs_hard_maxabs"] for r in recs),
              "p_vs_generator_maxabs_max": max(r["p_vs_generator_maxabs"] for r in recs if r["arm"] in ("none", "probe")),
              "belief_vs_generator_maxabs_max": max(r["belief_vs_generator_maxabs"] for r in recs),
              "tie_frac_1e-6_max": max(r["tie_frac_1e-06"] for r in recs),
              "min_top2_gap": min(r["min_top2_gap"] for r in recs),
              "config_hash_match_all": all(r["config_hash_match"] for r in comp)}
    write_json({"label": "Numerical evidence (pilot)",
                "fresh_state_control": {"arms": list(FRESH_ARMS), "label": FRESH_LABEL,
                                        "source": "docs/DESIGN.md §0, condition 7",
                                        "note": "the fresh_probe / fresh_ord arms and every comparison against them "
                                                "are not part of the prespecified protocol"},
                "checks": checks, "cells": summ, "paired": pairs,
                "crb_vs_empirical": comp, "figures": figs, "wall_s": wall}, OUT / "simulator_rank_summary.json")
    write_json(manifest(config_hashes=[r["config_hash"] for r in recs if r["config_hash"]], extra={"script": "experiments/theory/simulator_rank.py", "seeds": args.seeds,
                               "wall_s": wall, "fresh_stream_components": {c: rng.COMPONENT[c] for c in (FRESH_INIT, FRESH_ROBOT)}}),
               OUT / "manifest.json")
    print(txt)
    print("checks:", checks)
    print(f"wall {wall:.1f} s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
