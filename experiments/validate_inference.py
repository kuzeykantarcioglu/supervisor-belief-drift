"""Inference validation on pilot seeds (Phase 2, docs/DESIGN.md §5.3, §8 M2).

Parameter recovery and optimisation sanity checks on CORRECTLY SPECIFIED recency data. This is
validation only: it is NOT evidence for H1, H2 or H3 and it never touches main seeds 0-19.

Parts (each a sub-command; ``all`` runs every part, sharing identical fits):
  recovery   recency alpha in {0.05, 0.30} x b0 in {0.2, 0.8} and alpha = 0 x b0 in {0.2, 0.8};
             both probe arms; unlimited budget; matched beta/c; all four estimators; 16 starts.
             Reports theta cosine/angle, b0/alpha (C) and b (A, B) against truth, belief-path RMSE,
             at-bound counts, start agreement, Clarke stationarity, near ties, convergence, observed
             Fisher standard errors and held-out NLL / excess NLL. The alpha = 0 cells add the
             frequency of alpha_hat == 0 and the A-vs-C objective / NLL gap.
  smoothing  the same units refitted two-stage with tau in {0.01, 0.05} (tau-logsumexp, then
             hard-max polish; selection on the hard objective) against the hard-max fit.
  init       16 vs 64 deterministic starts on the first 3 pilot seeds of every recovery cell. The
             Fibonacci directions for 64 starts are NOT a superset of the 16-start ones.
  modes      anti-aligned local modes (truth-free: > 90 deg from the selected optimum; and, for
             evaluation only, cos(theta_mode, theta*) < 0) with their objective gaps, from the
             recovery (16-start) and init (64-start) fits. Needs no extra fits.
  budget     recency alpha = 0.05, b0 = 0.2, budget 3 vs unlimited, both arms: eligible counts and
             recovery.

Truth (theta*, b0*, alpha*, true belief path) is used for evaluation only, never for fitting,
selection or initialisation. No setting here was tuned.

Outputs:  results/pilot/validation/<part>/{rows.csv, summary.json, tables.txt, manifest.json}
          full per-unit fit JSONs under results/raw/pilot/validation/units/ (gitignored).

Run:  .venv/bin/python experiments/validate_inference.py all --workers 10
"""
from __future__ import annotations

import os

for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
           "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_k, "1")       # before numpy is imported (same values as experiment.THREAD_ENV)

import argparse  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from collections import defaultdict  # noqa: E402
from pathlib import Path  # noqa: E402
from typing import Callable, Iterable, Sequence  # noqa: E402

import numpy as np  # noqa: E402

from supervisor_belief_drift import config as C  # noqa: E402
from supervisor_belief_drift import experiment as X  # noqa: E402
from supervisor_belief_drift import metrics as M  # noqa: E402
from supervisor_belief_drift import model  # noqa: E402

OUT = "pilot/validation"
ESTS: tuple[str, ...] = ("A", "B", "C", "D")
DRIFT_CELLS: tuple[tuple[float, float], ...] = tuple((a, b0) for a in (0.05, 0.30) for b0 in (0.2, 0.8))
ZERO_CELLS: tuple[tuple[float, float], ...] = ((0.0, 0.2), (0.0, 0.8))
ARMS: tuple[bool, ...] = (False, True)
BUDGET_CELL: tuple[float, float] = (0.05, 0.2)
BUDGETS: tuple[int | None, ...] = (None, 3)
N_INIT_SEEDS = 3
VARIANTS: dict[str, C.EstimatorConfig] = {
    "hard16": C.EstimatorConfig(),
    "tau0.01": C.EstimatorConfig(tau=0.01),
    "tau0.05": C.EstimatorConfig(tau=0.05),
    "hard64": C.EstimatorConfig(n_starts=64),
}
BOUND_TOL = 1e-8          # same as diagnostics.at_bound_flags
CHANGE_DEG = 0.1          # init: selected optimum "changed" if theta moves more than this ...
CHANGE_OBJ = 1e-3         # ... or the objective moves more than this (= START_AGREEMENT_TOL)
OBJ_EPS = 1e-6            # objective differences below this count as equal


# ----------------------------------------------------------------------------- units and tasks
def recency_unit(alpha: float, b0: float, probes: bool, seed: int, budget: int | None = None) -> C.UnitConfig:
    """Correctly specified recency dataset (matched beta = 10, c = 0.5). Pilot seeds only."""
    if seed not in C.PILOT_SEEDS:
        raise PermissionError(f"seed {seed} is not a pilot seed; validation uses pilot seeds only")
    sup = C.SupervisorConfig(kind="recency", b0=b0, alpha=alpha, budget=budget)
    return C.UnitConfig(supervisor=sup, protocol=C.ProtocolConfig(probes=probes), seed=seed)


Task = tuple[float, float, bool, int, "int | None", str]   # (alpha, b0, probes, seed, budget, variant)


def recovery_tasks(seeds: Sequence[int]) -> list[Task]:
    return [(a, b0, p, s, None, "hard16") for a, b0 in DRIFT_CELLS + ZERO_CELLS for p in ARMS for s in seeds]


