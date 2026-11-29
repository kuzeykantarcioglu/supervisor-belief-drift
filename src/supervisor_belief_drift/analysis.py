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

Researcher conditions (DESIGN §0), reporting only; no decision rule, level or margin is touched:
  * effect sizes (condition 6): every H1/H2/H3/mismatch section carries ``effect_sizes``: the paired
    angle difference in degrees, Cohen's dz (mean / SD of the paired differences) for NLL, cosine
    and angle, the relative NLL improvement (%) and the excess-NLL difference, with percentile, BCa
    and t intervals on the SAME resample indices as the hypothesis (same family, level and seeds).
    They are "reported alongside; not part of the prespecified decision" (``EFFECT_NOTE``).
  * interval-method agreement (condition 9): ``interval_agreement`` lists, for every
    decision-relevant endpoint, whether the percentile (primary), BCa and t intervals agree (H1: lower
    bound > 0; H3: inside the margins; H2: excludes 0). The primary decision is never changed.
  * executed vs autonomous success (condition 3): ``assisted_vs_autonomous``, descriptive.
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


EFFECT_NOTE = "reported alongside; not part of the prespecified decision"


def cohen_dz(d: np.ndarray) -> float:
    """Cohen's dz of paired differences: mean / SD (ddof = 1); nan if undefined (SD 0, non-finite)."""
    d = np.asarray(d, dtype=np.float64)
    if d.size < 2 or not np.all(np.isfinite(d)):
        return float("nan")
    sd = float(d.std(ddof=1))
    return float(d.mean() / sd) if sd > 0 else float("nan")


def effect_sizes(diffs: Mapping[str, SeedSeries], *, master: int, family: str, level: float,
                 n_boot: int = stats.N_BOOT, dz_only: Sequence[str] = ()) -> dict:
    """Practical effect sizes of already-oriented per-seed paired differences ``diffs`` (positive =
    C / the probe arm better). Each gets its mean with percentile, BCa and t intervals from
    ``bootstrap_one`` with the hypothesis's own ``family`` and ``level`` -- i.e. the same
    (master, comparison_id(family), n_seeds, n_boot) resample-index matrix as the hypothesis -- and
    Cohen's dz. Keys in ``dz_only`` are the hypothesis endpoints themselves: only dz is added (their
    intervals are the hypothesis's). Reporting only (``EFFECT_NOTE``)."""
    out = {}
    for k, d in diffs.items():
        rec = {"cohen_dz": cohen_dz(d.values), "n_seeds_positive": int(np.sum(d.values > 0)), "n": int(d.values.size)}
        if k not in dz_only:
            rec.update(bootstrap_one(d, master=master, family=family, level=level, n_boot=n_boot))
        else:
            rec["mean"] = float(np.mean(d.values))
        out[k] = rec
    return {"note": EFFECT_NOTE, "family": family, "level": level, "endpoints": out}


def _rel(num: SeedSeries, den: SeedSeries, label: str) -> SeedSeries:
    """100 * num / den per seed (seed-aligned), e.g. relative NLL improvement in %."""
    seeds = stats.assert_seed_alignment(num.seeds, den.seeds)
    with np.errstate(divide="ignore", invalid="ignore"):
        return SeedSeries(seeds, 100.0 * num.values / den.values, label)


def _ac_effects(s: Mapping[str, SeedSeries], *, master: int, family: str, level: float, n_boot: int) -> dict:
    """A vs C effect sizes (H1, H3, mismatch); positive = C better."""
    d_nll = paired_diff(s["nll_a"], s["nll_c"], "NLL_A - NLL_C")
    diffs = {"nll": d_nll, "cos": paired_diff(s["cos_c"], s["cos_a"], "cos_C - cos_A"),
             "angle_A_minus_C_deg": paired_diff(s["ang_a"], s["ang_c"], "angle_A - angle_C"),
             "rel_nll_improvement_pct": _rel(d_nll, s["nll_a"], "100 (NLL_A - NLL_C) / NLL_A"),
             "excess_nll_A_minus_C": paired_diff(s["ex_a"], s["ex_c"], "excess_A - excess_C")}
    res = effect_sizes(diffs, master=master, family=family, level=level, n_boot=n_boot, dz_only=("nll", "cos"))
    res["arm_means"] = {k: float(np.mean(s[k].values)) for k in ("ang_a", "ang_c", "nll_a", "nll_c", "ex_a", "ex_c")}
    return res


