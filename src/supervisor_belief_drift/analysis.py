"""Phase 3 analysis from saved sweep results (docs/DESIGN.md §6; SPEC "Endpoints and decision rules").

Inputs are the collected seed-level ``rows`` (results/<out>/rows.json) and dataset records
(results/<out>/datasets.json) written by experiments/run_sweep.py. Nothing here simulates or fits.

Inputs must come from ``sweeps.load_verified`` (experiments/analyze.py does this): the analysis
trusts that the rows and records are exactly the planned, provenance-checked set.

Seeds. ``analyze`` takes the PLANNED seed list (the sweep's ``seeds``) and refuses to run unless every
(cell, fit group, estimator) series, every cell's dataset records and every profile cell hold
exactly those seeds (``check_seed_coverage``); every per-seed series and dataset map built inside
also asserts it (``seed_series(..., expect=)``, ``_dataset_map(..., expect=)``). Every paired
difference goes through ``paired_diff``, which calls ``stats.assert_seed_alignment`` on the two seed
lists first; the decision functions additionally receive the seed lists (``seeds=``) and re-check
them. Seeds are never dropped: a non-finite value is reported, not silently removed (bootstrap
refuses it).

Reporting categories (every section and table carries one; DESIGN §1 item 2):
  confirmatory             H1 decision (primary cell only), H3 decision (IUT over both b0 cells)
  prespecified-estimation  H1 secondary (probe) arm, H2 (C probe vs no-probe, no threshold)
  core-post-plan           beta/c mismatch grid (TA addition, descriptive)
  exploratory              everything else (secondary metrics, B/D, budget, b0 overlap, belief
                           manipulation check, directional bias, sensitivity, H3 margin calibration)

Sign conventions: positive = "C (or the probe arm) better". H1/H3: d_nll = NLL_A - NLL_C,
d_cos = cos_C - cos_A. H2: d_nll = NLL_noprobe - NLL_probe, d_cos = cos_probe - cos_noprobe.

Bootstrap comparison ids are stable hashes of the analysis family name (``comparison_id``), so one
family (e.g. all H2 cells) shares one resample-index matrix, as stats.py specifies.
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import math
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Sequence

import numpy as np

from . import config as C
from . import model
from . import stats

CATEGORIES = ("confirmatory", "prespecified-estimation", "core-post-plan", "exploratory")
ESTS = ("A", "B", "C", "D")
BOUND_TOL = 1e-8
COLLAPSE_DEG = 0.1          # C "collapsed to A": alpha_hat == 0 (and the A/C angle is reported)
# metric -> sign so that (sign * (other - C)) > 0 means C is better
BETTER_LOW = {"nll": True, "excess_nll": True, "brier": True, "regret": True, "regret_recovery": True,
              "cosine": False, "ranking_accuracy": False, "angle_deg": True}
SECONDARY = ("nll", "cosine", "angle_deg", "excess_nll", "brier", "ranking_accuracy", "regret", "regret_recovery")


# ----------------------------------------------------------------------------- per-seed series
@dataclass(frozen=True)
class SeedSeries:
    """One value per seed, seeds ascending and unique."""

    seeds: np.ndarray
    values: np.ndarray
    label: str = ""

    def as_map(self) -> dict[int, float]:
        return {int(s): float(v) for s, v in zip(self.seeds, self.values)}


def _f(v: Any) -> float:
    return float("nan") if v is None else float(v)


def select(rows: Iterable[dict], **eq: Any) -> list[dict]:
    return [r for r in rows if all(r.get(k) == v for k, v in eq.items())]


def _expect_seeds(got: Iterable[int], expect: Sequence[int] | None, what: Any) -> None:
    """Raise ValueError unless ``got`` is exactly the planned seed set ``expect`` (if given)."""
    if expect is None:
        return
    g, e = sorted(int(x) for x in got), sorted(int(x) for x in expect)
    if g != e:
        raise ValueError(f"seed coverage: {what} has seeds {g}, planned {e} (missing {sorted(set(e) - set(g))}, "
                         f"unplanned {sorted(set(g) - set(e))}); seeds are never dropped")


def seed_series(rows: Iterable[dict], metric: str | Callable[[dict], float], *, label: str = "",
                expect: Sequence[int] | None = None, **eq: Any) -> SeedSeries:
    """Per-seed values of ``metric`` over rows matching ``eq`` (e.g. cell=, estimator=, fit_group=).
    Raises if no row matches, a seed occurs twice, or (with ``expect``) the seeds are not exactly the
    planned ones."""
    rs = select(rows, **eq)
    if not rs:
        raise KeyError(f"no rows for {eq}")
    seeds = np.array([int(r["seed"]) for r in rs], dtype=np.int64)
    if np.unique(seeds).size != seeds.size:
        raise ValueError(f"duplicate seeds for {eq}: {sorted(seeds.tolist())}")
    _expect_seeds(seeds.tolist(), expect, eq)
    get = metric if callable(metric) else (lambda r: _f(r.get(metric)))
    vals = np.array([get(r) for r in rs], dtype=np.float64)
    o = np.argsort(seeds, kind="stable")
    return SeedSeries(seeds[o], vals[o], label or str(eq))


def paired_diff(x: SeedSeries, y: SeedSeries, label: str = "") -> SeedSeries:
    """x - y per seed, after asserting the two seed lists are identical in content and order."""
    seeds = stats.assert_seed_alignment(x.seeds, y.seeds)
    return SeedSeries(seeds, x.values - y.values, label or f"{x.label} - {y.label}")


def series_from_map(m: Mapping[int, float], label: str = "") -> SeedSeries:
    seeds = np.array(sorted(int(k) for k in m), dtype=np.int64)
    return SeedSeries(seeds, np.array([float(m[int(s)]) for s in seeds]), label)


def comparison_id(name: str) -> int:
    """Stable bootstrap comparison id of an analysis family (first 4 bytes of sha256)."""
    return int.from_bytes(hashlib.sha256(name.encode()).digest()[:4], "big")


def master_entropy(rows: Iterable[dict]) -> int:
    vals = {int(r["master_entropy"]) for r in rows if r.get("master_entropy") is not None}
    if len(vals) > 1:
        raise ValueError(f"rows mix master entropies {vals}")
    return vals.pop() if vals else C.UnitConfig().master_entropy


def ci_flat(ci: Mapping) -> dict:
    """Flatten a BootstrapCI dict."""
    return {"mean": ci["mean"], "se_boot": ci["se_boot"], "level": ci["level"], "n": ci["n"],
            "pct_lo": ci["percentile"][0], "pct_hi": ci["percentile"][1], "bca_lo": ci["bca"][0],
            "bca_hi": ci["bca"][1], "t_lo": ci["t"][0], "t_hi": ci["t"][1]}


def bootstrap_one(d: SeedSeries, *, master: int, family: str, level: float = 0.95, n_boot: int = stats.N_BOOT) -> dict:
    """Bootstrap the mean of per-seed values ``d`` (any seed-level quantity, usually a paired
    difference). Non-finite values are NOT dropped: the result is then descriptive only."""
    fin = np.isfinite(d.values)
    if not fin.all() or d.values.size < 2:
        return {"mean": float(np.nanmean(d.values)) if fin.any() else float("nan"), "n": int(d.values.size),
                "n_nonfinite": int((~fin).sum()), "bootstrapped": False}
    idx = stats.bootstrap_indices(master, d.values.size, comparison_id(family), n_boot)
    ci = stats.paired_bootstrap(d.values, idx, level).to_dict()
    return {**ci_flat(ci), "n_nonfinite": 0, "bootstrapped": True}


def per_seed_table(seeds: np.ndarray, cols: Mapping[str, SeedSeries]) -> list[dict]:
    for k, s in cols.items():
        stats.assert_seed_alignment(seeds, s.seeds)
    return [{"seed": int(sd), **{k: float(s.values[i]) for k, s in cols.items()}} for i, sd in enumerate(seeds)]


# ----------------------------------------------------------------------------- confirmatory / prespecified
def _ac(rows: Sequence[dict], cell: str, fit_group: str = "matched", seeds: Sequence[int] | None = None
        ) -> dict[str, SeedSeries]:
    g = dict(cell=cell, fit_group=fit_group, expect=seeds)
    return {"nll_a": seed_series(rows, "nll", estimator="A", **g), "nll_c": seed_series(rows, "nll", estimator="C", **g),
            "cos_a": seed_series(rows, "cosine", estimator="A", **g), "cos_c": seed_series(rows, "cosine", estimator="C", **g),
            "ang_a": seed_series(rows, "angle_deg", estimator="A", **g),
            "ang_c": seed_series(rows, "angle_deg", estimator="C", **g),
            "conv_a": seed_series(rows, lambda r: float(bool(r.get("fit_converged"))), estimator="A", **g),
            "conv_c": seed_series(rows, lambda r: float(bool(r.get("fit_converged"))), estimator="C", **g)}


def h1_analysis(rows: Sequence[dict], cell: str, *, family: str, category: str, n_boot: int = stats.N_BOOT,
                seeds: Sequence[int] | None = None) -> dict:
    """H1 rule on one cell: both 95% percentile lower bounds of NLL_A - NLL_C and cos_C - cos_A > 0.
    Applied as THE decision only to the primary cell; for the probe arm it is reported as estimation."""
    s = _ac(rows, cell, seeds=seeds)
    d_nll = paired_diff(s["nll_a"], s["nll_c"], "NLL_A - NLL_C")
    d_cos = paired_diff(s["cos_c"], s["cos_a"], "cos_C - cos_A")
    seeds = {k: s[k].seeds for k in ("nll_a", "nll_c", "cos_a", "cos_c")}
    res = stats.h1_decision(s["nll_a"].values, s["nll_c"].values, s["cos_a"].values, s["cos_c"].values,
                            master_entropy=master_entropy(rows), comparison_id=comparison_id(family), n_boot=n_boot,
                            seeds=seeds)
    ends = {}
    for k, ci in res["intervals"].items():
        pos = {m: bool(ci[m][0] > 0) for m in ("percentile", "bca", "t")}
        ends[k] = {**ci_flat(ci), "positive_percentile": pos["percentile"], "positive_bca": pos["bca"],
                   "positive_t": pos["t"], "fragile": len(set(pos.values())) > 1,
                   "n_seeds_positive": int(np.sum((d_nll if k == "nll" else d_cos).values > 0))}
    return {"cell": cell, "category": category, "family": family, "rule": "both 95% percentile lower bounds > 0",
            "pass": res["pass"], "pass_bca": res["pass_bca"], "pass_t": res["pass_t"], "fragile": res["fragile"],
            "endpoints": ends, "seeds": res["seeds"], "n_not_converged": {
                "A": int(np.sum(s["conv_a"].values == 0)), "C": int(np.sum(s["conv_c"].values == 0))},
            "per_seed": per_seed_table(d_nll.seeds, {"nll_A": s["nll_a"], "nll_C": s["nll_c"], "d_nll": d_nll,
                                                       "cos_A": s["cos_a"], "cos_C": s["cos_c"], "d_cos": d_cos,
                                                       "angle_A": s["ang_a"], "angle_C": s["ang_c"]})}


def _dataset_map(datasets: Sequence[dict], cell: str, fn: Callable[[dict], Any],
                 expect: Sequence[int] | None = None) -> dict[int, Any]:
    out: dict[int, Any] = {}
    for d in datasets:
        if d["cell"] == cell:
            if int(d["seed"]) in out:
                raise ValueError(f"duplicate dataset for {cell} seed {d['seed']}")
            out[int(d["seed"])] = fn(d)
    _expect_seeds(out, expect, f"datasets of {cell}")
    return out


def h2_analysis(rows: Sequence[dict], datasets: Sequence[dict], cell_p0: str, cell_p1: str, *, family: str,
                category: str, n_boot: int = stats.N_BOOT, seeds: Sequence[int] | None = None) -> dict:
    """H2 estimation (no threshold) for estimator C: no-probe vs probe arm at equal episode budgets."""
    g = dict(estimator="C", fit_group="matched", expect=seeds)
    nll0, nll1 = seed_series(rows, "nll", cell=cell_p0, **g), seed_series(rows, "nll", cell=cell_p1, **g)
    cos0, cos1 = seed_series(rows, "cosine", cell=cell_p0, **g), seed_series(rows, "cosine", cell=cell_p1, **g)
    ex0, ex1 = seed_series(rows, "excess_nll", cell=cell_p0, **g), seed_series(rows, "excess_nll", cell=cell_p1, **g)
    el0 = seed_series(rows, "data_n_train_eligible", cell=cell_p0, **g)
    el1 = seed_series(rows, "data_n_train_eligible", cell=cell_p1, **g)
    b0 = _dataset_map(datasets, cell_p0, lambda d: np.asarray(d["belief_true"], dtype=np.float64), seeds)
    b1 = _dataset_map(datasets, cell_p1, lambda d: np.asarray(d["belief_true"], dtype=np.float64), seeds)
    stats.assert_seed_alignment(sorted(b0), sorted(b1))
    bdiff = series_from_map({s: float(np.mean(b1[s] - b0[s])) for s in b0}, "mean(b_probe - b_noprobe)")
    babs = series_from_map({s: float(np.mean(np.abs(b1[s] - b0[s]))) for s in b0}, "mean|b_probe - b_noprobe|")
    extra = {"excess_nll": paired_diff(ex0, ex1), "eligible_probe_minus_noprobe": paired_diff(el1, el0),
             "belief_path_mean_diff": bdiff, "belief_path_mean_absdiff": babs}
    for k in ("se_alpha", "se_b0", "theta_se_deg"):
        s0, s1 = seed_series(rows, k, cell=cell_p0, **g), seed_series(rows, k, cell=cell_p1, **g)
        extra[f"{k}_noprobe_minus_probe"] = paired_diff(s0, s1)
    finite = {k: v for k, v in extra.items() if np.all(np.isfinite(v.values))}
    seeds = {"nll_noprobe": nll0.seeds, "nll_probe": nll1.seeds, "cos_noprobe": cos0.seeds, "cos_probe": cos1.seeds,
             **{k: v.seeds for k, v in finite.items()}}
    res = stats.h2_report(nll0.values, nll1.values, cos0.values, cos1.values, master_entropy=master_entropy(rows),
                          comparison_id=comparison_id(family), extra={k: v.values for k, v in finite.items()},
                          n_boot=n_boot, seeds=seeds)
    d_nll, d_cos = paired_diff(nll0, nll1), paired_diff(cos1, cos0)
    return {"cells": [cell_p0, cell_p1], "category": category, "family": family, "threshold": None,
            "intervals": {k: ci_flat(v) for k, v in res["intervals"].items()},
            "not_bootstrapped_nonfinite": sorted(set(extra) - set(finite)),
            "eligible_mean": {"noprobe": float(el0.values.mean()), "probe": float(el1.values.mean())},
            "seeds": res["seeds"],
            "per_seed": per_seed_table(d_nll.seeds, {"d_nll": d_nll, "d_cos": d_cos, **extra})}


def h3_analysis(rows: Sequence[dict], cells: Sequence[str], *, family: str, category: str,
                n_boot: int = stats.N_BOOT, seeds: Sequence[int] | None = None) -> dict:
    """H3 equivalence (IUT over ``cells``): every 90% interval inside (-0.02, 0.02) NLL and (-0.05, 0.05) cos."""
    ins, per = {}, {}
    for c in cells:
        s = _ac(rows, c, seeds=seeds)
        ins[c] = {k: s[k].values for k in ("nll_a", "nll_c", "cos_a", "cos_c")}
        ins[c]["seeds"] = {k: s[k].seeds for k in ("nll_a", "nll_c", "cos_a", "cos_c")}
        dn, dc = paired_diff(s["nll_a"], s["nll_c"]), paired_diff(s["cos_c"], s["cos_a"])
        per[c] = per_seed_table(dn.seeds, {"d_nll": dn, "d_cos": dc, "angle_A": s["ang_a"], "angle_C": s["ang_c"]})
    res = stats.h3_decision(ins, master_entropy=master_entropy(rows), comparison_id=comparison_id(family), n_boot=n_boot)
    return {"cells": list(cells), "category": category, "family": family, "margins": res["margins"],
            "rule": "every 90% percentile interval strictly inside the margins, in every cell (IUT)",
            "pass": res["pass"], "pass_bca": res["pass_bca"], "pass_t": res["pass_t"], "fragile": res["fragile"],
            "within": res["within"], "intervals": {k: ci_flat(v) for k, v in res["intervals"].items()},
            "seeds": res["seeds"], "per_seed": per}


# ----------------------------------------------------------------------------- mismatch (core post-plan)
def _theta(r: dict) -> np.ndarray:
    return np.array([_f(r[f"theta_{i}"]) for i in range(3)])


def _angle(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.degrees(np.arctan2(np.linalg.norm(np.cross(a, b)), a @ b)))


def _bounds(r: dict) -> set[str]:
    return set(x for x in str(r.get("at_bound") or "").split(";") if x)


def mismatch_tables(rows: Sequence[dict], *, n_boot: int = stats.N_BOOT, main_rows: Sequence[dict] | None = None,
                    seeds: Sequence[int] | None = None) -> dict:
    """Descriptive beta/c grid tables per (cell, ratio, estimator) with flags, paired C - A
    differences per (cell, ratio), and a determinism check of the matched (1,1) fit against main.

    Bound flags: ``n_belief_at_bound`` counts fits with ANY belief parameter (b, b0 or alpha) on the
    [0, 1] box (diagnostics.at_bound_flags); the b/b0 and alpha parts are also given separately,
    with alpha split into its lower bound (alpha_hat = 0, 'C collapsed to A') and upper bound 1."""
    groups: dict[tuple, list[dict]] = defaultdict(list)
    for r in rows:
        if str(r["fit_group"]).startswith("mismatch_"):
            groups[(r["cell"], r["fit_group"], r["estimator"])].append(r)
    table = []
    for (cell, fg, est), rs in sorted(groups.items()):
        _expect_seeds([int(r["seed"]) for r in rs], seeds, (cell, fg, est))
        r0 = rs[0]
        cos = np.array([_f(r["cosine"]) for r in rs])
        ang = np.array([_f(r["angle_deg"]) for r in rs])
        bnd = [_bounds(r) for r in rs]
        rowA = {int(r["seed"]): r for r in groups.get((cell, fg, "A"), [])}
        ac_ang = [(_angle(_theta(r), _theta(rowA[int(r["seed"])])) if int(r["seed"]) in rowA else float("nan"))
                  for r in rs] if est == "C" else []
        table.append({
            "cell": cell, "fit_group": fg, "estimator": est, "beta_ratio": _f(r0["beta_ratio"]),
            "c_ratio": _f(r0["c_ratio"]), "beta_assumed": _f(r0["beta_assumed"]), "c_assumed": _f(r0["c_assumed"]),
            "logit_offset_beta_true_x_dc": _f(r0["beta_true"]) * (_f(r0["c_assumed"]) - _f(r0["c_true"])),
            "n": len(rs), "cos_mean": float(cos.mean()), "cos_min": float(cos.min()),
            "angle_mean": float(ang.mean()), "angle_max": float(ang.max()),
            "nll_mean": float(np.mean([_f(r["nll"]) for r in rs])),
            "excess_nll_mean": float(np.mean([_f(r["excess_nll"]) for r in rs])),
            "n_converged": int(sum(bool(r["fit_converged"]) for r in rs)),
            "n_cos_negative": int(np.sum(cos < 0)),
            "n_belief_at_bound": int(sum(bool(b & {"b", "b0", "alpha"}) for b in bnd)),
            "n_belief_at_bound_b_or_b0": int(sum(bool(b & {"b", "b0"}) for b in bnd)),
            "n_alpha_at_bound": int(sum("alpha" in b for b in bnd)) if est == "C" else None,
            "n_alpha_at_zero": int(sum(_f(r.get("hat_alpha")) <= BOUND_TOL for r in rs)) if est == "C" else None,
            "n_alpha_at_one": int(sum(_f(r.get("hat_alpha")) >= 1.0 - BOUND_TOL for r in rs)) if est == "C" else None,
            "n_C_collapsed_to_A": (int(sum(_f(r.get("hat_alpha")) <= BOUND_TOL for r in rs)) if est == "C" else None),
            "C_A_angle_max_deg": (float(np.nanmax(ac_ang)) if ac_ang and np.isfinite(ac_ang).any() else None),
            "n_C_A_within_0.1deg": (int(np.sum(np.asarray(ac_ang) < COLLAPSE_DEG)) if ac_ang else None),
            "b_hat_mean": float(np.nanmean([_f(r.get("hat_b")) for r in rs])) if est in ("A", "B") else None,
            "b0_hat_mean": float(np.nanmean([_f(r.get("hat_b0")) for r in rs])) if est == "C" else None,
            "alpha_hat_mean": float(np.nanmean([_f(r.get("hat_alpha")) for r in rs])) if est == "C" else None,
        })
    paired = []
    for cell, fg in sorted({(k[0], k[1]) for k in groups}):
        if (cell, fg, "A") not in groups or (cell, fg, "C") not in groups:
            continue
        sub = [r for r in rows if r["cell"] == cell and r["fit_group"] == fg]
        g = dict(cell=cell, fit_group=fg, expect=seeds)
        d_nll = paired_diff(seed_series(sub, "nll", estimator="A", **g), seed_series(sub, "nll", estimator="C", **g))
        d_cos = paired_diff(seed_series(sub, "cosine", estimator="C", **g), seed_series(sub, "cosine", estimator="A", **g))
        m = master_entropy(sub)
        paired.append({"cell": cell, "fit_group": fg, "beta_ratio": _f(sub[0]["beta_ratio"]),
                       "c_ratio": _f(sub[0]["c_ratio"]),
                       "nll_A_minus_C": bootstrap_one(d_nll, master=m, family="mismatch", n_boot=n_boot),
                       "cos_C_minus_A": bootstrap_one(d_cos, master=m, family="mismatch", n_boot=n_boot),
                       "per_seed": per_seed_table(d_nll.seeds, {"d_nll": d_nll, "d_cos": d_cos})})
    det = None
    if main_rows is not None:
        skip = {"sweep", "label", "fit_group", "fit_category", "roles"}
        mm = {(r["data_id"], r["estimator"]): r for r in main_rows if r["fit_group"] == "matched"}
        n_cmp, n_diff, n_missing = 0, 0, 0
        for r in rows:
            if r["fit_group"] != "mismatch_b1_c1":
                continue
            m_ = mm.get((r["data_id"], r["estimator"]))
            if m_ is None:
                n_missing += 1
                continue
            n_cmp += 1
            if any(r[k] != m_.get(k) for k in r if k not in skip):
                n_diff += 1
        det = {"n_compared": n_cmp, "n_differing": n_diff, "n_without_main_row": n_missing,
               "note": "mismatch ratio (1,1) refits vs main matched fits on the same data_id; 0 differing = bit-identical"}
    return {"category": "core-post-plan", "grid": table, "paired_C_vs_A": paired, "matched_determinism": det,
            "note": ("Descriptive (TA addition). Data generated at beta*=10, c*=0.5; only the ASSUMED values vary. "
                     "logit offset = beta* x (c_assumed - c*). 'C collapsed to A' = alpha_hat <= 1e-8. "
                     "n_belief_at_bound counts b, b0 or alpha on the [0, 1] box.")}


# ----------------------------------------------------------------------------- exploratory
def _cells(rows: Sequence[dict], fit_group: str = "matched") -> list[str]:
    return sorted({r["cell"] for r in rows if r["fit_group"] == fit_group})


def secondary_metrics(rows: Sequence[dict]) -> list[dict]:
    """Per cell x estimator means (and seed SD) of every metric, matched fits."""
    out = []
    for cell in _cells(rows):
        for est in ESTS:
            rs = select(rows, cell=cell, estimator=est, fit_group="matched")
            if not rs:
                continue
            rec = {"cell": cell, "estimator": est, "n": len(rs),
                   "n_converged": int(sum(bool(r["fit_converged"]) for r in rs))}
            for k in SECONDARY:
                v = np.array([_f(r.get(k)) for r in rs])
                rec[f"{k}_mean"] = float(np.nanmean(v)) if np.isfinite(v).any() else float("nan")
                rec[f"{k}_sd"] = float(np.nanstd(v, ddof=1)) if np.isfinite(v).sum() > 1 else float("nan")
                rec[f"{k}_n_nonfinite"] = int((~np.isfinite(v)).sum())
            out.append(rec)
    return out


def paired_vs_c(rows: Sequence[dict], other: str, *, metrics: Sequence[str] = SECONDARY,
                n_boot: int = stats.N_BOOT, family: str = "exploratory", seeds: Sequence[int] | None = None) -> list[dict]:
    """Per cell: paired difference oriented so that positive = C better than ``other``."""
    out = []
    m = master_entropy(rows)
    for cell in _cells(rows):
        g = dict(cell=cell, fit_group="matched", expect=seeds)
        if not select(rows, estimator=other, cell=cell, fit_group="matched") or \
                not select(rows, estimator="C", cell=cell, fit_group="matched"):
            continue
        rec = {"cell": cell, "other": other}
        for k in metrics:
            so, sc = seed_series(rows, k, estimator=other, **g), seed_series(rows, k, estimator="C", **g)
            d = paired_diff(so, sc) if BETTER_LOW[k] else paired_diff(sc, so)
            b = bootstrap_one(d, master=m, family=family, n_boot=n_boot)
            rec.update({f"{k}_mean": b["mean"], f"{k}_lo": b.get("pct_lo"), f"{k}_hi": b.get("pct_hi"),
                        f"{k}_n_pos": int(np.sum(d.values > 0)), f"{k}_bootstrapped": b["bootstrapped"]})
        out.append(rec)
    return out


def _cell_cfg(datasets: Sequence[dict]) -> dict[str, dict]:
    out = {}
    for d in datasets:
        u = d.get("unit_config")
        sup = (u or {}).get("supervisor")
        if sup is None:
            continue
        out[d["cell"]] = {**sup, "probes": u["protocol"]["probes"]}
    return out


def budget_table(rows: Sequence[dict]) -> list[dict]:
    """Recency cells by budget: eligibility, budget hits, A/C angle and NLL (matched)."""
    out = []
    for cell in _cells(rows):
        rs = select(rows, cell=cell, fit_group="matched")
        if not rs or rs[0]["supervisor_kind"] != "recency":
            continue
        rec = {"cell": cell, "alpha": rs[0]["alpha"], "b0": rs[0]["b0"], "probes": rs[0]["probes"],
               "budget": rs[0]["budget"]}
        r_c = select(rs, estimator="C")
        rec["eligible_frac_mean"] = float(np.mean([_f(r["data_n_train_eligible"]) / _f(r["data_n_train"]) for r in r_c]))
        rec["frac_episodes_budget_hit_mean"] = float(np.mean([_f(r["data_frac_budget_hit"]) for r in r_c]))
        for est in ESTS:
            re_ = select(rs, estimator=est)
            rec[f"angle_{est}_mean"] = float(np.mean([_f(r["angle_deg"]) for r in re_])) if re_ else float("nan")
            rec[f"nll_{est}_mean"] = float(np.mean([_f(r["nll"]) for r in re_])) if re_ else float("nan")
        out.append(rec)
    return sorted(out, key=lambda r: (r["alpha"], r["b0"], r["probes"], -1 if r["budget"] == -1 else -r["budget"]))


def b0_identical_fraction(datasets: Sequence[dict], seeds: Sequence[int] | None = None) -> list[dict]:
    """Recency pairs differing only in b0 (0.2 vs 0.8): per-seed fraction of identical training
    episodes (equal episode digests) under common random numbers."""
    cfg = _cell_cfg(datasets)
    key = defaultdict(dict)
    for cell, c in cfg.items():
        if c["kind"] == "recency":
            key[(c["alpha"], c["budget"], c["probes"])][c["b0"]] = cell
    out = []
    for (a, bud, p), byb in sorted(key.items(), key=lambda kv: (kv[0][0], -1 if kv[0][1] is None else kv[0][1], kv[0][2])):
        if 0.2 not in byb or 0.8 not in byb:
            continue
        lo = _dataset_map(datasets, byb[0.2], lambda d: d["episode_digest"], seeds)
        hi = _dataset_map(datasets, byb[0.8], lambda d: d["episode_digest"], seeds)
        seeds = stats.assert_seed_alignment(sorted(lo), sorted(hi))
        fr = np.array([np.mean(np.asarray(lo[s]) == np.asarray(hi[s])) for s in seeds.tolist()])
        first_div = []
        for s in seeds.tolist():
            neq = np.flatnonzero(np.asarray(lo[s]) != np.asarray(hi[s]))
            first_div.append(int(neq[0]) if neq.size else len(lo[s]))
        out.append({"alpha": a, "budget": -1 if bud is None else bud, "probes": p, "cells": [byb[0.2], byb[0.8]],
                    "n": int(seeds.size), "identical_frac_mean": float(fr.mean()), "identical_frac_min": float(fr.min()),
                    "identical_frac_max": float(fr.max()), "first_differing_episode_mean": float(np.mean(first_div))})
    return out


def belief_manipulation(datasets: Sequence[dict]) -> list[dict]:
    """True-belief range per cell (manipulation check: is there drift at all?)."""
    by: dict[str, list[dict]] = defaultdict(list)
    for d in datasets:
        by[d["cell"]].append(d)
    out = []
    for cell, ds in sorted(by.items()):
        b = [np.asarray(d["belief_true"], dtype=np.float64) for d in ds]
        rng = np.array([x.max() - x.min() for x in b])
        out.append({"cell": cell, "n": len(ds), "belief_first_mean": float(np.mean([x[0] for x in b])),
                    "belief_last_mean": float(np.mean([x[-1] for x in b])),
                    "belief_min_mean": float(np.mean([x.min() for x in b])),
                    "belief_max_mean": float(np.mean([x.max() for x in b])),
                    "range_mean": float(rng.mean()), "range_min": float(rng.min()),
                    "success_rate_mean": float(np.mean([np.mean(d["outcome"]) for d in ds]))})
    return out


def directional_bias(rows: Sequence[dict], datasets: Sequence[dict], *, n_boot: int = stats.N_BOOT,
                     seeds: Sequence[int] | None = None) -> list[dict]:
    """DESIGN §6.5: (theta_hat - theta*) projected on the late-minus-early shift in the mean feature
    gap g = psi[a*] - mu_b (dataset record ``feature_gap``). ``proj_tangent`` uses the shift with
    its theta* component removed (theta is unit-norm, so only tangent errors are free). Positive =
    theta_hat leans toward the features whose gap grew late in the session."""
    gap = {(d["cell"], int(d["seed"])): d for d in datasets}
    m = master_entropy(rows)
    out = []
    for cell in _cells(rows):
        per_est: dict[str, SeedSeries] = {}
        rec: dict[str, Any] = {"cell": cell}
        for est in ESTS:
            rs = select(rows, cell=cell, estimator=est, fit_group="matched")
            if not rs:
                continue
            vals, vals_raw = {}, {}
            for r in rs:
                d = gap[(cell, int(r["seed"]))]
                ts = np.asarray(d["unit_config"]["env"]["theta_star"], dtype=np.float64)
                ts = ts / np.linalg.norm(ts)
                sh = np.asarray(d["feature_gap"]["shift"], dtype=np.float64)
                err = _theta(r) - ts
                tan = sh - (sh @ ts) * ts
                vals[int(r["seed"])] = float(err @ tan / np.linalg.norm(tan)) if np.linalg.norm(tan) > 0 else float("nan")
                vals_raw[int(r["seed"])] = float(err @ sh / np.linalg.norm(sh)) if np.linalg.norm(sh) > 0 else float("nan")
            s = series_from_map(vals, f"proj_{est}")
            _expect_seeds(vals, seeds, (cell, est, "directional_bias"))
            per_est[est] = s
            b = bootstrap_one(s, master=m, family="exploratory_dirbias", n_boot=n_boot)
            rec.update({f"proj_tangent_{est}_mean": b["mean"], f"proj_tangent_{est}_lo": b.get("pct_lo"),
                        f"proj_tangent_{est}_hi": b.get("pct_hi"), f"proj_tangent_{est}_n_pos": int(np.sum(s.values > 0)),
                        f"proj_raw_{est}_mean": float(np.mean(list(vals_raw.values())))})
        if "A" in per_est and "C" in per_est:
            d = paired_diff(per_est["A"], per_est["C"])
            b = bootstrap_one(d, master=m, family="exploratory_dirbias", n_boot=n_boot)
            rec.update({"proj_tangent_A_minus_C_mean": b["mean"], "proj_tangent_A_minus_C_lo": b.get("pct_lo"),
                        "proj_tangent_A_minus_C_hi": b.get("pct_hi")})
        shifts = [np.asarray(gap[(cell, int(s_))]["feature_gap"]["shift"]) for s_ in per_est.get("A", per_est.get("C")).seeds]
        rec["gap_shift_mean"] = np.mean(shifts, axis=0).tolist()
        out.append(rec)
    return out


def sensitivity(rows: Sequence[dict]) -> list[dict]:
    """Optional fit groups (sigma_gamma, tau) vs the matched fit on the same dataset and estimator."""
    base = {(r["data_id"], r["estimator"]): r for r in rows if r["fit_group"] == "matched"}
    groups: dict[tuple, list[tuple[dict, dict]]] = defaultdict(list)
    for r in rows:
        if str(r["fit_group"]).startswith("sens_"):
            b = base.get((r["data_id"], r["estimator"]))
            if b is not None:
                groups[(r["fit_group"], r["cell"], r["estimator"])].append((b, r))
    out = []
    for (fg, cell, est), prs in sorted(groups.items()):
        ang = np.array([_angle(_theta(b), _theta(r)) for b, r in prs])
        dn = np.array([_f(r["nll"]) - _f(b["nll"]) for b, r in prs])
        dc = np.array([_f(r["cosine"]) - _f(b["cosine"]) for b, r in prs])
        do = np.array([_f(r["train_objective"]) - _f(b["train_objective"]) for b, r in prs])
        out.append({"fit_group": fg, "cell": cell, "estimator": est, "n": len(prs),
                    "angle_change_mean": float(ang.mean()), "angle_change_max": float(ang.max()),
                    "nll_change_mean": float(dn.mean()), "cos_change_mean": float(dc.mean()),
                    "objective_change_min": float(do.min()), "objective_change_max": float(do.max()),
                    "n_converged": int(sum(bool(r["fit_converged"]) for _, r in prs)),
                    "note": ("objective comparable" if fg.startswith("sens_tau") else
                             "objective NOT comparable (different ridge prior)")})
    return out


def convergence_summary(rows: Sequence[dict]) -> list[dict]:
    g: dict[tuple, list[dict]] = defaultdict(list)
    for r in rows:
        g[(r["fit_group"], r["estimator"])].append(r)
    return [{"fit_group": fg, "estimator": est, "n_fits": len(rs),
             "n_not_converged": int(sum(not bool(r["fit_converged"]) for r in rs)),
             "cells_not_converged": sorted({r["cell"] for r in rs if not bool(r["fit_converged"])}),
             "clarke_inf_max": float(np.nanmax([_f(r.get("clarke_inf")) for r in rs])),
             "starts_within_tol_min": int(np.nanmin([_f(r.get("starts_within_tol")) for r in rs]))}
            for (fg, est), rs in sorted(g.items())]


def intervention_by_round(datasets: Sequence[dict]) -> list[dict]:
    """Per cell and round: mean (over seeds) eligible intervention rate, success rate and true belief."""
    by: dict[str, list[dict]] = defaultdict(list)
    for d in datasets:
        by[d["cell"]].append(d)
    out = []
    for cell, ds in sorted(by.items()):
        R = len(ds[0]["round_stats"])
        for r in range(R):
            vals = [d["round_stats"][r] for d in ds]
            out.append({"cell": cell, "round": r, "n": len(ds),
                        **{k: float(np.nanmean([_f(v[k]) for v in vals])) if any(v[k] is not None for v in vals)
                           else float("nan")
                           for k in ("intervention_rate", "intervention_rate_ordinary", "intervention_rate_probe",
                                     "success_rate", "mean_true_belief")}})
    return out


def data_hash_check(*dataset_lists: Sequence[dict]) -> dict:
    """Same data_id in several sweeps must carry the same data_hash (shared data, no re-simulation drift)."""
    seen: dict[str, set] = defaultdict(set)
    for ds in dataset_lists:
        for d in ds:
            seen[d["data_id"]].add(d["data_hash"])
    shared = {k: v for k, v in seen.items() if sum(k in {d["data_id"] for d in ds} for ds in dataset_lists) > 1}
    bad = sorted(k for k, v in shared.items() if len(v) > 1)
    return {"n_shared_datasets": len(shared), "n_hash_mismatch": len(bad), "mismatched": bad[:20]}


# ----------------------------------------------------------------------------- H2 companions (DESIGN §6.2)
CHI2_1 = 3.841458820694124          # 95% chi-square quantile, 1 dof (same as sweeps.CHI2_1)
PROFILE_KEYS = ("width95_alpha", "width95_b0", "region95_area", "se_alpha", "se_b0", "theta_se_deg")


def profile_interval(grid: Sequence[float], prof: Sequence[float], crit: float = CHI2_1) -> dict:
    """Approximate 95% profile-likelihood interval on a grid: the grid points with 2*dNLL <= crit
    (deviance relative to the grid minimum; the 1-D profile is the minimum over the other axis)."""
    g, v = np.asarray(grid, dtype=np.float64), np.asarray(prof, dtype=np.float64)
    ok = g[v <= crit]
    lo, hi = float(ok.min()), float(ok.max())
    return {"lo": lo, "hi": hi, "width": hi - lo, "touches_edge": bool(v[0] <= crit or v[-1] <= crit)}


def _profile_values(rec: dict) -> dict:
    ia = profile_interval(rec["alpha_grid"], rec["profile_alpha_dev"])
    ib = profile_interval(rec["b0_grid"], rec["profile_b0_dev"])
    fi = rec["fisher"]
    return {"width95_alpha": ia["width"], "width95_b0": ib["width"], "ci95_alpha": ia, "ci95_b0": ib,
            "region95_area": _f(rec["region95_area"]), "se_alpha": _f(fi.get("se_alpha")),
            "se_b0": _f(fi.get("se_b0")), "theta_se_deg": _f(fi.get("theta_se_deg")),
            "belief_eff_det": _f(fi.get("belief_eff_det")),
            "edge": bool(ia["touches_edge"] or ib["touches_edge"]),
            "grid_min_minus_fit_nll": _f(rec["grid_min_minus_fit_nll"]), "frac_success": _f(rec["frac_success"]),
            "argmin_alpha": _f(rec["argmin_alpha"]), "argmin_b0": _f(rec["argmin_b0"]),
            "fit_alpha": _f(rec["fit"]["alpha"]), "fit_b0": _f(rec["fit"]["b0"])}


def h2_profiles(records: Sequence[dict], pairs: Sequence[tuple[str, str]], *, master: int,
                seeds: Sequence[int] | None = None, n_boot: int = stats.N_BOOT) -> list[dict]:
    """H2 likelihood-profile and observed-Fisher companion (prespecified estimation, DESIGN §6.2).

    Per (no-probe, probe) pair and seed: widths of the approximate 95% profile intervals of alpha
    and b0 (2*dNLL <= 3.84 on the 1-D grid profiles), area of the joint 95% region (2*dNLL <= 5.99),
    and the observed-Fisher SEs of the matched C fit (alpha, b0, theta in degrees). Paired
    differences are noprobe - probe, so positive = the probe arm is TIGHTER; 95% percentile
    intervals over seeds (one resample matrix for the family). Grid edge contacts and
    grid-minimum-below-fit gaps are counted (they bound how literally the widths can be read)."""
    by: dict[tuple[str, int], dict] = {}
    for r in records:
        k = (r["cell"], int(r["seed"]))
        if k in by:
            raise ValueError(f"duplicate profile record {k}")
        by[k] = r
    out = []
    for p0, p1 in pairs:
        vals = {}
        for c in (p0, p1):
            m = {s: _profile_values(r) for (cc, s), r in by.items() if cc == c}
            if not m:
                raise KeyError(f"no profile records for {c}")
            _expect_seeds(m, seeds, f"profiles of {c}")
            vals[c] = m
        stats.assert_seed_alignment(sorted(vals[p0]), sorted(vals[p1]))
        sd = sorted(vals[p0])
        rec: dict[str, Any] = {"cells": [p0, p1], "n": len(sd), "intervals": {}, "arm_means": {}}
        per = []
        for s_ in sd:
            row = {"seed": s_}
            for k in PROFILE_KEYS:
                row[f"{k}_noprobe"], row[f"{k}_probe"] = vals[p0][s_][k], vals[p1][s_][k]
                row[f"d_{k}"] = vals[p0][s_][k] - vals[p1][s_][k]
            per.append(row)
        for k in PROFILE_KEYS:
            d = series_from_map({r["seed"]: r[f"d_{k}"] for r in per}, f"{k} noprobe - probe")
            rec["intervals"][k] = bootstrap_one(d, master=master, family="H2_profiles", n_boot=n_boot)
            rec["arm_means"][k] = {"noprobe": float(np.mean([r[f"{k}_noprobe"] for r in per])),
                                   "probe": float(np.mean([r[f"{k}_probe"] for r in per]))}
        for arm, c in (("noprobe", p0), ("probe", p1)):
            v = list(vals[c].values())
            rec[f"n_edge_{arm}"] = int(sum(x["edge"] for x in v))
            rec[f"grid_min_minus_fit_nll_min_{arm}"] = float(min(x["grid_min_minus_fit_nll"] for x in v))
            rec[f"frac_success_min_{arm}"] = float(min(x["frac_success"] for x in v))
        rec["per_seed"] = per
        out.append(rec)
    return out


def matched_prefix_rates(datasets: Sequence[dict], *, master: int, seeds: Sequence[int] | None = None,
                         n_boot: int = stats.N_BOOT) -> dict:
    """Model-free exploratory H2 companion (DESIGN §6.2): intervention rates on the matched probe
    prefix by probe round (rank 0, 1, 2 in time order), from the dataset records' ``matched_prefix``
    (sweeps.matched_prefix_stats). ``common_rate`` uses only steps whose states are identical in all
    three probe rounds, so its change across rounds is a supervisor change with the robot's behaviour
    held fixed. Per cell also the paired per-seed difference early - late (rank 0 - rank 2) of
    common_rate (positive = fewer interventions in the last probe round) and of the true belief."""
    cells = sorted({d["cell"] for d in datasets if d.get("matched_prefix")})
    by_rank, diffs = [], []
    for cell in cells:
        mp = _dataset_map(datasets, cell, lambda d: d["matched_prefix"], seeds)
        ranks = sorted({x["probe_rank"] for v in mp.values() for x in v})
        for k in ranks:
            xs = [next(x for x in v if x["probe_rank"] == k) for v in mp.values()]
            rec = {"cell": cell, "probe_rank": k, "n": len(xs)}
            for key in ("prefix_rate", "common_rate", "mean_true_belief"):
                a = np.array([_f(x[key]) for x in xs])
                rec[f"{key}_mean"] = float(np.nanmean(a)) if np.isfinite(a).any() else float("nan")
                rec[f"{key}_n_nonfinite"] = int((~np.isfinite(a)).sum())
            for key in ("n_prefix_decisions", "n_common_decisions", "n_episodes_intervened"):
                rec[f"{key}_mean"] = float(np.mean([x[key] for x in xs]))
            by_rank.append(rec)
        if len(ranks) >= 2:
            lo, hi = ranks[0], ranks[-1]
            pick = lambda v, k, key: _f(next(x for x in v if x["probe_rank"] == k)[key])  # noqa: E731
            d_rate = series_from_map({s_: pick(v, lo, "common_rate") - pick(v, hi, "common_rate") for s_, v in mp.items()})
            d_bel = series_from_map({s_: pick(v, lo, "mean_true_belief") - pick(v, hi, "mean_true_belief")
                                     for s_, v in mp.items()})
            diffs.append({"cell": cell, "ranks": [lo, hi],
                          "common_rate_early_minus_late": bootstrap_one(d_rate, master=master,
                                                                        family="H2_matched_prefix", n_boot=n_boot),
                          "true_belief_early_minus_late": bootstrap_one(d_bel, master=master,
                                                                        family="H2_matched_prefix", n_boot=n_boot),
                          "per_seed": per_seed_table(d_rate.seeds, {"d_common_rate": d_rate, "d_true_belief": d_bel})})
    return {"by_round": by_rank, "early_minus_late": diffs,
            "note": ("Model-free, exploratory. Rates are interventions / eligible decisions on the matched probe "
                     "prefix (up to and including the first intervention). common_rate is restricted to steps "
                     "matched in all three probe rounds. Belief is the generator's true belief (context only).")}


def check_seed_coverage(rows: Sequence[dict], datasets: Sequence[dict], seeds: Sequence[int], what: str,
                        profiles: Sequence[dict] | None = None) -> None:
    """Refuse (ValueError) unless every (cell, fit group, estimator) row group, every cell's dataset
    records and every profile cell have exactly the planned ``seeds`` (no silent n = 2)."""
    want = sorted(int(s) for s in seeds)
    if len(set(want)) != len(want) or not want:
        raise ValueError(f"bad planned seed list {list(seeds)}")
    groups: dict[tuple, list[int]] = defaultdict(list)
    for r in rows:
        groups[(r["cell"], r["fit_group"], r["estimator"])].append(int(r["seed"]))
    dsets: dict[str, list[int]] = defaultdict(list)
    for d in datasets:
        dsets[d["cell"]].append(int(d["seed"]))
    pgroups: dict[str, list[int]] = defaultdict(list)
    for r in profiles or ():
        pgroups[r["cell"]].append(int(r["seed"]))
    bad = [(f"{what} rows", k, sorted(v)) for k, v in groups.items() if sorted(v) != want]
    bad += [(f"{what} datasets", k, sorted(v)) for k, v in dsets.items() if sorted(v) != want]
    bad += [(f"{what} profiles", k, sorted(v)) for k, v in pgroups.items() if sorted(v) != want]
    if bad:
        ex = "; ".join(f"{a} {k}: {v}" for a, k, v in bad[:5])
        raise ValueError(f"seed coverage: {len(bad)} groups do not have exactly the planned seeds {want} ({ex})")


# ----------------------------------------------------------------------------- orchestration
def _cells_with(datasets: Sequence[dict], role: str) -> list[str]:
    return sorted({d["cell"] for d in datasets if role in d.get("roles", [])})


def h2_pairs(datasets: Sequence[dict], role: str) -> list[tuple[str, str]]:
    """(no-probe cell, probe cell) pairs among cells with ``role`` (names differ only in -P0/-P1)."""
    cells = set(_cells_with(datasets, role))
    return [(c, c[:-1] + "1") for c in sorted(cells) if c.endswith("-P0") and (c[:-1] + "1") in cells]


def detect_label(rows: Sequence[dict]) -> str:
    labels = {r.get("label") or "" for r in rows}
    seeds = {int(r["seed"]) for r in rows}
    lab = "; ".join(sorted(x for x in labels if x))
    if seeds & set(C.PILOT_SEEDS) and "PILOT" not in lab.upper():
        lab = (lab + "; " if lab else "") + "PILOT SEEDS (not evidence)"
    return lab


def analyze(main_rows: Sequence[dict], main_datasets: Sequence[dict], mm_rows: Sequence[dict] | None = None,
            mm_datasets: Sequence[dict] | None = None, *, seeds: Sequence[int], n_boot: int = stats.N_BOOT,
            profiles: Sequence[dict] | None = None,
            profiles_status: str = "not provided (no profile records were passed)") -> dict:
    """Full Phase 3 analysis of VERIFIED inputs (``sweeps.load_verified``). Returns a JSON-safe dict
    of labelled sections. ``seeds`` is the planned seed list: every series must hold exactly these.
    ``profiles`` are the profile-stage records (``sweeps.load_verified_profiles``) or None with a
    ``profiles_status`` explaining why (reported, never silently omitted)."""
    from . import sweeps as S   # role names / cell names; import here to keep analysis importable alone

    seeds = [int(s) for s in seeds]
    check_seed_coverage(main_rows, main_datasets, seeds, "main", profiles)
    if mm_rows:
        check_seed_coverage(mm_rows, mm_datasets or [], seeds, "mismatch")
    label = detect_label(list(main_rows) + list(mm_rows or []))
    if n_boot != stats.N_BOOT:
        label = (label + "; " if label else "") + (f"EXPLORATORY n_boot={n_boot} (prespecified {stats.N_BOOT}); "
                                                   "intervals are not the confirmatory ones")
    sec: dict[str, dict] = {}
    roles = {r: _cells_with(main_datasets, r) for r in S.ROLES}
    if roles["H1_primary"] != [S.H1_PRIMARY]:
        raise ValueError(f"H1_primary cells {roles['H1_primary']} != prespecified [{S.H1_PRIMARY}]")
    if roles["H1_secondary_arm"] != [S.H1_SECONDARY]:
        raise ValueError(f"H1_secondary_arm cells {roles['H1_secondary_arm']} != [{S.H1_SECONDARY}]")
    if roles["H3"] != sorted(S.H3_CELLS):
        raise ValueError(f"H3 cells {roles['H3']} != prespecified {sorted(S.H3_CELLS)}")
    m = master_entropy(main_rows)
    kw = dict(n_boot=n_boot, seeds=seeds)

    sec["H1_primary"] = {"category": "confirmatory", "title": "H1 decision (primary cell only)",
                         "result": h1_analysis(main_rows, S.H1_PRIMARY, family="H1_primary",
                                               category="confirmatory", **kw)}
    sec["H1_secondary_arm"] = {"category": "prespecified-estimation",
                               "title": "H1 rule on the probe arm (secondary; NOT the H1 decision)",
                               "result": h1_analysis(main_rows, S.H1_SECONDARY, family="H1_secondary_arm",
                                                     category="prespecified-estimation", **kw)}
    h2p = h2_pairs(main_datasets, "H2")
    sec["H2"] = {"category": "prespecified-estimation", "title": "H2: C probe vs no-probe (estimation, no threshold)",
                 "result": [h2_analysis(main_rows, main_datasets, p0, p1, family="H2",
                                        category="prespecified-estimation", **kw) for p0, p1 in h2p]}
    if profiles is not None:
        pcells = {r["cell"] for r in profiles}
        pp = [(p0, p1) for p0, p1 in h2p if p0 in pcells and p1 in pcells]
        if {c for pr in pp for c in pr} != pcells:
            raise ValueError(f"profile cells {sorted(pcells)} are not exactly H2 pairs")
        sec["H2_profiles"] = {"category": "prespecified-estimation",
                              "title": "H2 companion: likelihood profiles over (b0, alpha) and observed-Fisher SEs "
                                       "(C; noprobe - probe, positive = probes tighter)",
                              "result": h2_profiles(profiles, pp, master=m, **kw)}
    else:
        sec["H2_profiles"] = {"category": "prespecified-estimation",
                              "title": "H2 companion: likelihood profiles over (b0, alpha) and observed-Fisher SEs",
                              "result": {"status": profiles_status}}
    sec["H2_matched_prefix"] = {"category": "exploratory",
                                "title": "H2 companion: model-free matched-prefix intervention rates by probe round",
                                "result": matched_prefix_rates(main_datasets, master=m, **kw)}
    sec["H2_budget"] = {"category": "exploratory", "title": "H2 companion under budgets 6/3 (exploratory)",
                        "result": [h2_analysis(main_rows, main_datasets, p0, p1, family="H2_budget",
                                               category="exploratory", **kw)
                                   for p0, p1 in h2_pairs(main_datasets, "H2_budget")]}
    sec["H3"] = {"category": "confirmatory", "title": "H3 equivalence (IUT over both b0 cells)",
                 "result": h3_analysis(main_rows, roles["H3"], family="H3", category="confirmatory", **kw)}
    sec["H3_margin_calibration"] = {
        "category": "exploratory", "title": "H3 margin calibration: same TOST on drifting cells (labelled, exploratory)",
        "result": [h3_analysis(main_rows, [c], family="H3_margin_calibration", category="exploratory", **kw)
                   for c in roles["H3_margin_calibration"]]}
    if mm_rows:
        sec["mismatch"] = {"category": "core-post-plan", "title": "beta/c mismatch grid (descriptive)",
                           "result": mismatch_tables(mm_rows, main_rows=main_rows, **kw)}
    sec["secondary_metrics"] = {"category": "exploratory", "title": "Secondary metrics per cell and estimator",
                                "result": secondary_metrics(main_rows)}
    sec["C_vs_A_all_cells"] = {"category": "exploratory", "title": "C vs A, all cells and metrics (positive = C better)",
                               "result": paired_vs_c(main_rows, "A", **kw)}
    sec["C_vs_B"] = {"category": "exploratory", "title": "C vs B (positive = C better)",
                     "result": paired_vs_c(main_rows, "B", **kw)}
    sec["C_vs_D"] = {"category": "exploratory", "title": "C vs D belief oracle (positive = C better)",
                     "result": paired_vs_c(main_rows, "D", **kw)}
    sec["budget"] = {"category": "exploratory", "title": "Budget: eligibility and recovery (recency cells)",
                     "result": budget_table(main_rows)}
    sec["b0_identical_episodes"] = {"category": "exploratory",
                                    "title": "b0 = 0.2 vs 0.8: fraction of identical episodes (CRN + feedback)",
                                    "result": b0_identical_fraction(main_datasets, seeds)}
    sec["belief_manipulation"] = {"category": "exploratory", "title": "Belief manipulation check (true belief range)",
                                  "result": belief_manipulation(main_datasets)}
    sec["directional_bias"] = {"category": "exploratory", "title": "Directional-bias projection (DESIGN §6.5)",
                               "result": directional_bias(main_rows, main_datasets, **kw)}
    sec["sensitivity"] = {"category": "exploratory", "title": "Sensitivity: B sigma_gamma and tau smoothing vs matched",
                          "result": sensitivity(main_rows)}
    sec["convergence"] = {"category": "exploratory", "title": "Convergence flags (fits kept, never dropped)",
                          "result": convergence_summary(list(main_rows) + list(mm_rows or []))}
    sec["intervention_by_round"] = {"category": "exploratory", "title": "Intervention rate by round",
                                    "result": intervention_by_round(main_datasets)}
    sec["data_integrity"] = {"category": "exploratory", "title": "Shared-data hash check (main vs mismatch)",
                             "result": data_hash_check(main_datasets, mm_datasets or [])}
    return {"label": label, "seeds": seeds, "n_seeds": len(seeds), "n_boot": n_boot,
            "n_boot_prespecified": n_boot == stats.N_BOOT,
            "n_rows": {"main": len(main_rows), "mismatch": len(mm_rows or [])},
            "categories": {k: v["category"] for k, v in sec.items()}, "sections": sec}


# ----------------------------------------------------------------------------- rendering
def _fmt(v: Any) -> str:
    if v is None:
        return ""
    if isinstance(v, bool):
        return "yes" if v else "no"
    if isinstance(v, (int, np.integer)):
        return str(int(v))
    if isinstance(v, (float, np.floating)):
        f = float(v)
        if not math.isfinite(f):
            return "nan"
        return f"{f:.3g}" if (abs(f) >= 1e4 or (0 < abs(f) < 1e-3)) else f"{f:.4f}".rstrip("0").rstrip(".") if f != 0 else "0"
    if isinstance(v, (list, tuple)):
        return ", ".join(_fmt(x) for x in v)
    return str(v)


def md_table(recs: Sequence[dict], cols: Sequence[str] | None = None) -> str:
    if not recs:
        return "_(no rows)_\n"
    cols = list(cols or [k for k in recs[0] if not isinstance(recs[0][k], (dict, list)) or k == "cells"])
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for r in recs:
        lines.append("| " + " | ".join(_fmt(r.get(c)) for c in cols) + " |")
    return "\n".join(lines) + "\n"


def _ci_row(name: str, ci: Mapping, extra: Mapping | None = None) -> dict:
    return {"endpoint": name, "mean": ci.get("mean"), "pct_lo": ci.get("pct_lo"), "pct_hi": ci.get("pct_hi"),
            "bca_lo": ci.get("bca_lo"), "bca_hi": ci.get("bca_hi"), "t_lo": ci.get("t_lo"), "t_hi": ci.get("t_hi"),
            **(extra or {})}


def section_tables(name: str, sec: dict) -> dict[str, list[dict]]:
    """Flat tables of one section (also written as CSV)."""
    r = sec["result"]
    if name in ("H1_primary", "H1_secondary_arm"):
        ends = [_ci_row(k, v, {"positive_pct": v["positive_percentile"], "positive_bca": v["positive_bca"],
                               "positive_t": v["positive_t"], "fragile": v["fragile"],
                               "n_seeds_positive": v["n_seeds_positive"]}) for k, v in r["endpoints"].items()]
        return {"endpoints": ends, "per_seed": r["per_seed"]}
    if name in ("H2", "H2_budget"):
        out = []
        for x in r:
            for k, v in x["intervals"].items():
                out.append({"cell_noprobe": x["cells"][0], **_ci_row(k, v)})
        return {"intervals": out}
    if name == "H3":
        return {"intervals": [_ci_row(k, v, {"within_margin": r["within"][k]}) for k, v in r["intervals"].items()]}
    if name == "H3_margin_calibration":
        return {"intervals": [_ci_row(k, v, {"within_margin": x["within"][k], "cell_pass": x["pass"]})
                              for x in r for k, v in x["intervals"].items()]}
    if name == "mismatch":
        pc = [{"cell": x["cell"], "fit_group": x["fit_group"], "beta_ratio": x["beta_ratio"], "c_ratio": x["c_ratio"],
               "nll_A_minus_C_mean": x["nll_A_minus_C"]["mean"], "nll_lo": x["nll_A_minus_C"].get("pct_lo"),
               "nll_hi": x["nll_A_minus_C"].get("pct_hi"), "cos_C_minus_A_mean": x["cos_C_minus_A"]["mean"],
               "cos_lo": x["cos_C_minus_A"].get("pct_lo"), "cos_hi": x["cos_C_minus_A"].get("pct_hi")}
              for x in r["paired_C_vs_A"]]
        return {"grid": r["grid"], "paired_C_vs_A": pc}
    if name == "data_integrity":
        return {"summary": [{k: v for k, v in r.items() if k != "mismatched"}]}
    if name == "H2_profiles":
        if isinstance(r, dict):
            return {}
        out, per = [], []
        for x in r:
            for k, v in x["intervals"].items():
                out.append({"cell_noprobe": x["cells"][0], "quantity": k, "mean_noprobe": x["arm_means"][k]["noprobe"],
                            "mean_probe": x["arm_means"][k]["probe"], "d_mean": v.get("mean"), "pct_lo": v.get("pct_lo"),
                            "pct_hi": v.get("pct_hi"), "n": v.get("n"), "bootstrapped": v.get("bootstrapped"),
                            "n_edge_noprobe": x["n_edge_noprobe"], "n_edge_probe": x["n_edge_probe"]})
            per += [{"cell_noprobe": x["cells"][0], **row} for row in x["per_seed"]]
        return {"intervals": out, "per_seed": per}
    if name == "H2_matched_prefix":
        dif = [{"cell": x["cell"], "ranks": json.dumps(x["ranks"]),
                **{f"common_rate_d_{k}": x["common_rate_early_minus_late"].get(k) for k in ("mean", "pct_lo", "pct_hi")},
                **{f"belief_d_{k}": x["true_belief_early_minus_late"].get(k) for k in ("mean", "pct_lo", "pct_hi")}}
               for x in r["early_minus_late"]]
        return {"by_round": r["by_round"], "early_minus_late": dif}
    if isinstance(r, list):
        return {"table": [{k: (json.dumps(v) if isinstance(v, (list, dict)) else v) for k, v in x.items()} for x in r]}
    return {}


def to_markdown(res: dict) -> str:
    lab = res["label"]
    out = []
    if lab:
        why = ("These numbers are a pipeline smoke test, NOT evidence for H1-H3." if "PILOT" in lab.upper() else
               "Non-prespecified analysis settings: exploratory, NOT the confirmatory results.")
        out.append(f"# {lab}\n\n**{lab}. {why}**\n")
    out.append(f"# Phase 3 analysis report\n\nSeeds: {res['seeds']} (n = {res['n_seeds']}); bootstrap resamples: "
               f"{res['n_boot']}. Categories: confirmatory / prespecified-estimation / core-post-plan / exploratory "
               "(docs/DESIGN.md §1). Positive differences favour C (or the probe arm).\n")
    for name, sec in res["sections"].items():
        out.append(f"\n## [{sec['category']}] {sec['title']}\n")
        if lab:
            out.append(f"_{lab}_\n")
        r = sec["result"]
        if isinstance(r, dict) and "status" in r:
            out.append(f"**Not computed:** {r['status']}\n")
        if isinstance(r, dict) and r.get("note"):
            out.append(r["note"] + "\n")
        if name in ("H1_primary", "H1_secondary_arm"):
            verdict = "PASS" if r["pass"] else "FAIL"
            if name == "H1_secondary_arm":
                verdict = f"(rule would {'pass' if r['pass'] else 'fail'}; not a decision)"
            out.append(f"Cell `{r['cell']}`. Rule: {r['rule']}. Result: **{verdict}** (percentile); BCa "
                       f"{_fmt(r['pass_bca'])}, t {_fmt(r['pass_t'])}; fragile {_fmt(r['fragile'])}. "
                       f"Non-converged fits: A {r['n_not_converged']['A']}, C {r['n_not_converged']['C']}.\n")
        if name == "H3":
            out.append(f"Cells {r['cells']}. Rule: {r['rule']}. Result: **{'PASS' if r['pass'] else 'FAIL'}** "
                       f"(percentile); BCa {_fmt(r['pass_bca'])}, t {_fmt(r['pass_t'])}; fragile {_fmt(r['fragile'])}.\n")
        if name == "mismatch" and r.get("matched_determinism"):
            dm = r["matched_determinism"]
            out.append(f"Matched-cell determinism: {dm['n_compared']} (1,1) rows compared with main, "
                       f"{dm['n_differing']} differing, {dm['n_without_main_row']} without a main row.\n")
        for tname, t in section_tables(name, sec).items():
            if name == "intervention_by_round":
                break
            out.append(f"\n**{tname}**\n\n" + md_table(t))
    return "\n".join(out)


def write_outputs(res: dict, out_dir: str | Path) -> list[Path]:
    """analysis.json, report.md and tables/<section>__<table>.csv, each labelled. The whole directory
    is written into a temp sibling and swapped in (sweeps.staged_dir), so no file of an earlier run
    survives (e.g. mismatch tables when the mismatch sweep is no longer analysed)."""
    from .sweeps import staged_dir

    final = Path(out_dir)
    with staged_dir(final, "analysis.json") as d:
        rel = _write_outputs_into(res, d)
    return [final / q for q in rel]


def _write_outputs_into(res: dict, d: Path) -> list[Path]:
    from .sweeps import atomic_write_json, atomic_write_text

    paths = [d / "analysis.json", d / "report.md"]
    atomic_write_json(res, paths[0])
    atomic_write_text(paths[1], to_markdown(res))
    for name, sec in res["sections"].items():
        for tname, t in section_tables(name, sec).items():
            if not t:
                continue
            buf = io.StringIO()
            cols: list[str] = []
            for r in t:
                cols += [k for k in r if k not in cols]
            buf.write(f"# category: {sec['category']}; {res['label'] or 'final'}\n")
            w = csv.DictWriter(buf, fieldnames=cols)
            w.writeheader()
            for r in t:
                w.writerow({k: ("" if v is None else v) for k, v in r.items()})
            p = d / "tables" / f"{name}__{tname}.csv"
            atomic_write_text(p, buf.getvalue())
            paths.append(p)
    return [q.relative_to(d) for q in paths]


def fitted_belief_path(row: dict, outcome: Sequence[int], belief_true: Sequence[float] | None = None) -> np.ndarray:
    """Belief path an estimator implies on its training outcomes (from a saved row)."""
    o = np.asarray(outcome, dtype=np.float64)
    if row["estimator"] in ("A", "B"):
        return np.full(o.shape, _f(row["hat_b"]))
    if row["estimator"] == "C":
        return model.recency_path(_f(row["hat_b0"]), _f(row["hat_alpha"]), o)
    return np.asarray(belief_true, dtype=np.float64)


__all__ = ["SeedSeries", "seed_series", "paired_diff", "series_from_map", "comparison_id", "bootstrap_one",
           "h1_analysis", "h2_analysis", "h3_analysis", "mismatch_tables", "secondary_metrics", "paired_vs_c",
           "budget_table", "b0_identical_fraction", "belief_manipulation", "directional_bias", "sensitivity",
           "convergence_summary", "intervention_by_round", "data_hash_check", "analyze", "to_markdown",
           "write_outputs", "fitted_belief_path", "h2_pairs", "h2_profiles", "matched_prefix_rates",
           "profile_interval", "check_seed_coverage", "CATEGORIES"]