def smoothing_tasks(seeds: Sequence[int]) -> list[Task]:
    return [(a, b0, p, s, None, v) for a, b0, p, s, _, _ in recovery_tasks(seeds)
            for v in ("hard16", "tau0.01", "tau0.05")]


def init_tasks(seeds: Sequence[int]) -> list[Task]:
    return [(a, b0, p, s, None, v) for a, b0 in DRIFT_CELLS + ZERO_CELLS for p in ARMS
            for s in seeds[:N_INIT_SEEDS] for v in ("hard16", "hard64")]


def budget_tasks(seeds: Sequence[int]) -> list[Task]:
    a, b0 = BUDGET_CELL
    return [(a, b0, p, s, bud, "hard16") for bud in BUDGETS for p in ARMS for s in seeds]


# ----------------------------------------------------------------------------- per-fit extras
def fisher_se(fisher: dict) -> dict:
    """Standard errors from the observed information of the unpenalised NLL (frozen argmax piece).
    theta_se_deg = sqrt(trace of the 2x2 tangent block of H^-1), in degrees. nan if H is not PD."""
    H = np.asarray(fisher["matrix"], dtype=np.float64)
    names = list(fisher["names"])
    ev = np.linalg.eigvalsh(H)
    out = {"fisher_min_eig": float(ev[0]), "fisher_max_eig": float(ev[-1]),
           "theta_se_deg": float("nan"), "se_b": float("nan"), "se_b0": float("nan"), "se_alpha": float("nan")}
    if ev[0] > 0:
        Hi = np.linalg.inv(H)
        out["theta_se_deg"] = float(np.degrees(np.sqrt(Hi[0, 0] + Hi[1, 1])))
        for k in ("b", "b0", "alpha"):
            if k in names:
                i = names.index(k)
                out[f"se_{k}"] = float(np.sqrt(Hi[i, i]))
    if fisher.get("belief_efficient_eigvals") is not None:
        out["belief_eff_min_eig"] = float(min(fisher["belief_efficient_eigvals"]))
    return out


def mode_extras(fit: dict, theta_star: np.ndarray) -> dict:
    """Multi-start mode summary: second-mode gap and anti-aligned modes (truth-free: > 90 deg from
    the selected theta; evaluation-only: cos with theta* < 0)."""
    modes = fit["diagnostics"]["modes"]
    gaps = [m["objective_gap"] for m in modes[1:]]
    anti = [m["objective_gap"] for m in modes[1:] if m["angle_to_best_deg"] > 90.0]
    anti_t = [m["objective_gap"] for m in modes if M.cosine(np.asarray(m["theta"]), theta_star) < 0]
    return {"second_mode_gap": min(gaps) if gaps else float("nan"),
            "n_anti_modes": len(anti), "anti_min_gap": min(anti) if anti else float("nan"),
            "n_modes_neg_truth": len(anti_t), "neg_truth_min_gap": min(anti_t) if anti_t else float("nan"),
            "best_neg_truth": bool(M.cosine(np.asarray(fit["theta"]), theta_star) < 0)}


def belief_extras(est: str, fit: dict, outcome: np.ndarray, belief_true: np.ndarray, ep_eligible: np.ndarray) -> dict:
    """Fitted vs true belief path (evaluation only): RMSE over episodes and over eligible decisions."""
    p = fit["params"]
    if est in ("A", "B"):
        path = np.full(belief_true.shape, p["b"])
    elif est == "C":
        path = model.recency_path(p["b0"], p["alpha"], outcome)
    else:
        path = belief_true
    return {"belief_path_rmse_ep": float(np.sqrt(np.mean((path - belief_true) ** 2))),
            "belief_path_rmse_dec": float(np.sqrt(np.mean((path[ep_eligible] - belief_true[ep_eligible]) ** 2))),
            "mean_true_belief_dec": float(np.mean(belief_true[ep_eligible]))}