# ----------------------------------------------------------------------------- confirmatory / prespecified
def _ac(rows: Sequence[dict], cell: str, fit_group: str = "matched", seeds: Sequence[int] | None = None
        ) -> dict[str, SeedSeries]:
    g = dict(cell=cell, fit_group=fit_group, expect=seeds)
    return {"nll_a": seed_series(rows, "nll", estimator="A", **g), "nll_c": seed_series(rows, "nll", estimator="C", **g),
            "cos_a": seed_series(rows, "cosine", estimator="A", **g), "cos_c": seed_series(rows, "cosine", estimator="C", **g),
            "ang_a": seed_series(rows, "angle_deg", estimator="A", **g),
            "ang_c": seed_series(rows, "angle_deg", estimator="C", **g),
            "ex_a": seed_series(rows, "excess_nll", estimator="A", **g),
            "ex_c": seed_series(rows, "excess_nll", estimator="C", **g),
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
    eff = _ac_effects(s, master=master_entropy(rows), family=family, level=0.95, n_boot=n_boot)
    return {"cell": cell, "category": category, "family": family, "rule": "both 95% percentile lower bounds > 0",
            "pass": res["pass"], "pass_bca": res["pass_bca"], "pass_t": res["pass_t"], "fragile": res["fragile"],
            "endpoints": ends, "effect_sizes": eff, "seeds": res["seeds"], "n_not_converged": {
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
    ang0, ang1 = seed_series(rows, "angle_deg", cell=cell_p0, **g), seed_series(rows, "angle_deg", cell=cell_p1, **g)
    eff = effect_sizes({"nll": d_nll, "cos": d_cos,
                        "angle_noprobe_minus_probe_deg": paired_diff(ang0, ang1, "angle_noprobe - angle_probe"),
                        "rel_nll_improvement_pct": _rel(d_nll, nll0, "100 (NLL_noprobe - NLL_probe) / NLL_noprobe"),
                        "excess_nll_noprobe_minus_probe": paired_diff(ex0, ex1)},
                       master=master_entropy(rows), family=family, level=0.95, n_boot=n_boot, dz_only=("nll", "cos"))
    eff["arm_means"] = {"angle_noprobe": float(ang0.values.mean()), "angle_probe": float(ang1.values.mean()),
                        "nll_noprobe": float(nll0.values.mean()), "nll_probe": float(nll1.values.mean())}
    return {"cells": [cell_p0, cell_p1], "category": category, "family": family, "threshold": None,
            "intervals": {k: ci_flat(v) for k, v in res["intervals"].items()}, "effect_sizes": eff,
            "not_bootstrapped_nonfinite": sorted(set(extra) - set(finite)),
            "eligible_mean": {"noprobe": float(el0.values.mean()), "probe": float(el1.values.mean())},
            "seeds": res["seeds"],
            "per_seed": per_seed_table(d_nll.seeds, {"d_nll": d_nll, "d_cos": d_cos, **extra})}


def h3_analysis(rows: Sequence[dict], cells: Sequence[str], *, family: str, category: str,
                n_boot: int = stats.N_BOOT, seeds: Sequence[int] | None = None) -> dict:
    """H3 equivalence (IUT over ``cells``): every 90% interval inside (-0.02, 0.02) NLL and (-0.05, 0.05) cos."""
    ins, per, eff = {}, {}, {}
    for c in cells:
        s = _ac(rows, c, seeds=seeds)
        eff[c] = _ac_effects(s, master=master_entropy(rows), family=family, level=0.90, n_boot=n_boot)
        ins[c] = {k: s[k].values for k in ("nll_a", "nll_c", "cos_a", "cos_c")}
        ins[c]["seeds"] = {k: s[k].seeds for k in ("nll_a", "nll_c", "cos_a", "cos_c")}
        dn, dc = paired_diff(s["nll_a"], s["nll_c"]), paired_diff(s["cos_c"], s["cos_a"])
        per[c] = per_seed_table(dn.seeds, {"d_nll": dn, "d_cos": dc, "angle_A": s["ang_a"], "angle_C": s["ang_c"]})
    res = stats.h3_decision(ins, master_entropy=master_entropy(rows), comparison_id=comparison_id(family), n_boot=n_boot)
    return {"cells": list(cells), "category": category, "family": family, "margins": res["margins"],
            "rule": "every 90% percentile interval strictly inside the margins, in every cell (IUT)",
            "pass": res["pass"], "pass_bca": res["pass_bca"], "pass_t": res["pass_t"], "fragile": res["fragile"],
            "within": res["within"], "intervals": {k: ci_flat(v) for k, v in res["intervals"].items()},
            "effect_sizes": eff, "seeds": res["seeds"], "per_seed": per}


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
        sac = _ac(sub, cell, fit_group=fg, seeds=seeds)
        d_nll, d_cos = paired_diff(sac["nll_a"], sac["nll_c"]), paired_diff(sac["cos_c"], sac["cos_a"])
        m = master_entropy(sub)
        paired.append({"cell": cell, "fit_group": fg, "beta_ratio": _f(sub[0]["beta_ratio"]),
                       "c_ratio": _f(sub[0]["c_ratio"]),
                       "nll_A_minus_C": bootstrap_one(d_nll, master=m, family="mismatch", n_boot=n_boot),
                       "cos_C_minus_A": bootstrap_one(d_cos, master=m, family="mismatch", n_boot=n_boot),
                       "effect_sizes": _ac_effects(sac, master=m, family="mismatch", level=0.95, n_boot=n_boot),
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


AVA_ROUND_KEYS = ("checkpoint_weight", "mean_true_belief", "success_rate", "autonomous_success_rate", "rescued_frac",
                  "harmed_frac", "success_rate_ordinary", "autonomous_success_rate_ordinary",
                  "rescued_frac_ordinary", "harmed_frac_ordinary")


def _pearson(x: np.ndarray, y: np.ndarray) -> float:
    """Pearson r; nan when either series is constant (e.g. alpha = 0: the belief never moves)."""
    x, y = np.asarray(x, dtype=np.float64), np.asarray(y, dtype=np.float64)
    sx, sy = x.std(), y.std()
    if x.size < 2 or sx == 0 or sy == 0:
        return float("nan")
    return float(np.mean((x - x.mean()) * (y - y.mean())) / (sx * sy))


def _nanstats(v: Sequence[float], prefix: str) -> dict:
    a = np.asarray(v, dtype=np.float64)
    fin = a[np.isfinite(a)]
    return {f"{prefix}_mean": float(fin.mean()) if fin.size else float("nan"),
            f"{prefix}_min": float(fin.min()) if fin.size else float("nan"),
            f"{prefix}_max": float(fin.max()) if fin.size else float("nan"),
            f"{prefix}_n_nonfinite": int(a.size - fin.size)}


def assisted_vs_autonomous(datasets: Sequence[dict], key_cells: Sequence[str] = ()) -> dict:
    """Executed (human-assisted) vs autonomous success (DESIGN §0 condition 3; exploratory, descriptive).

    Executed success o_e is what the supervisor observed (interventions included); autonomous success
    is the counterfactual robot-only rollout of the same episode (same initial state, robot
    uniforms and policy weight, no supervisor; dataset record ``ep_autonomous_success``). Neither
    the counterfactual nor these summaries feed any estimator or supervisor.

    ``by_round``: per cell and round, means over seeds of the dataset records' round statistics.
    ``by_cell``: per cell, session rates and the per-seed episode-level Pearson correlation of the
    TRUE belief b_e (before episode e) with executed vs autonomous success of episode e (mean / min /
    max over seeds; nan where the belief is constant) and their per-seed difference."""
    by: dict[str, list[dict]] = defaultdict(list)
    missing = sorted({d["cell"] for d in datasets if d.get("ep_autonomous_success") is None})
    for d in datasets:
        if d.get("ep_autonomous_success") is not None:
            by[d["cell"]].append(d)
    rounds, cells = [], []
    for cell, ds in sorted(by.items()):
        ds = sorted(ds, key=lambda d: int(d["seed"]))
        R = len(ds[0]["round_stats"])
        for r in range(R):
            vals = [d["round_stats"][r] for d in ds]
            rec = {"cell": cell, "round": r, "n": len(ds)}
            for k in AVA_ROUND_KEYS:
                a = np.array([_f(v.get(k)) for v in vals])
                rec[k] = float(np.nanmean(a)) if np.isfinite(a).any() else float("nan")
            rounds.append(rec)
        r_ex, r_au, r_d, ex, au, resc, harm = [], [], [], [], [], [], []
        for d in ds:
            b = np.asarray(d["belief_true"], dtype=np.float64)
            o = np.asarray(d["outcome"], dtype=np.float64)
            a = np.asarray(d["ep_autonomous_success"], dtype=np.float64)
            r_ex.append(_pearson(b, o))
            r_au.append(_pearson(b, a))
            r_d.append(r_ex[-1] - r_au[-1])
            ex.append(o.mean())
            au.append(a.mean())
            resc.append(np.mean((o == 1) & (a == 0)))
            harm.append(np.mean((o == 0) & (a == 1)))
        cells.append({"cell": cell, "n": len(ds), "executed_success_mean": float(np.mean(ex)),
                      "autonomous_success_mean": float(np.mean(au)), "rescued_frac_mean": float(np.mean(resc)),
                      "harmed_frac_mean": float(np.mean(harm)),
                      **_nanstats(r_ex, "r_belief_executed"), **_nanstats(r_au, "r_belief_autonomous"),
                      **_nanstats(r_d, "r_exec_minus_auto")})
    return {"by_cell": cells, "by_round": rounds, "key_cells": [c for c in key_cells if c in by],
            "cells_without_counterfactual": missing,
            "note": ("Exploratory, descriptive (DESIGN §0 condition 3). Executed success = the outcome the supervisor "
                     "observed, human interventions included; autonomous success = counterfactual robot-only rollout "
                     "of the same episode (same initial state, robot uniforms and policy weight; no supervisor). "
                     "rescued = executed 1 & autonomous 0; harmed = executed 0 & autonomous 1. The supervisor's belief "
                     "is updated from EXECUTED outcomes, so rescues by the supervisor raise its own belief in robot "
                     "competence (assisted-outcome confound); r = per-seed Pearson correlation over episodes of the "
                     "true belief before episode e with that episode's executed / autonomous success. Not an input to "
                     "any estimator or supervisor.")}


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


CHI2_2 = 5.991464547107979          # 95% chi-square quantile, 2 dof (same as sweeps.CHI2_2)
# Box of the recency belief parameters (likelihood.param_bounds: b0, alpha in [0, 1]). A grid edge at a
# box bound is a natural parameter-space boundary; any other grid edge (alpha = 0.6) truncates the grid.
PARAM_SPACE = {"alpha": (0.0, 1.0), "b0": (0.0, 1.0)}
EDGE_BOUNDARY, EDGE_TRUNCATED, EDGE_INTERIOR = "at parameter boundary", "TRUNCATED by grid", "interior"
NUISANCE_TOL = 1e-3                 # nats (same as diagnostics.NUISANCE_TOL)
PENALISED_GAP_TOL = -1e-6
PROFILE_LIMITATIONS = (
    "The chi-square thresholds (3.84 for the 1-D intervals, 5.99 for the joint (b0, alpha) region) are "
    "large-sample approximations, applied to a grid; they are not exact.",
    "They are invalid at boundary truths: at alpha* = 0 (the H3 cells) the limiting distribution of the "
    "likelihood-ratio statistic is a chi-square mixture (e.g. 0.5 chi2_0 + 0.5 chi2_1 for one boundary "
    "parameter), and b0* near 0 or 1 is likewise a boundary case; the nominal 95% does not apply there.",
    "They are invalid under misspecification: in the Beta-Bernoulli cells (the H1 cells) estimator C's "
    "recency model is misspecified, so the profile concerns the pseudo-true (b0, alpha) of the recency model, "
    "not a true parameter, and nominal coverage is not guaranteed. No sandwich (robust) correction is applied.",
    "Hence profile widths, the joint-region area and their noprobe - probe differences are reported "
    "descriptively, as relative comparisons between the two arms on identical grids, NOT as calibrated "
    "confidence sets.",
    "A profile whose interval or region reaches a grid edge is flagged: at alpha = 0, b0 = 0 or b0 = 1 the "
    "set ends at the parameter boundary (the width is then the width inside the parameter space); at the "
    "alpha = 0.6 upper grid edge it is TRUNCATED by the grid and its width is only a lower bound.",
    "Theta is re-optimised at each grid point from several starts (the fitted theta; 6 Fibonacci starts at "
    "the contour, interval-end, lattice and minimum points; then the theta of each grid neighbour until no "
    "untried start is left). An independent final check re-optimises theta from 11 other deterministic "
    "starts at a subset of points of the final surface and reports (does not replace) any remaining "
    "improvement. This is a multi-start local search: it cannot certify the global theta optimum.",
)


def profile_edge_flags(rec: Mapping) -> dict:
    """Does a profile's 95% set reach the edge of the GRID, and is that edge a natural parameter
    boundary or an artificial grid truncation?

    For each parameter (alpha, b0) and side (lower, upper), from the 1-D profile deviances
    ``profile_<p>_dev`` (min over the other parameter, relative to the grid minimum):
      * ``ci95_1d``: the 1-D 95% interval (2dNLL <= 3.84) includes the edge grid value;
      * ``joint95``: the joint 95% region (2dNLL <= 5.99) has a point on that edge (the 1-D profile at
        the edge is the minimum of the 2-D deviance along that edge);
      * ``argmin``: the profile minimum lies on the edge.
    ``kind`` is EDGE_BOUNDARY when the edge value equals the parameter-space bound (alpha = 0,
    b0 = 0, b0 = 1) and EDGE_TRUNCATED otherwise (alpha = 0.6, the upper grid edge). ``status`` is
    EDGE_TRUNCATED if any truncation edge is reached, else EDGE_BOUNDARY if a boundary is reached,
    else EDGE_INTERIOR."""
    edges = []
    for name in ("alpha", "b0"):
        g = np.asarray(rec[f"{name}_grid"], dtype=np.float64)
        v = np.asarray(rec[f"profile_{name}_dev"], dtype=np.float64)
        kmin = int(np.argmin(v))
        for side, idx, bound in (("lower", 0, PARAM_SPACE[name][0]), ("upper", g.size - 1, PARAM_SPACE[name][1])):
            hit = {"ci95_1d": bool(v[idx] <= CHI2_1), "joint95": bool(v[idx] <= CHI2_2), "argmin": kmin == idx}
            edges.append({"param": name, "side": side, "edge_value": float(g[idx]),
                          "kind": EDGE_BOUNDARY if abs(float(g[idx]) - bound) <= 1e-12 else EDGE_TRUNCATED,
                          **hit, "reached": any(hit.values())})
    trunc = [e for e in edges if e["reached"] and e["kind"] == EDGE_TRUNCATED]
    bnd = [e for e in edges if e["reached"] and e["kind"] == EDGE_BOUNDARY]

    def lab(e: dict) -> str:
        what = [w for w, k in (("1-D 95%", "ci95_1d"), ("joint 95%", "joint95"), ("minimum", "argmin")) if e[k]]
        return f"{e['param']} {e['side']} edge {e['edge_value']:g}: {e['kind']} ({', '.join(what)})"

    return {"status": EDGE_TRUNCATED if trunc else (EDGE_BOUNDARY if bnd else EDGE_INTERIOR),
            "truncated": bool(trunc), "at_parameter_boundary": bool(bnd), "edges": edges,
            "labels": [lab(e) for e in trunc + bnd]}


def _profile_values(rec: dict) -> dict:
    ia = profile_interval(rec["alpha_grid"], rec["profile_alpha_dev"])
    ib = profile_interval(rec["b0_grid"], rec["profile_b0_dev"])
    fi = rec["fisher"]
    ef = profile_edge_flags(rec)
    oc = rec.get("optimisation_checks") or {}
    nu = oc.get("nuisance") or {}
    rf = oc.get("refinement") or {}
    return {"width95_alpha": ia["width"], "width95_b0": ib["width"], "ci95_alpha": ia, "ci95_b0": ib,
            "region95_area": _f(rec["region95_area"]), "se_alpha": _f(fi.get("se_alpha")),
            "se_b0": _f(fi.get("se_b0")), "theta_se_deg": _f(fi.get("theta_se_deg")),
            "belief_eff_det": _f(fi.get("belief_eff_det")),
            "edge": bool(ia["touches_edge"] or ib["touches_edge"]), "edge_flags": ef, "edge_status": ef["status"],
            "grid_min_minus_fit_nll": _f(rec["grid_min_minus_fit_nll"]), "frac_success": _f(rec["frac_success"]),
            "argmin_alpha": _f(rec["argmin_alpha"]), "argmin_b0": _f(rec["argmin_b0"]),
            "fit_alpha": _f(rec["fit"]["alpha"]), "fit_b0": _f(rec["fit"]["b0"]),
            "has_checks": bool(oc), "prior_offset": _f(oc.get("prior_offset")),
            "penalised_gap_at_grid_min": _f(oc.get("penalised_gap_at_grid_min")),
            "penalised_gap_min": _f(oc.get("penalised_gap_min")), "grid_below_fit": bool(oc.get("grid_below_fit", False)),
            "nuisance_max_improvement": _f(nu.get("max_improvement")),
            "nuisance_max_improvement_near_region": _f(nu.get("max_improvement_near_region")),
            "nuisance_flag": bool(nu.get("flag", False)), "nuisance_flag_near_region": bool(nu.get("flag_near_region", False)),
            "nuisance_membership_changes": int(sum(int(nu.get(k, 0)) for k in (
                "n_joint95_membership_changes", "n_ci95_alpha_changes", "n_ci95_b0_changes"))),
            "nuisance_grid_min_improved": bool(nu.get("grid_min_improved", False)),
            "nuisance_restart_success_frac": _f(nu.get("restart_success_frac")),
            "has_refinement": bool(rf), "refine_converged": bool(rf.get("converged", False)),
            "refine_max_change": _f(rf.get("max_change_vs_warm_start")),
            "refine_max_change_near_region": _f(rf.get("max_change_vs_warm_start_near_region")),
            "refine_membership_changes": int(rf.get("n_joint95_membership_changes_vs_warm_start", 0)),
            "refine_points_changed": int(rf.get("n_points_changed", 0))}


def _nanmax(v: Sequence[float]) -> float:
    a = np.asarray(v, dtype=np.float64)
    return float(np.nanmax(a)) if np.isfinite(a).any() else float("nan")


def _nanmin(v: Sequence[float]) -> float:
    a = np.asarray(v, dtype=np.float64)
    return float(np.nanmin(a)) if np.isfinite(a).any() else float("nan")


def profile_check_counts(vals: Sequence[dict]) -> dict:
    """Per cell/arm counts of the edge flags and the optimisation checks over its profiles (seeds)."""
    v = list(vals)
    by_edge: dict[str, dict] = {}
    for x in v:
        for e in x["edge_flags"]["edges"]:
            k = f"{e['param']}_{e['side']} ({e['edge_value']:g})"
            d = by_edge.setdefault(k, {"kind": e["kind"], "ci95_1d": 0, "joint95": 0, "argmin": 0})
            for w in ("ci95_1d", "joint95", "argmin"):
                d[w] += int(e[w])
    st = [x["edge_status"] for x in v]
    trunc = [e for x in v for e in x["edge_flags"]["edges"] if e["kind"] == EDGE_TRUNCATED]
    bnd = [x for x in v if x["edge_flags"]["at_parameter_boundary"]]
    return {"n": len(v), "n_truncated_by_grid": st.count(EDGE_TRUNCATED),
            "n_at_parameter_boundary": len(bnd), "n_interior": st.count(EDGE_INTERIOR),
            "n_truncated_ci95_1d": int(sum(any(e["ci95_1d"] and e["kind"] == EDGE_TRUNCATED
                                               for e in x["edge_flags"]["edges"]) for x in v)),
            "n_truncated_joint95": int(sum(any(e["joint95"] and e["kind"] == EDGE_TRUNCATED
                                               for e in x["edge_flags"]["edges"]) for x in v)),
            "n_argmin_on_grid_edge": int(sum(any(e["argmin"] for e in x["edge_flags"]["edges"]) for x in v)),
            "n_argmin_truncated": int(sum(any(e["argmin"] and e["kind"] == EDGE_TRUNCATED
                                              for e in x["edge_flags"]["edges"]) for x in v)),
            "n_truncation_edge_checks": len(trunc), "by_edge": by_edge,
            "n_missing_optimisation_checks": int(sum(not x["has_checks"] for x in v)),
            "nuisance_max_improvement": _nanmax([x["nuisance_max_improvement"] for x in v]),
            "nuisance_max_improvement_near_region": _nanmax([x["nuisance_max_improvement_near_region"] for x in v]),
            "n_nuisance_flagged": int(sum(x["nuisance_flag"] for x in v)),
            "n_nuisance_flagged_near_region": int(sum(x["nuisance_flag_near_region"] for x in v)),
            "n_nuisance_membership_changes": int(sum(x["nuisance_membership_changes"] for x in v)),
            "n_nuisance_grid_min_improved": int(sum(x["nuisance_grid_min_improved"] for x in v)),
            "grid_min_minus_fit_nll_min": _nanmin([x["grid_min_minus_fit_nll"] for x in v]),
            "prior_offset_min": _nanmin([x["prior_offset"] for x in v]),
            "penalised_gap_min": _nanmin([x["penalised_gap_min"] for x in v]),
            "n_grid_below_fit": int(sum(x["grid_below_fit"] for x in v)),
            "frac_success_min": _nanmin([x["frac_success"] for x in v]),
            "frac_success_mean": float(np.nanmean([x["frac_success"] for x in v])) if v else float("nan"),
            "n_missing_refinement": int(sum(not x["has_refinement"] for x in v)),
            "n_refine_not_converged": int(sum(x["has_refinement"] and not x["refine_converged"] for x in v)),
            "refine_max_change": _nanmax([x["refine_max_change"] for x in v]),
            "refine_max_change_near_region": _nanmax([x["refine_max_change_near_region"] for x in v]),
            "n_refine_membership_changes": int(sum(x["refine_membership_changes"] for x in v)),
            "refine_points_changed_mean": float(np.mean([x["refine_points_changed"] for x in v])) if v else float("nan")}


def h2_profiles(records: Sequence[dict], pairs: Sequence[tuple[str, str]], *, master: int,
                seeds: Sequence[int] | None = None, n_boot: int = stats.N_BOOT) -> list[dict]:
    """H2 likelihood-profile and observed-Fisher companion (prespecified estimation, DESIGN §6.2).

    Per (no-probe, probe) pair and seed: widths of the approximate 95% profile intervals of alpha
    and b0 (2*dNLL <= 3.84 on the 1-D grid profiles), area of the joint 95% region (2*dNLL <= 5.99),
    and the observed-Fisher SEs of the matched C fit (alpha, b0, theta in degrees). Paired
    differences are noprobe - probe, so positive = the probe arm is TIGHTER; 95% percentile
    intervals over seeds (one resample matrix for the family). Grid edge contacts and
    grid-minimum-below-fit gaps are counted (they bound how literally the widths can be read).

    ``profile_checks[arm]`` (``profile_check_counts``): edge flags per profile (``profile_edge_flags``:
    TRUNCATED by grid vs at parameter boundary, for the 1-D 95% interval, the joint 95% region and the
    minimum), the nuisance-optimisation check (max theta-restart improvement; flagged > 1e-3 nats),
    the prior-corrected grid-vs-fit gap and the per-grid optimiser success fraction. The thresholds
    are approximate and the widths descriptive (``PROFILE_LIMITATIONS``)."""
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
            for arm, c in (("noprobe", p0), ("probe", p1)):
                row[f"edge_status_{arm}"] = vals[c][s_]["edge_status"]
                row[f"nuisance_max_impr_{arm}"] = vals[c][s_]["nuisance_max_improvement"]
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
        rec["profile_checks"] = {arm: profile_check_counts(vals[c].values()) for arm, c in (("noprobe", p0), ("probe", p1))}
        rec["edge_labels"] = {arm: {str(s_): vals[c][s_]["edge_flags"]["labels"] for s_ in sd
                                    if vals[c][s_]["edge_flags"]["labels"]} for arm, c in (("noprobe", p0), ("probe", p1))}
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


# ----------------------------------------------------------------------------- interval-method agreement
def _excl0(lo: float, hi: float) -> bool:
    return bool(lo > 0.0 or hi < 0.0)


def _agree_row(section: str, cell: Any, endpoint: str, criterion: str, ci: Mapping, ok: Mapping[str, bool]) -> dict:
    vals = [ok["pct"], ok["bca"], ok["t"]]
    return {"section": section, "cell": cell, "endpoint": endpoint, "criterion": criterion,
            "pct": ok["pct"], "bca": ok["bca"], "t": ok["t"], "agree": len(set(vals)) == 1,
            "mean": ci.get("mean"), "pct_lo": ci.get("pct_lo"), "pct_hi": ci.get("pct_hi"),
            "bca_lo": ci.get("bca_lo"), "bca_hi": ci.get("bca_hi"), "t_lo": ci.get("t_lo"), "t_hi": ci.get("t_hi")}


def interval_agreement(sec: Mapping[str, dict]) -> dict:
    """DESIGN §0 condition 9: for every decision-relevant endpoint, does the criterion hold under the
    percentile (primary), BCa and t intervals? H1 (primary cell and probe arm): lower bound > 0;
    H3: the 90% interval strictly inside the margins (and the IUT decision); H2 and the H2 profile
    companion: the 95% interval excludes 0. Reads the computed sections only; never alters a decision."""
    rows: list[dict] = []
    for key in ("H1_primary", "H1_secondary_arm"):
        if key not in sec:
            continue
        r = sec[key]["result"]
        for ep, ci in r["endpoints"].items():
            ok = {m: bool(ci[f"{m}_lo"] > 0) for m in ("pct", "bca", "t")}
            rows.append(_agree_row(key, r["cell"], ep, "95% lower bound > 0", ci, ok))
        rows.append(_agree_row(key, r["cell"], "DECISION (both endpoints)", "H1 rule", {},
                               {"pct": r["pass"], "bca": r["pass_bca"], "t": r["pass_t"]}))
    if "H3" in sec:
        r = sec["H3"]["result"]
        mg = r["margins"]
        for ep, ci in r["intervals"].items():
            m = mg["nll"] if ep.endswith("/nll") else mg["cos"]
            ok = {k: bool(-m < ci[f"{k}_lo"] and ci[f"{k}_hi"] < m) for k in ("pct", "bca", "t")}
            rows.append(_agree_row("H3", ep.rsplit("/", 1)[0], ep.rsplit("/", 1)[1], f"90% CI inside ±{m:g}", ci, ok))
        rows.append(_agree_row("H3", "all (IUT)", "DECISION (IUT)", "H3 rule", {},
                               {"pct": r["pass"], "bca": r["pass_bca"], "t": r["pass_t"]}))
    for x in sec.get("H2", {}).get("result", []):
        for ep, ci in x["intervals"].items():
            ok = {k: _excl0(ci[f"{k}_lo"], ci[f"{k}_hi"]) for k in ("pct", "bca", "t")}
            rows.append(_agree_row("H2", x["cells"][0], ep, "95% CI excludes 0", ci, ok))
    hp = sec.get("H2_profiles", {}).get("result")
    if isinstance(hp, list):
        for x in hp:
            for ep, ci in x["intervals"].items():
                if not ci.get("bootstrapped"):
                    continue
                ok = {k: _excl0(ci[f"{k}_lo"], ci[f"{k}_hi"]) for k in ("pct", "bca", "t")}
                rows.append(_agree_row("H2_profiles", x["cells"][0], ep, "95% CI excludes 0", ci, ok))
    dis = [r for r in rows if not r["agree"]]
    return {"n_checked": len(rows), "n_disagree": len(dis), "disagreements": dis, "all": rows,
            "note": ("Percentile intervals are PRIMARY (prespecified) and alone decide; BCa and t are sensitivity "
                     "checks (DESIGN §1, condition 9). A row with agree = no is reported as method-fragile; the "
                     "decision is never changed. Effect-size intervals are not decision-relevant and are not listed.")}


# ----------------------------------------------------------------------------- reporting revision R1
# Post-audit reporting additions (docs/AUDIT.md; configs/REPORTING_REVISION_R1.json). They are computed
# ONLY when ``analyze(..., reporting_revision=...)`` is given, read the same verified rows, datasets
# and profiles, never modify an existing section, and are labelled "R1 reporting diagnostic". With
# ``reporting_revision=None`` the output is the frozen analysis, unchanged.
R1_TAG = "R1 reporting diagnostic (post-audit; computed from the frozen rows; not a prespecified analysis)"
R1_PROFILE_GAP_TOL = 0.1   # nats: grid minimum this far above the fit = deviance reference is off-grid


def _ci_bounds(ci: Mapping) -> tuple[float, float]:
    return float(ci["pct_lo"]), float(ci["pct_hi"])


def r1_h3_margin_discrimination(rows: Sequence[dict], sec: Mapping[str, dict], *, n_boot: int = stats.N_BOOT,
                                seeds: Sequence[int] | None = None) -> dict:
    """Does the prespecified H3 rule (90% percentile intervals of NLL_A - NLL_C and cos_C - cos_A
    strictly inside +/-0.02 nats and +/-0.05) discriminate? The same single-cell TOST is applied to
    EVERY matched cell. Intervals are taken from the frozen sections where they exist (H3: the
    confirmatory family; H3_margin_calibration: its family) and otherwise computed with the
    H3_margin_calibration family, so a cell's interval is identical wherever it appears. Joined
    with the exploratory 95% C-vs-A intervals (``C_vs_A_all_cells``) to count cells that pass the
    equivalence rule although C is significantly better than A."""
    h3 = sec["H3"]["result"]
    mg = h3["margins"]
    calib = {x["cells"][0]: x for x in sec.get("H3_margin_calibration", {}).get("result", [])}
    cva = {x["cell"]: x for x in sec.get("C_vs_A_all_cells", {}).get("result", [])}
    recs = []
    for c in _cells(rows):
        if c in h3["cells"]:
            src, ints, within = "H3 (confirmatory family)", h3["intervals"], h3["within"]
        elif c in calib:
            src, ints, within = "H3_margin_calibration", calib[c]["intervals"], calib[c]["within"]
        else:
            x = h3_analysis(rows, [c], family="H3_margin_calibration", category="exploratory", n_boot=n_boot,
                            seeds=seeds)
            src, ints, within = "computed (H3_margin_calibration family)", x["intervals"], x["within"]
        nlo, nhi = _ci_bounds(ints[f"{c}/nll"])
        clo, chi = _ci_bounds(ints[f"{c}/cos"])
        s = _ac(rows, c, seeds=seeds)
        dcos = paired_diff(s["cos_c"], s["cos_a"]).values
        v = cva.get(c, {})
        recs.append({"cell": c, "interval_source": src, "pass_tost": bool(within[f"{c}/nll"] and within[f"{c}/cos"]),
                     "nll_within": bool(within[f"{c}/nll"]), "cos_within": bool(within[f"{c}/cos"]),
                     "nll90_lo": nlo, "nll90_hi": nhi, "cos90_lo": clo, "cos90_hi": chi,
                     "nll_margin_used": max(abs(nlo), abs(nhi)) / mg["nll"],
                     "cos_margin_used": max(abs(clo), abs(chi)) / mg["cos"],
                     "max_abs_seed_dcos": float(np.max(np.abs(dcos))),
                     "C_better_nll95": bool(_f(v.get("nll_lo")) > 0), "C_better_cos95": bool(_f(v.get("cosine_lo")) > 0)})
    passing = [r for r in recs if r["pass_tost"]]
    fails = [r for r in recs if not r["pass_tost"]]
    h1 = next((r for r in recs if r["cell"] == h3_h1_cell(sec)), None)
    h3c = [r for r in recs if r["cell"] in h3["cells"]]
    summ = {"n_cells": len(recs), "n_pass": len(passing), "n_fail": len(fails),
            "n_pass_with_C_better_nll95": sum(r["C_better_nll95"] for r in passing),
            "n_pass_with_C_better_nll_or_cos95": sum(r["C_better_nll95"] or r["C_better_cos95"] for r in passing),
            "n_fail_nll_only": sum((not r["nll_within"]) and r["cos_within"] for r in fails),
            "n_fail_cos": sum(not r["cos_within"] for r in fails),
            "failing_cells": [r["cell"] for r in fails],
            "h1_primary_cell": h1["cell"] if h1 else None, "h1_primary_passes_tost": bool(h1 and h1["pass_tost"]),
            "max_abs_seed_dcos_all_cells": max(r["max_abs_seed_dcos"] for r in recs),
            "cos_margin": mg["cos"], "nll_margin": mg["nll"],
            "h3_cells_max_nll_margin_used": max(r["nll_margin_used"] for r in h3c),
            "h3_cells_max_cos_margin_used": max(r["cos_margin_used"] for r in h3c)}
    note = (f"**H3 margin-discrimination caveat ({R1_TAG}).** The prespecified H3 rule passes, but its margins "
            f"barely discriminate in this simulator: the same 90% TOST passes in {summ['n_pass']} of {summ['n_cells']} "
            f"matched cells, including the H1 primary cell ({_fmt(summ['h1_primary_passes_tost'])}), and in "
            f"{summ['n_pass_with_C_better_nll95']} passing cells C is significantly better than A on NLL "
            f"(exploratory 95% interval > 0). All {summ['n_fail']} failures fail on NLL only "
            f"({summ['n_fail_nll_only']} NLL-only, {summ['n_fail_cos']} on cosine). No cell can fail the cosine margin "
            f"in practice: the largest single-seed |cos_C - cos_A| in any cell is "
            f"{summ['max_abs_seed_dcos_all_cells']:.3g} (margin {mg['cos']:g}). In the two H3 cells the 90% intervals "
            f"use at most {100 * summ['h3_cells_max_nll_margin_used']:.2g}% of the NLL margin and "
            f"{100 * summ['h3_cells_max_cos_margin_used']:.2g}% of the cosine margin. H3 PASS therefore means "
            "'no practically large A/C difference under the prespecified margins', not evidence that the margins "
            "separate drifting from stationary supervision. The margins are unchanged (DESIGN §0 condition 5).")
    return {"note": note, "summary": [summ], "table": recs}


def h3_h1_cell(sec: Mapping[str, dict]) -> str | None:
    return (sec.get("H1_primary") or {}).get("result", {}).get("cell")


R1_LABEL_ESTS = ("A", "B", "C", "D")


def r1_h2_label_artifact(rows: Sequence[dict], pairs: Sequence[tuple[str, str]], *, section: str,
                         n_boot: int = stats.N_BOOT, seeds: Sequence[int] | None = None) -> list[dict]:
    """Why the raw held-out NLL can differ between the H2 arms without any estimation gain. The
    held-out labels of each arm are drawn from that arm's OWN true belief path (the two arms see
    different training histories), so the label sets differ whenever beliefs drift. Per pair, paired
    noprobe - probe differences (positive = probe arm lower) of: the raw NLL of every estimator, the
    NLL of the TRUE generator probabilities on the same labels (``nll_true_p``, "oracle"), C's excess
    NLL (raw minus oracle) and the held-out label rate. If the oracle moves as much as the
    estimators, the raw-NLL difference is a label-set difference, not a probe benefit."""
    m = master_entropy(rows)
    out = []
    for p0, p1 in pairs:
        g = dict(fit_group="matched", expect=seeds)
        d: dict[str, SeedSeries] = {}
        for e in R1_LABEL_ESTS:
            if select(rows, cell=p0, estimator=e, fit_group="matched") and select(rows, cell=p1, estimator=e,
                                                                                    fit_group="matched"):
                d[f"nll_{e}"] = paired_diff(seed_series(rows, "nll", cell=p0, estimator=e, **g),
                                            seed_series(rows, "nll", cell=p1, estimator=e, **g))
        o0 = seed_series(rows, "nll_true_p", cell=p0, estimator="C", **g)
        o1 = seed_series(rows, "nll_true_p", cell=p1, estimator="C", **g)
        d["nll_oracle_true_p"] = paired_diff(o0, o1)
        d["excess_nll_C"] = paired_diff(seed_series(rows, "excess_nll", cell=p0, estimator="C", **g),
                                        seed_series(rows, "excess_nll", cell=p1, estimator="C", **g))
        d["label_rate_probe_minus_noprobe"] = paired_diff(
            seed_series(rows, "mean_label_rate", cell=p1, estimator="C", **g),
            seed_series(rows, "mean_label_rate", cell=p0, estimator="C", **g))
        ints = {k: bootstrap_one(v, master=m, family=f"R1_{section}_label_artifact", n_boot=n_boot)
                for k, v in d.items()}
        n_same = int(np.sum(np.abs(o0.values - o1.values) == 0.0))
        out.append({"section": section, "cells": [p0, p1], "n_seeds_identical_oracle_nll": n_same,
                    "n": int(o0.values.size), "intervals": ints})
    return out


def r1_h2_note(arts: Sequence[dict]) -> str:
    lines = [f"**H2 held-out label artifact ({R1_TAG}).** The raw held-out NLL of the two H2 arms is computed on "
             "DIFFERENT label sets: each arm's held-out labels are drawn from its own true belief path, and the "
             "arms' belief paths differ when beliefs drift. A raw-NLL difference is a probe benefit only if the "
             "oracle NLL (true generator probabilities, same labels) does not move. Excess NLL (raw minus oracle) "
             "removes the label-set difference. Positive = probe arm lower; 95% percentile intervals over seeds:",
             ""]
    for a in arts:
        it = a["intervals"]

        def q(k: str) -> str:
            v = it.get(k)
            if not v:
                return "-"
            return (f"{v['mean']:.2g} [{v['pct_lo']:.2g}, {v['pct_hi']:.2g}]" if v.get("bootstrapped")
                    else f"{v['mean']:.2g} (not bootstrapped)")
        lines.append(f"- `{a['cells'][0][:-3]}`: C raw {q('nll_C')}; oracle {q('nll_oracle_true_p')}; A raw "
                     f"{q('nll_A')}; D raw {q('nll_D')}; C excess {q('excess_nll_C')}; identical oracle NLL in "
                     f"{a['n_seeds_identical_oracle_nll']}/{a['n']} seeds.")
    lines.append("\nWhere the oracle and every estimator shift together and C's excess-NLL difference includes 0, "
                 "the raw-NLL interval reflects the label sets, not estimation. H2 is reported as null on every "
                 "estimation endpoint; the prespecified raw-NLL intervals above are unchanged.")
    return "\n".join(lines) + "\n"


def r1_interval_agreement_complete(sec: Mapping[str, dict]) -> dict:
    """The frozen ``interval_agreement`` rows (decision rows + H2 estimation rows) PLUS the rows it
    omitted: H2_budget (exploratory) and the beta/c mismatch grid (core-post-plan, C vs A), each
    with the criterion '95% CI excludes 0'. Every row gets a role (decision / estimation /
    exploratory / descriptive) and whether it is in the frozen table. Never changes a decision."""
    role = {"H1_primary": "decision (confirmatory)", "H1_secondary_arm": "estimation (prespecified, no decision)",
            "H3": "decision (confirmatory)", "H2": "estimation (prespecified, no threshold)",
            "H2_profiles": "estimation (prespecified companion, no threshold)"}
    rows = [{**r, "role": role.get(r["section"], "?"), "in_frozen_table": True}
            for r in sec["interval_agreement"]["result"]["all"]]
    for x in sec.get("H2_budget", {}).get("result", []):
        for ep, ci in x["intervals"].items():
            ok = {k: _excl0(ci[f"{k}_lo"], ci[f"{k}_hi"]) for k in ("pct", "bca", "t")}
            rows.append({**_agree_row("H2_budget", x["cells"][0], ep, "95% CI excludes 0", ci, ok),
                         "role": "exploratory", "in_frozen_table": False})
    for x in sec.get("mismatch", {}).get("result", {}).get("paired_C_vs_A", []):
        for ep in ("nll_A_minus_C", "cos_C_minus_A"):
            ci = x[ep]
            if not all(ci.get(f"{k}_{s}") is not None for k in ("pct", "bca", "t") for s in ("lo", "hi")):
                continue
            ok = {k: _excl0(ci[f"{k}_lo"], ci[f"{k}_hi"]) for k in ("pct", "bca", "t")}
            r = _agree_row("mismatch", f"{x['cell']} beta x{x['beta_ratio']:g} c x{x['c_ratio']:g}", ep,
                           "95% CI excludes 0", ci, ok)
            r["near_zero_difference"] = bool(abs(_f(ci.get("mean"))) < 1e-6)
            rows.append({**r, "role": "descriptive (core-post-plan)", "in_frozen_table": False})
    by: dict[str, dict] = {}
    for r in rows:
        b = by.setdefault(r["section"], {"section": r["section"], "role": r["role"], "n_checked": 0, "n_disagree": 0,
                                         "in_frozen_table": r["in_frozen_table"]})
        b["n_checked"] += 1
        b["n_disagree"] += int(not r["agree"])
    dis = [r for r in rows if not r["agree"]]
    nz = sum(bool(r.get("near_zero_difference")) for r in dis)
    note = (f"**Complete interval-method agreement table ({R1_TAG}).** {len(rows)} rows, {len(dis)} where percentile, "
            f"BCa and t disagree on the stated criterion. The frozen table (section interval_agreement) checked "
            f"{sec['interval_agreement']['result']['n_checked']} rows ({sec['interval_agreement']['result']['n_disagree']} "
            f"disagreements); this adds H2_budget and the beta/c mismatch rows. Only the H1 and H3 decision rows are "
            f"decision-relevant; all of them agree. {nz} mismatch disagreements are numerically zero differences "
            "(|mean| < 1e-6, C collapsed to A). Percentile intervals remain primary; nothing is re-decided.")
    return {"note": note, "by_section": list(by.values()), "disagreements": dis, "all": rows}


def r1_profile_resolution(records: Sequence[dict]) -> dict:
    """Grid-resolution diagnostics of the profile stage (audit PROF-1). Per cell and arm: the alpha
    grid step next to the median observed-Fisher SE of alpha, the number of profiles whose 1-D 95%
    alpha interval is a single grid point (width 0) or at most one step wide, and the number whose
    grid minimum lies more than R1_PROFILE_GAP_TOL nats above the fitted NLL (the deviance is then
    referenced to an off-grid minimum and 2dNLL is understated). ``alpha_width_reliable`` is False
    where the true alpha is the boundary 0 or any width is below the grid resolution."""
    by: dict[str, list[dict]] = defaultdict(list)
    for r in records:
        by[r["cell"]].append(r)
    out = []
    for cell in sorted(by):
        rs = by[cell]
        ag = np.asarray(rs[0]["alpha_grid"], dtype=np.float64)
        step = float(np.min(np.diff(ag)))
        w = np.array([profile_interval(r["alpha_grid"], r["profile_alpha_dev"])["width"] for r in rs])
        se = np.array([_f(r["fisher"].get("se_alpha")) for r in rs])
        gap = np.array([_f(r["grid_min_minus_fit_nll"]) for r in rs])
        truth = rs[0].get("truth")
        a_true = None if truth is None else float(truth["alpha"])
        n0, n1 = int(np.sum(w <= 1e-12)), int(np.sum(w <= step + 1e-12))
        med = float(np.nanmedian(se)) if np.isfinite(se).any() else float("nan")
        out.append({"cell": cell, "probes": bool(rs[0]["probes"]), "n": len(rs), "alpha_true": a_true,
                    "alpha_grid_step_min": step, "median_fisher_se_alpha": med,
                    "step_over_median_se": step / med if med and math.isfinite(med) and med > 0 else float("nan"),
                    "n_width95_alpha_zero": n0, "n_width95_alpha_le_one_step": n1,
                    "median_width95_alpha": float(np.median(w)),
                    "n_gridmin_gap_gt_tol": int(np.sum(gap > R1_PROFILE_GAP_TOL)), "max_gridmin_gap": float(np.max(gap)),
                    "alpha_width_reliable": bool(not (a_true == 0.0 or n1 > 0))})
    tot = sum(x["n"] for x in out)
    ng = sum(x["n_gridmin_gap_gt_tol"] for x in out)
    unrel = [x["cell"] for x in out if not x["alpha_width_reliable"]]
    a0 = [x for x in out if x["alpha_true"] == 0.0]
    note = (f"**Profile grid-resolution caveat ({R1_TAG}).** The approved alpha grid has a smallest step of "
            f"{min(x['alpha_grid_step_min'] for x in out):g}. In the alpha* = 0 cells this step is "
            f"{min(x['step_over_median_se'] for x in a0):.2g}-{max(x['step_over_median_se'] for x in a0):.2g} median "
            f"Fisher SEs of alpha, and the 1-D 95% alpha interval is a single grid point (width 0) in "
            f"{sum(x['n_width95_alpha_zero'] for x in a0)} of {sum(x['n'] for x in a0)} profiles there: alpha widths "
            f"in these cells are below grid resolution and NOT interpretable (cells/arms flagged unreliable: "
            f"{len(unrel)}). The grid minimum lies > {R1_PROFILE_GAP_TOL:g} nats above the fitted NLL in {ng} of {tot} "
            f"profiles (max {max(x['max_gridmin_gap'] for x in out):.3g} nats), so 2dNLL relative to the grid minimum "
            "is understated there. Widths are descriptive, arm-relative comparisons on identical grids.") if a0 else (
            f"**Profile grid-resolution caveat ({R1_TAG}).** grid minimum > {R1_PROFILE_GAP_TOL:g} nats above the fit "
            f"in {ng} of {tot} profiles.")
    return {"note": note, "table": out, "unreliable_alpha_width_cells": unrel}


def r1_sections(rows: Sequence[dict], datasets: Sequence[dict], sec: Mapping[str, dict],
                profiles: Sequence[dict] | None, *, n_boot: int, seeds: Sequence[int]) -> dict[str, dict]:
    """The R1 reporting sections (added after the frozen ones; never modify them)."""
    out = {"R1_H3_margin_discrimination": {
        "category": "exploratory", "title": "R1: H3 margin discrimination (same TOST on every matched cell)",
        "result": r1_h3_margin_discrimination(rows, sec, n_boot=n_boot, seeds=seeds)}}
    arts = r1_h2_label_artifact(rows, h2_pairs(datasets, "H2"), section="H2", n_boot=n_boot, seeds=seeds)
    arts_b = r1_h2_label_artifact(rows, h2_pairs(datasets, "H2_budget"), section="H2_budget", n_boot=n_boot,
                                  seeds=seeds)
    flat = [{"section": a["section"], "cell_noprobe": a["cells"][0], "quantity": k, **_ci_row(k, v),
             "bootstrapped": v.get("bootstrapped"), "n_seeds_identical_oracle_nll": a["n_seeds_identical_oracle_nll"]}
            for a in arts + arts_b for k, v in a["intervals"].items()]
    out["R1_H2_label_artifact"] = {
        "category": "exploratory", "title": "R1: H2 held-out label artifact (oracle and all estimators, noprobe - probe)",
        "result": {"note": r1_h2_note(arts), "note_budget": r1_h2_note(arts_b), "pairs": arts + arts_b,
                   "table": flat}}
    out["R1_interval_agreement_complete"] = {
        "category": "exploratory", "title": "R1: complete interval-method agreement table (all endpoints with intervals)",
        "result": r1_interval_agreement_complete(sec)}
    if profiles is not None:
        out["R1_profile_resolution"] = {"category": "exploratory",
                                        "title": "R1: profile grid resolution (alpha widths at alpha* = 0)",
                                        "result": r1_profile_resolution(profiles)}
    return out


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
            profiles_status: str = "not provided (no profile records were passed)",
            reporting_revision: Mapping | None = None) -> dict:
    """Full Phase 3 analysis of VERIFIED inputs (``sweeps.load_verified``). Returns a JSON-safe dict
    of labelled sections. ``seeds`` is the planned seed list: every series must hold exactly these.
    ``profiles`` are the profile-stage records (``sweeps.load_verified_profiles``) or None with a
    ``profiles_status`` explaining why (reported, never silently omitted). ``reporting_revision``
    (the verified revision record, e.g. configs/REPORTING_REVISION_R1.json) adds the R1 reporting
    sections (``r1_sections``) after the frozen ones; None reproduces the frozen analysis."""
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
                              "result": h2_profiles(profiles, pp, master=m, **kw),
                              "limitations": list(PROFILE_LIMITATIONS)}
    else:
        sec["H2_profiles"] = {"category": "prespecified-estimation",
                              "title": "H2 companion: likelihood profiles over (b0, alpha) and observed-Fisher SEs",
                              "result": {"status": profiles_status}, "limitations": list(PROFILE_LIMITATIONS)}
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
    ava_cells = [S.H1_PRIMARY, S.recency_cell_name(0.05, 0.2, None, False), S.recency_cell_name(0.05, 0.8, None, False)]
    sec["assisted_vs_autonomous"] = {
        "category": "exploratory",
        "title": "Executed (assisted) vs autonomous success and the assisted-outcome confound (descriptive)",
        "result": assisted_vs_autonomous(main_datasets, ava_cells)}
    sec["interval_agreement"] = {
        "category": "prespecified-estimation",
        "title": "Interval-method agreement: percentile (primary) vs BCa vs t on decision-relevant endpoints",
        "result": interval_agreement(sec)}
    if reporting_revision is not None:
        sec.update(r1_sections(main_rows, main_datasets, sec, profiles, n_boot=n_boot, seeds=seeds))
    res = {"label": label, "seeds": seeds, "n_seeds": len(seeds), "n_boot": n_boot,
           "n_boot_prespecified": n_boot == stats.N_BOOT,
           "n_rows": {"main": len(main_rows), "mismatch": len(mm_rows or [])},
           "categories": {k: v["category"] for k, v in sec.items()}, "sections": sec}
    if reporting_revision is not None:
        res["reporting_revision"] = dict(reporting_revision)
    return res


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


def _effect_rows(eff: Mapping, ident: Mapping) -> list[dict]:
    """Flat rows of one ``effect_sizes`` block (each row labelled with EFFECT_NOTE)."""
    out = []
    for k, v in eff["endpoints"].items():
        out.append({**ident, "quantity": k, "mean": v.get("mean"), "cohen_dz": v.get("cohen_dz"),
                    "pct_lo": v.get("pct_lo"), "pct_hi": v.get("pct_hi"), "bca_lo": v.get("bca_lo"),
                    "bca_hi": v.get("bca_hi"), "t_lo": v.get("t_lo"), "t_hi": v.get("t_hi"),
                    "level": eff["level"], "n_seeds_positive": v.get("n_seeds_positive"), "note": eff["note"]})
    return out


def section_tables(name: str, sec: dict) -> dict[str, list[dict]]:
    """Flat tables of one section (also written as CSV)."""
    r = sec["result"]
    if name in ("H1_primary", "H1_secondary_arm"):
        ends = [_ci_row(k, v, {"positive_pct": v["positive_percentile"], "positive_bca": v["positive_bca"],
                               "positive_t": v["positive_t"], "fragile": v["fragile"],
                               "n_seeds_positive": v["n_seeds_positive"]}) for k, v in r["endpoints"].items()]
        return {"endpoints": ends, "effect_sizes": _effect_rows(r["effect_sizes"], {"cell": r["cell"]}),
                "per_seed": r["per_seed"]}
    if name in ("H2", "H2_budget"):
        out, eff = [], []
        for x in r:
            for k, v in x["intervals"].items():
                out.append({"cell_noprobe": x["cells"][0], **_ci_row(k, v)})
            eff += _effect_rows(x["effect_sizes"], {"cell_noprobe": x["cells"][0]})
        return {"intervals": out, "effect_sizes": eff}
    if name == "H3":
        return {"intervals": [_ci_row(k, v, {"within_margin": r["within"][k]}) for k, v in r["intervals"].items()],
                "effect_sizes": [e for c, es in r["effect_sizes"].items() for e in _effect_rows(es, {"cell": c})]}
    if name == "H3_margin_calibration":
        return {"intervals": [_ci_row(k, v, {"within_margin": x["within"][k], "cell_pass": x["pass"]})
                              for x in r for k, v in x["intervals"].items()],
                "effect_sizes": [e for x in r for c, es in x["effect_sizes"].items() for e in _effect_rows(es, {"cell": c})]}
    if name == "assisted_vs_autonomous":
        return {"by_cell": r["by_cell"], "by_round": r["by_round"]}
    if name == "interval_agreement":
        return {"disagreements": r["disagreements"], "all": r["all"]}
    if name == "mismatch":
        pc = [{"cell": x["cell"], "fit_group": x["fit_group"], "beta_ratio": x["beta_ratio"], "c_ratio": x["c_ratio"],
               "nll_A_minus_C_mean": x["nll_A_minus_C"]["mean"], "nll_lo": x["nll_A_minus_C"].get("pct_lo"),
               "nll_hi": x["nll_A_minus_C"].get("pct_hi"), "nll_bca_lo": x["nll_A_minus_C"].get("bca_lo"),
               "nll_bca_hi": x["nll_A_minus_C"].get("bca_hi"), "nll_t_lo": x["nll_A_minus_C"].get("t_lo"),
               "nll_t_hi": x["nll_A_minus_C"].get("t_hi"), "cos_C_minus_A_mean": x["cos_C_minus_A"]["mean"],
               "cos_lo": x["cos_C_minus_A"].get("pct_lo"), "cos_hi": x["cos_C_minus_A"].get("pct_hi"),
               "cos_bca_lo": x["cos_C_minus_A"].get("bca_lo"), "cos_bca_hi": x["cos_C_minus_A"].get("bca_hi"),
               "cos_t_lo": x["cos_C_minus_A"].get("t_lo"), "cos_t_hi": x["cos_C_minus_A"].get("t_hi")}
              for x in r["paired_C_vs_A"]]
        eff = [e for x in r["paired_C_vs_A"]
               for e in _effect_rows(x["effect_sizes"], {"cell": x["cell"], "fit_group": x["fit_group"]})]
        return {"grid": r["grid"], "paired_C_vs_A": pc, "effect_sizes": eff}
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
                            "pct_hi": v.get("pct_hi"), "bca_lo": v.get("bca_lo"), "bca_hi": v.get("bca_hi"),
                            "t_lo": v.get("t_lo"), "t_hi": v.get("t_hi"), "n": v.get("n"), "bootstrapped": v.get("bootstrapped"),
                            "n_edge_noprobe": x["n_edge_noprobe"], "n_edge_probe": x["n_edge_probe"]})
            per += [{"cell_noprobe": x["cells"][0], **row} for row in x["per_seed"]]
        chk, edg = [], []
        for x in r:
            for arm, c in zip(("noprobe", "probe"), x["cells"]):
                pc = x.get("profile_checks", {}).get(arm)
                if pc is None:
                    continue
                chk.append({"cell": c, "arm": arm, **{k: v for k, v in pc.items() if k != "by_edge"}})
                edg += [{"cell": c, "arm": arm, "edge": k, **v} for k, v in pc["by_edge"].items()]
        return {"intervals": out, "profile_checks": chk, "edge_flags": edg, "per_seed": per}
    if name == "H2_matched_prefix":
        dif = [{"cell": x["cell"], "ranks": json.dumps(x["ranks"]),
                **{f"common_rate_d_{k}": x["common_rate_early_minus_late"].get(k) for k in ("mean", "pct_lo", "pct_hi")},
                **{f"belief_d_{k}": x["true_belief_early_minus_late"].get(k) for k in ("mean", "pct_lo", "pct_hi")}}
               for x in r["early_minus_late"]]
        return {"by_round": r["by_round"], "early_minus_late": dif}
    if name.startswith("R1_") and isinstance(r, dict):
        return {k: [{c: (json.dumps(v) if isinstance(v, (list, dict)) else v) for c, v in x.items()} for x in r[k]]
                for k in ("summary", "by_section", "disagreements", "table", "all") if r.get(k)}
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
    rv = res.get("reporting_revision")
    allsec = res["sections"]
    if rv:
        of = rv.get("original_freeze", {})
        out.append(f"**Reporting revision {rv.get('revision_id')}** ({rv.get('date')}; {rv.get('authorised')}). "
                   f"{rv.get('summary', '')} Original freeze: `{of.get('frozen_file')}` (sha256 "
                   f"{str(of.get('frozen_file_sha256'))[:12]}, code {str(of.get('freeze_code_sha256'))[:12]}, commit "
                   f"{str(of.get('frozen_code_commit'))[:12]}); experimental (data/fit) code hash "
                   f"{str(rv.get('experimental_code', {}).get('compute_source_sha256'))[:12]}, unchanged. Every section "
                   "below without an R1 tag is the frozen analysis, number for number (verified by "
                   "experiments/verify_reporting_revision.py); R1 caveats are placed next to the results they "
                   "qualify, and the R1 sections are listed at the end.\n")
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
            if "R1_H3_margin_discrimination" in allsec:
                out.append(allsec["R1_H3_margin_discrimination"]["result"]["note"] + "\n")
        if name == "H2" and "R1_H2_label_artifact" in allsec:
            out.append(allsec["R1_H2_label_artifact"]["result"]["note"])
        if name == "H2_budget" and "R1_H2_label_artifact" in allsec:
            out.append(allsec["R1_H2_label_artifact"]["result"]["note_budget"])
        if name == "assisted_vs_autonomous" and r.get("cells_without_counterfactual"):
            out.append(f"**Counterfactual missing for cells:** {r['cells_without_counterfactual']}\n")
        if name == "H2_profiles" and isinstance(r, list):
            pcs = [pc for x in r for pc in x.get("profile_checks", {}).values()]
            n = sum(pc["n"] for pc in pcs)
            out.append(f"**Profile edge and optimisation flags** ({n} profiles): "
                       f"{sum(pc['n_truncated_by_grid'] for pc in pcs)} {EDGE_TRUNCATED} (1-D 95% interval, joint 95% "
                       f"region or minimum at the alpha = 0.6 grid edge; width is then a lower bound), "
                       f"{sum(pc['n_at_parameter_boundary'] for pc in pcs)} {EDGE_BOUNDARY} (alpha = 0, b0 = 0 or 1), "
                       f"{sum(pc['n_argmin_on_grid_edge'] for pc in pcs)} with the minimum on a grid edge; nuisance "
                       f"check: {sum(pc['n_nuisance_flagged'] for pc in pcs)} profiles with a theta-restart improvement "
                       f"> {NUISANCE_TOL:g} nats ({sum(pc['n_nuisance_flagged_near_region'] for pc in pcs)} at contour / "
                       f"minimum points; {sum(pc['n_nuisance_membership_changes'] for pc in pcs)} 95%-membership "
                       f"changes), {sum(pc['n_grid_below_fit'] for pc in pcs)} with a prior-corrected grid value below "
                       f"the fit (< {PENALISED_GAP_TOL:g}), {sum(pc['n_missing_optimisation_checks'] for pc in pcs)} "
                       "without optimisation checks. Multi-start refinement (fitted theta + Fibonacci seeding + "
                       f"neighbour continuation): {sum(pc['n_refine_not_converged'] for pc in pcs)} not converged, "
                       f"{sum(pc['n_missing_refinement'] for pc in pcs)} missing; largest lowering vs the single "
                       f"warm start {_nanmax([pc['refine_max_change'] for pc in pcs]):.3g} nats "
                       f"({_nanmax([pc['refine_max_change_near_region'] for pc in pcs]):.3g} where 2dNLL <= 20), "
                       f"{sum(pc['n_refine_membership_changes'] for pc in pcs)} joint-95% membership changes vs the "
                       "warm start. The nuisance check above is the independent final check on the refined surface. "
                       "Counts per cell and arm: tables `profile_checks` and "
                       "`edge_flags`.\n")
        if name.startswith("H2_profiles") and sec.get("limitations"):
            out.append("**Limitations of the likelihood-ratio thresholds:**\n\n" +
                       "\n".join(f"- {x}" for x in sec["limitations"]) + "\n")
            if name == "H2_profiles" and "R1_profile_resolution" in allsec:
                out.append(allsec["R1_profile_resolution"]["result"]["note"] + "\n")
        if name == "interval_agreement":
            out.append(f"Checked {r['n_checked']} decision-relevant endpoint/decision rows; "
                       f"**{r['n_disagree']} where percentile, BCa and t disagree** (listed first).\n")
            if "R1_interval_agreement_complete" in allsec:
                out.append(allsec["R1_interval_agreement_complete"]["result"]["note"] + " Full table: section "
                           "R1_interval_agreement_complete.\n")
        if name == "mismatch" and r.get("matched_determinism"):
            dm = r["matched_determinism"]
            out.append(f"Matched-cell determinism: {dm['n_compared']} (1,1) rows compared with main, "
                       f"{dm['n_differing']} differing, {dm['n_without_main_row']} without a main row.\n")
        for tname, t in section_tables(name, sec).items():
            if name == "intervention_by_round":
                break
            if name == "assisted_vs_autonomous" and tname == "by_round":
                t = [x for x in t if x["cell"] in r.get("key_cells", [])]
                tname = "by_round (key cells; all cells in the CSV)"
            if tname == "effect_sizes":
                out.append(f"\n**effect sizes ({EFFECT_NOTE})**\n\n" + md_table([{k: v for k, v in x.items() if k != "note"}
                                                                                 for x in t]))
                continue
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
           "profile_interval", "check_seed_coverage", "CATEGORIES", "effect_sizes", "cohen_dz", "EFFECT_NOTE",
           "assisted_vs_autonomous", "interval_agreement", "profile_edge_flags", "profile_check_counts",
           "PROFILE_LIMITATIONS"]