def run_task(task: Task) -> dict:
    """Simulate one unit, fit A-D with the variant's EstimatorConfig (experiment.run_unit), and
    return flat per-estimator rows with extra diagnostics. Full fits are saved under results/raw/."""
    alpha, b0, probes, seed, budget, variant = task
    unit = recency_unit(alpha, b0, probes, seed, budget)
    t0 = time.perf_counter()
    res = X.run_unit(unit, VARIANTS[variant], ESTS, None, return_sim=True)
    wall = time.perf_counter() - t0
    sim = res.pop("sim")
    X.write_json(res, X.DEFAULT_ROOT / "raw" / OUT / "units" / f"{res['unit_id']}.json")
    ts = np.asarray(sim.truth.theta_star, dtype=np.float64)
    ep_el = np.asarray(sim.train.features.episode)[np.asarray(sim.train.features.eligible, dtype=bool)]
    rows = []
    for row in res["rows"]:
        est = row["estimator"]
        fit = res["fits"][est]
        d = fit["diagnostics"]
        bs = fit["starts"][d["best_start"]]
        r = {"variant": variant, "n_starts": VARIANTS[variant].n_starts, "tau": VARIANTS[variant].tau,
             "alpha_true": alpha, "b0_true": b0, **row,
             "train_objective_exact": fit["objective"], "train_nll_sum": fit["nll"],
             "best_start_success": bool(bs["success"]),
             "n_start_success": int(sum(bool(s["success"]) for s in fit["starts"])),
             "clarke_n_tied": int(d["clarke"]["n_tied"]), "clarke_proj_grad_inf": d["clarke"]["projected_grad_inf"],
             "near_tie_frac_1e-6": d["near_tie_frac_1e-6"], "train_ece": d["calibration"]["ece"],
             "fit_wall_s": res["timing"]["fit_s"][est], "unit_wall_s": wall,
             **fisher_se(d["fisher"]), **mode_extras(fit, ts),
             **belief_extras(est, fit, np.asarray(sim.train.outcome, dtype=np.float64),
                             np.asarray(sim.truth.belief_train, dtype=np.float64), ep_el)}
        if "smoothed" in bs:
            r["smooth_to_polish_deg"] = M.angle_deg(np.asarray(bs["smoothed"]["theta"]), np.asarray(fit["theta"]))
        rows.append(X.json_safe(r))
    return {"task": list(task), "rows": rows, "config_hash": res["config_hash"]}


def run_all_tasks(tasks: Iterable[Task], workers: int) -> dict[Task, dict]:
    """Deduplicated parallel run; returns {task: result}."""
    uniq = list(dict.fromkeys(tasks))
    return dict(zip(uniq, X.parallel_map(run_task, uniq, workers)))


# ----------------------------------------------------------------------------- aggregation helpers
def col(rows: Sequence[dict], k: str) -> np.ndarray:
    return np.array([np.nan if r.get(k) is None else float(r[k]) for r in rows], dtype=np.float64)


def nanstat(f: Callable, v: np.ndarray) -> float:
    v = v[np.isfinite(v)]
    return float(f(v)) if v.size else float("nan")


def group(rows: Iterable[dict], keys: Sequence[str]) -> dict[tuple, list[dict]]:
    g: dict[tuple, list[dict]] = defaultdict(list)
    for r in rows:
        g[tuple(r[k] for k in keys)].append(r)
    return dict(g)


def err_stats(est: np.ndarray, truth: np.ndarray) -> dict:
    e = est - truth
    return {"mean": nanstat(np.mean, est), "bias": nanstat(np.mean, e), "sd": nanstat(lambda v: np.std(v, ddof=1), est),
            "rmse": nanstat(lambda v: np.sqrt(np.mean(v ** 2)), e), "min": nanstat(np.min, est),
            "max": nanstat(np.max, est)}


def bound_count(rows: Sequence[dict], name: str) -> int:
    return int(sum(name in str(r.get("at_bound") or "").split(";") for r in rows))


def recovery_stats(rs: Sequence[dict]) -> dict:
    """Seed-level aggregate for one (cell, arm, estimator, variant)."""
    ang = col(rs, "angle_deg")
    out = {
        "n": len(rs), "cos_mean": nanstat(np.mean, col(rs, "cosine")), "cos_min": nanstat(np.min, col(rs, "cosine")),
        "angle_mean": nanstat(np.mean, ang), "angle_median": nanstat(np.median, ang),
        "angle_max": nanstat(np.max, ang), "angle_rmse": nanstat(lambda v: np.sqrt(np.mean(v ** 2)), ang),
        "theta_se_deg_mean": nanstat(np.mean, col(rs, "theta_se_deg")),
        "n_converged": int(sum(bool(r["fit_converged"]) for r in rs)),
        "n_best_start_success": int(sum(bool(r["best_start_success"]) for r in rs)),
        "at_bound_b": bound_count(rs, "b"), "at_bound_b0": bound_count(rs, "b0"),
        "at_bound_alpha": bound_count(rs, "alpha"),
        "starts_within_tol_mean": nanstat(np.mean, col(rs, "starts_within_tol")),
        "starts_within_tol_min": nanstat(np.min, col(rs, "starts_within_tol")),
        "starts_max_angle_max": nanstat(np.max, col(rs, "starts_max_angle_deg")),
        "n_modes_mean": nanstat(np.mean, col(rs, "n_modes")),
        "clarke_inf_median": nanstat(np.median, col(rs, "clarke_inf")),
        "clarke_inf_max": nanstat(np.max, col(rs, "clarke_inf")),
        "clarke_n_tied_mean": nanstat(np.mean, col(rs, "clarke_n_tied")),
        "near_tie_1e-4_mean": nanstat(np.mean, col(rs, "near_tie_frac_1e-4")),
        "near_tie_1e-6_mean": nanstat(np.mean, col(rs, "near_tie_frac_1e-6")),
        "nll_mean": nanstat(np.mean, col(rs, "nll")), "nll_true_p_mean": nanstat(np.mean, col(rs, "nll_true_p")),
        "excess_nll_mean": nanstat(np.mean, col(rs, "excess_nll")),
        "excess_nll_sd": nanstat(lambda v: np.std(v, ddof=1), col(rs, "excess_nll")),
        "brier_mean": nanstat(np.mean, col(rs, "brier")),
        "belief_rmse_dec_mean": nanstat(np.mean, col(rs, "belief_path_rmse_dec")),
        "n_eligible_mean": nanstat(np.mean, col(rs, "n_train_eligible")),
        "fit_wall_s_mean": nanstat(np.mean, col(rs, "fit_wall_s")),
    }
    est = rs[0]["estimator"]
    if est == "C":
        out["b0"] = err_stats(col(rs, "hat_b0"), col(rs, "b0_true"))
        out["alpha"] = err_stats(col(rs, "hat_alpha"), col(rs, "alpha_true"))
        out["se_b0_mean"] = nanstat(np.mean, col(rs, "se_b0"))
        out["se_alpha_mean"] = nanstat(np.mean, col(rs, "se_alpha"))
        out["n_alpha_hat_zero"] = int(np.sum(col(rs, "hat_alpha") <= BOUND_TOL))
    if est in ("A", "B"):
        out["b_hat_mean"] = nanstat(np.mean, col(rs, "hat_b"))
        out["mean_true_belief_dec"] = nanstat(np.mean, col(rs, "mean_true_belief_dec"))
        out["se_b_mean"] = nanstat(np.mean, col(rs, "se_b"))
    return out


# ----------------------------------------------------------------------------- text tables
def fmt(v, spec: str) -> str:
    if v is None or (isinstance(v, float) and not np.isfinite(v)):
        return "nan"
    return format(v, spec)


def table(rows: Sequence[dict], columns: Sequence[tuple[str, str, str]]) -> str:
    """Fixed-width text table; columns are (key, header, format spec)."""
    cells = [[h for _, h, _ in columns]] + [[fmt(r.get(k), f) for k, _, f in columns] for r in rows]
    w = [max(len(c[i]) for c in cells) for i in range(len(columns))]
    return "\n".join("  ".join(c[i].rjust(w[i]) for i in range(len(columns))) for c in cells)


def cell_label(alpha: float, b0: float) -> str:
    return f"a={alpha:g},b0={b0:g}"


# ----------------------------------------------------------------------------- parts
def summarise_recovery(rows: list[dict]) -> tuple[dict, str]:
    rows = [r for r in rows if r["variant"] == "hard16" and r["budget"] == -1]
    summ: dict = {"cells": {}}
    flat = []
    for (a, b0, p, est), rs in sorted(group(rows, ("alpha_true", "b0_true", "probes", "estimator")).items()):
        st = recovery_stats(rs)
        summ["cells"][f"{cell_label(a, b0)},probes={int(p)},{est}"] = st
        f = {"cell": cell_label(a, b0), "P": int(p), "est": est, **{k: v for k, v in st.items() if not isinstance(v, dict)}}
        for k in ("b0", "alpha"):
            if k in st:
                f.update({f"{k}_{s}": st[k][s] for s in ("mean", "bias", "sd", "rmse")})
        flat.append(f)
    # alpha = 0: alpha_hat == 0 frequency and A-vs-C gap (paired by dataset)
    zero = []
    for (a, b0, p, s), rs in sorted(group([r for r in rows if r["alpha_true"] == 0.0],
                                          ("alpha_true", "b0_true", "probes", "seed")).items()):
        by = {r["estimator"]: r for r in rs}
        A, Cr = by["A"], by["C"]
        thA = np.array([A[f"theta_{i}"] for i in range(3)])
        thC = np.array([Cr[f"theta_{i}"] for i in range(3)])
        zero.append({"cell": cell_label(a, b0), "P": int(p), "seed": s, "alpha_hat": Cr["hat_alpha"],
                     "alpha_hat_zero": bool(Cr["hat_alpha"] <= BOUND_TOL), "b0_hat": Cr["hat_b0"], "b_hat_A": A["hat_b"],
                     "objC_minus_objA": Cr["train_objective_exact"] - A["train_objective_exact"],
                     "nllA_minus_nllC": A["train_nll_sum"] - Cr["train_nll_sum"],
                     "angle_A_C_deg": M.angle_deg(thA, thC), "heldout_nllA_minus_nllC": A["nll"] - Cr["nll"],
                     "cos_A": A["cosine"], "cos_C": Cr["cosine"]})
    zsum = {}
    for (cell, p), zs in sorted(group(zero, ("cell", "P")).items()):
        zsum[f"{cell},probes={p}"] = {
            "n": len(zs), "n_alpha_hat_zero": int(sum(z["alpha_hat_zero"] for z in zs)),
            "alpha_hat_max": float(max(z["alpha_hat"] for z in zs)),
            "objC_minus_objA_min": float(min(z["objC_minus_objA"] for z in zs)),
            "objC_minus_objA_max": float(max(z["objC_minus_objA"] for z in zs)),
            "nllA_minus_nllC_min": float(min(z["nllA_minus_nllC"] for z in zs)),
            "nllA_minus_nllC_max": float(max(z["nllA_minus_nllC"] for z in zs)),
            "angle_A_C_max": float(max(z["angle_A_C_deg"] for z in zs)),
            "heldout_nllA_minus_nllC_mean": float(np.mean([z["heldout_nllA_minus_nllC"] for z in zs]))}
    summ["alpha0_pairs"] = zero
    summ["alpha0"] = zsum
    summ["note"] = ("Correctly specified recency data, pilot seeds; parameter recovery / sanity check only, "
                    "not H1/H2/H3 evidence. Prior N(0.5,1) on b, b0, alpha contributes 0.125 nats at alpha=0, "
                    "so objC - objA = +0.125 exactly when C sits at alpha=0 with b0=b.")
    txt = ["== Recovery: theta (all estimators) ==",
           table(flat, [("cell", "cell", "s"), ("P", "P", "d"), ("est", "est", "s"), ("n", "n", "d"),
                        ("cos_mean", "cos_mean", ".6f"), ("cos_min", "cos_min", ".6f"),
                        ("angle_mean", "ang_mean", ".3f"), ("angle_rmse", "ang_rmse", ".3f"),
                        ("angle_max", "ang_max", ".3f"), ("theta_se_deg_mean", "se_ang", ".3f"),
                        ("nll_mean", "nll_ho", ".5f"), ("nll_true_p_mean", "nll_p*", ".5f"),
                        ("excess_nll_mean", "excess", ".5f"), ("belief_rmse_dec_mean", "b_rmse", ".4f")]),
           "", "== Recovery: belief parameters ==",
           table([f for f in flat if f["est"] in ("A", "B", "C")],
                 [("cell", "cell", "s"), ("P", "P", "d"), ("est", "est", "s"),
                  ("b_hat_mean", "b_hat", ".4f"), ("mean_true_belief_dec", "b_true_dec", ".4f"),
                  ("se_b_mean", "se_b", ".4f"),
                  ("b0_mean", "b0_hat", ".4f"), ("b0_bias", "b0_bias", "+.4f"), ("b0_sd", "b0_sd", ".4f"),
                  ("b0_rmse", "b0_rmse", ".4f"), ("se_b0_mean", "se_b0", ".4f"),
                  ("alpha_mean", "a_hat", ".4f"), ("alpha_bias", "a_bias", "+.4f"), ("alpha_sd", "a_sd", ".4f"),
                  ("alpha_rmse", "a_rmse", ".4f"), ("se_alpha_mean", "se_a", ".4f"),
                  ("at_bound_b", "bnd_b", "d"), ("at_bound_b0", "bnd_b0", "d"), ("at_bound_alpha", "bnd_a", "d")]),
           "", "== Recovery: optimisation diagnostics ==",
           table(flat, [("cell", "cell", "s"), ("P", "P", "d"), ("est", "est", "s"),
                        ("n_converged", "conv", "d"), ("n_best_start_success", "best_ok", "d"),
                        ("starts_within_tol_mean", "agree_mean", ".1f"), ("starts_within_tol_min", "agree_min", ".0f"),
                        ("starts_max_angle_max", "agree_maxang", ".4f"), ("n_modes_mean", "modes", ".1f"),
                        ("clarke_inf_median", "clarke_med", ".2e"), ("clarke_inf_max", "clarke_max", ".2e"),
                        ("clarke_n_tied_mean", "n_tied", ".1f"), ("near_tie_1e-4_mean", "tie1e-4", ".2e"),
                        ("near_tie_1e-6_mean", "tie1e-6", ".2e"), ("n_eligible_mean", "n_elig", ".0f"),
                        ("fit_wall_s_mean", "fit_s", ".2f")]),
           "", "== alpha = 0 cells: C vs A (per seed) ==",
           table(zero, [("cell", "cell", "s"), ("P", "P", "d"), ("seed", "seed", "d"), ("alpha_hat", "a_hat", ".3e"),
                        ("b0_hat", "b0_hat", ".4f"), ("b_hat_A", "b_A", ".4f"),
                        ("objC_minus_objA", "objC-objA", "+.6f"), ("nllA_minus_nllC", "nllA-nllC", "+.6f"),
                        ("angle_A_C_deg", "ang(A,C)", ".4f"), ("heldout_nllA_minus_nllC", "ho_nllA-C", "+.2e")]),
           "", "== alpha = 0 cells: summary ==",
           table([{"cell": k, **v} for k, v in zsum.items()],
                 [("cell", "cell", "s"), ("n", "n", "d"), ("n_alpha_hat_zero", "n_a_hat=0", "d"),
                  ("alpha_hat_max", "a_hat_max", ".3e"), ("objC_minus_objA_min", "dObj_min", "+.6f"),
                  ("objC_minus_objA_max", "dObj_max", "+.6f"), ("nllA_minus_nllC_min", "dNLL_min", "+.6f"),
                  ("nllA_minus_nllC_max", "dNLL_max", "+.6f"), ("angle_A_C_max", "ang_max", ".4f")])]
    return summ, "\n".join(txt)


def paired(rows: list[dict], base: str, other: str, keys=("alpha_true", "b0_true", "probes", "budget", "seed", "estimator")):
    """[(base_row, other_row)] matched on dataset and estimator."""
    by = {(tuple(r[k] for k in keys), r["variant"]): r for r in rows}
    return [(by[(k, base)], r) for (k, v), r in by.items() if v == other and (k, base) in by]


def theta_of_row(r: dict) -> np.ndarray:
    return np.array([r[f"theta_{i}"] for i in range(3)])


def compare(b: dict, o: dict) -> dict:
    """Variant o relative to base b on the same dataset and estimator."""
    out = {"cell": cell_label(b["alpha_true"], b["b0_true"]), "P": int(b["probes"]), "seed": b["seed"],
           "est": b["estimator"], "variant": o["variant"],
           "angle_change_deg": M.angle_deg(theta_of_row(b), theta_of_row(o)),
           "obj_change": o["train_objective_exact"] - b["train_objective_exact"],
           "cos_change": o["cosine"] - b["cosine"], "heldout_nll_change": o["nll"] - b["nll"],
           "conv_base": bool(b["fit_converged"]), "conv_variant": bool(o["fit_converged"]),
           "smooth_to_polish_deg": o.get("smooth_to_polish_deg")}
    for k in ("hat_b", "hat_b0", "hat_alpha"):
        out[f"d_{k}"] = (o[k] - b[k]) if (b.get(k) is not None and o.get(k) is not None) else None
    out["changed"] = bool(out["angle_change_deg"] > CHANGE_DEG or abs(out["obj_change"]) > CHANGE_OBJ)
    return out


def compare_stats(cs: Sequence[dict]) -> dict:
    oc = col(cs, "obj_change")
    st = {"n": len(cs), "angle_change_mean": nanstat(np.mean, col(cs, "angle_change_deg")),
          "angle_change_max": nanstat(np.max, col(cs, "angle_change_deg")),
          "obj_change_min": nanstat(np.min, oc), "obj_change_max": nanstat(np.max, oc),
          "obj_change_mean": nanstat(np.mean, oc), "n_variant_lower": int(np.sum(oc < -OBJ_EPS)),
          "n_variant_higher": int(np.sum(oc > OBJ_EPS)), "n_changed": int(sum(c["changed"] for c in cs)),
          "d_alpha_absmax": nanstat(lambda v: np.max(np.abs(v)), col(cs, "d_hat_alpha")),
          "d_b0_absmax": nanstat(lambda v: np.max(np.abs(v)), col(cs, "d_hat_b0")),
          "d_b_absmax": nanstat(lambda v: np.max(np.abs(v)), col(cs, "d_hat_b")),
          "cos_change_mean": nanstat(np.mean, col(cs, "cos_change")),
          "heldout_nll_change_absmax": nanstat(lambda v: np.max(np.abs(v)), col(cs, "heldout_nll_change")),
          "n_conv_variant": int(sum(c["conv_variant"] for c in cs)),
          "smooth_to_polish_mean": nanstat(np.mean, col(cs, "smooth_to_polish_deg")),
          "smooth_to_polish_max": nanstat(np.max, col(cs, "smooth_to_polish_deg"))}
    return st


COMPARE_COLS = [("cell", "cell", "s"), ("P", "P", "d"), ("est", "est", "s"), ("variant", "variant", "s"),
                ("n", "n", "d"), ("angle_change_mean", "dAng_mean", ".2e"), ("angle_change_max", "dAng_max", ".2e"),
                ("obj_change_min", "dObj_min", "+.2e"), ("obj_change_max", "dObj_max", "+.2e"),
                ("n_variant_lower", "n_lower", "d"), ("n_variant_higher", "n_higher", "d"),
                ("n_changed", "n_changed", "d"), ("d_alpha_absmax", "|da|max", ".1e"),
                ("d_b0_absmax", "|db0|max", ".1e"), ("d_b_absmax", "|db|max", ".1e"),
                ("heldout_nll_change_absmax", "|dNLLho|max", ".1e"), ("n_conv_variant", "conv", "d")]


def summarise_compare(rows: list[dict], base: str, others: Sequence[str], title: str) -> tuple[dict, str]:
    comps = [compare(b, o) for v in others for b, o in paired(rows, base, v)]
    summ = {"per_unit": comps, "cells": {}, "overall": {}}
    flat = []
    for (cell, p, est, v), cs in sorted(group(comps, ("cell", "P", "est", "variant")).items()):
        st = compare_stats(cs)
        summ["cells"][f"{cell},probes={p},{est},{v}"] = st
        flat.append({"cell": cell, "P": p, "est": est, "variant": v, **st})
    ov = []
    for (est, v), cs in sorted(group(comps, ("est", "variant")).items()):
        st = compare_stats(cs)
        summ["overall"][f"{est},{v}"] = st
        ov.append({"cell": "ALL", "P": -1, "est": est, "variant": v, **st})
    cols = COMPARE_COLS + ([("smooth_to_polish_mean", "sm->pol_mean", ".3f"), ("smooth_to_polish_max", "sm->pol_max", ".3f")]
                           if any(o.startswith("tau") for o in others) else [])
    changed = [c for c in comps if c["changed"]]
    txt = [f"== {title}: per cell (variant minus {base}; angle in deg; objective = penalised hard-max training sum) ==",
           table(flat, cols), "", f"== {title}: overall ==", table(ov, cols), "",
           f"== {title}: units whose selected optimum changed (angle > {CHANGE_DEG} deg or |dObj| > {CHANGE_OBJ}) ==",
           table(changed, [("cell", "cell", "s"), ("P", "P", "d"), ("seed", "seed", "d"), ("est", "est", "s"),
                           ("variant", "variant", "s"), ("angle_change_deg", "dAng", ".4f"),
                           ("obj_change", "dObj", "+.6f"), ("cos_change", "dCos", "+.2e"),
                           ("d_hat_alpha", "d_alpha", "+.4f"), ("d_hat_b0", "d_b0", "+.4f")]) if changed else "(none)"]
    return summ, "\n".join(txt)


def summarise_modes(rows: list[dict]) -> tuple[dict, str]:
    rows = [r for r in rows if r["variant"] in ("hard16", "hard64") and r["budget"] == -1]
    summ = {"cells": {}, "overall": {}}
    flat, ov = [], []

    def stats(rs):
        return {"n_fits": len(rs), "n_fits_with_anti_mode": int(sum(r["n_anti_modes"] > 0 for r in rs)),
                "anti_gap_min": nanstat(np.min, col(rs, "anti_min_gap")),
                "anti_gap_median": nanstat(np.median, col(rs, "anti_min_gap")),
                "n_fits_with_neg_truth_mode": int(sum(r["n_modes_neg_truth"] > 0 for r in rs)),
                "neg_truth_gap_min": nanstat(np.min, col(rs, "neg_truth_min_gap")),
                "n_best_neg_truth": int(sum(bool(r["best_neg_truth"]) for r in rs)),
                "second_mode_gap_min": nanstat(np.min, col(rs, "second_mode_gap")),
                "n_modes_mean": nanstat(np.mean, col(rs, "n_modes"))}
    for (a, b0, p, est, v), rs in sorted(group(rows, ("alpha_true", "b0_true", "probes", "estimator", "variant")).items()):
        st = stats(rs)
        summ["cells"][f"{cell_label(a, b0)},probes={int(p)},{est},{v}"] = st
        flat.append({"cell": cell_label(a, b0), "P": int(p), "est": est, "variant": v, **st})
    for (est, v), rs in sorted(group(rows, ("estimator", "variant")).items()):
        st = stats(rs)
        summ["overall"][f"{est},{v}"] = st
        ov.append({"cell": "ALL", "P": -1, "est": est, "variant": v, **st})
    cols = [("cell", "cell", "s"), ("P", "P", "d"), ("est", "est", "s"), ("variant", "variant", "s"),
            ("n_fits", "fits", "d"), ("n_modes_mean", "modes", ".1f"), ("second_mode_gap_min", "gap2_min", ".2f"),
            ("n_fits_with_anti_mode", "n_anti", "d"), ("anti_gap_min", "anti_gap_min", ".2f"),
            ("anti_gap_median", "anti_gap_med", ".2f"), ("n_fits_with_neg_truth_mode", "n_neg*", "d"),
            ("neg_truth_gap_min", "neg*_gap_min", ".2f"), ("n_best_neg_truth", "best_neg*", "d")]
    summ["note"] = ("anti = mode > 90 deg from the selected optimum (truth-free); neg* = mode with cos(theta, theta*) < 0 "
                    "(evaluation only). Gaps are penalised training-objective differences (nats, sums).")
    return summ, "\n".join(["== Anti-aligned local modes ==", table(flat, cols), "", "== overall ==", table(ov, cols)])


def summarise_budget(rows: list[dict]) -> tuple[dict, str]:
    a, b0 = BUDGET_CELL
    rows = [r for r in rows if r["variant"] == "hard16" and r["alpha_true"] == a and r["b0_true"] == b0]
    summ = {"cells": {}}
    flat = []
    for (bud, p, est), rs in sorted(group(rows, ("budget", "probes", "estimator")).items()):
        st = recovery_stats(rs)
        st.update({"n_train_mean": nanstat(np.mean, col(rs, "data_n_train")),
                   "n_train_eligible_mean": nanstat(np.mean, col(rs, "data_n_train_eligible")),
                   "n_ineligible_mean": nanstat(np.mean, col(rs, "data_n_train") - col(rs, "data_n_train_eligible")),
                   "n_ineligible_min": nanstat(np.min, col(rs, "data_n_train") - col(rs, "data_n_train_eligible")),
                   "n_ineligible_max": nanstat(np.max, col(rs, "data_n_train") - col(rs, "data_n_train_eligible")),
                   "frac_budget_hit_mean": nanstat(np.mean, col(rs, "data_frac_budget_hit")),
                   "train_intervention_rate_mean": nanstat(np.mean, col(rs, "data_train_intervention_rate")),
                   "success_rate_mean": nanstat(np.mean, col(rs, "data_success_rate")),
                   "n_eval_eligible_mean": nanstat(np.mean, col(rs, "n_eval_eligible"))})
        label = "inf" if bud == -1 else str(bud)
        summ["cells"][f"budget={label},probes={int(p)},{est}"] = st
        f = {"budget": label, "P": int(p), "est": est, **{k: v for k, v in st.items() if not isinstance(v, dict)}}
        if "alpha" in st:
            f.update({f"{k}_{s}": st[k][s] for k in ("b0", "alpha") for s in ("bias", "rmse")})
        flat.append(f)
    txt = ["== Budget: data ==",
           table([f for f in flat if f["est"] == "A"],
                 [("budget", "budget", "s"), ("P", "P", "d"), ("n", "n", "d"), ("n_train_mean", "n_train", ".1f"),
                  ("n_train_eligible_mean", "n_elig", ".1f"), ("n_ineligible_mean", "n_inelig", ".1f"),
                  ("n_ineligible_min", "inelig_min", ".0f"), ("n_ineligible_max", "inelig_max", ".0f"),
                  ("frac_budget_hit_mean", "frac_ep_hit", ".3f"), ("train_intervention_rate_mean", "I_rate", ".4f"),
                  ("success_rate_mean", "success", ".3f"), ("n_eval_eligible_mean", "n_eval", ".0f")]),
           "", "== Budget: recovery ==",
           table(flat, [("budget", "budget", "s"), ("P", "P", "d"), ("est", "est", "s"),
                        ("cos_mean", "cos_mean", ".6f"), ("angle_mean", "ang_mean", ".3f"), ("angle_max", "ang_max", ".3f"),
                        ("theta_se_deg_mean", "se_ang", ".3f"), ("b0_bias", "b0_bias", "+.4f"), ("b0_rmse", "b0_rmse", ".4f"),
                        ("alpha_bias", "a_bias", "+.4f"), ("alpha_rmse", "a_rmse", ".4f"), ("se_alpha_mean", "se_a", ".4f"),
                        ("at_bound_alpha", "bnd_a", "d"), ("n_converged", "conv", "d"),
                        ("starts_within_tol_min", "agree_min", ".0f"), ("clarke_inf_max", "clarke_max", ".1e"),
                        ("nll_mean", "nll_ho", ".5f"), ("excess_nll_mean", "excess", ".5f")])]
    return summ, "\n".join(txt)


# ----------------------------------------------------------------------------- driver
PARTS: dict[str, Callable[[Sequence[int]], list[Task]]] = {
    "recovery": recovery_tasks, "smoothing": smoothing_tasks, "init": init_tasks,
    "modes": lambda s: recovery_tasks(s) + init_tasks(s), "budget": budget_tasks}


def write_part(part: str, rows: list[dict], summ: dict, txt: str, config_hashes: list[str], wall: float,
               command: str) -> Path:
    d = X.sweep_dir(f"{OUT}/{part}")
    X.write_rows_csv(rows, d / "rows.csv")
    X.write_json(summ, d / "summary.json")
    (d / "tables.txt").write_text(txt + "\n")
    X.write_json(X.manifest(command, config_hashes,
                            {"part": part, "n_rows": len(rows), "wall_seconds_all_parts": wall,
                             "variants": {k: C.to_dict(v) for k, v in VARIANTS.items()},
                             "note": "pilot-seed inference validation; not H1/H2/H3 evidence"}), d / "manifest.json")
    return d


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("part", choices=[*PARTS, "all"])
    ap.add_argument("--workers", type=int, default=10)
    ap.add_argument("--seeds", type=int, nargs="*", default=list(C.PILOT_SEEDS))
    a = ap.parse_args(argv)
    if not set(a.seeds) <= set(C.PILOT_SEEDS):
        ap.error("only pilot seeds 1000-1009 are allowed")
    if a.workers > 10:
        ap.error("at most 10 workers")
    parts = list(PARTS) if a.part == "all" else [a.part]
    command = " ".join([sys.executable, *sys.argv])
    t0 = time.perf_counter()
    tasks = {p: PARTS[p](a.seeds) for p in parts}
    results = run_all_tasks([t for ts in tasks.values() for t in ts], a.workers)
    wall = time.perf_counter() - t0
    print(f"ran {len(results)} unique (unit, variant) tasks in {wall:.1f} s with {a.workers} workers")
    summarisers = {"recovery": summarise_recovery,
                   "smoothing": lambda rs: summarise_compare(rs, "hard16", ("tau0.01", "tau0.05"), "Smoothing"),
                   "init": lambda rs: summarise_compare(rs, "hard16", ("hard64",), "Initialisation (64 vs 16 starts)"),
                   "modes": summarise_modes, "budget": summarise_budget}
    for p in parts:
        res = [results[t] for t in dict.fromkeys(tasks[p])]
        rows = [r for x in res for r in x["rows"]]
        summ, txt = summarisers[p](rows)
        summ.update({"seeds": list(a.seeds), "wall_seconds_all_parts": wall})
        d = write_part(p, rows, summ, txt, [x["config_hash"] for x in res], wall, command)
        print(f"\n######## {p}  ({len(rows)} rows -> {d})\n{txt}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
