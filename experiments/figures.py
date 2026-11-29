"""Figures from SAVED results only (no hand-entered numbers): DESIGN.md §6, SPEC deliverables.

Inputs: an analysis directory written by experiments/analyze.py (analysis.json), the sweeps' collected
rows/datasets (results/<out>/rows.json, datasets.json), the main sweep's profile stage
(results/<out>/profiles/profiles.json) and, for the validation profile figure, the arrays written by
experiments/profiles.py (results/raw/pilot/validation/profiles/*.npz, with the profiled cell's truth
read from results/pilot/validation/profiles/profiles_summary.json). A figure whose inputs are
missing is skipped and listed as such in figures_manifest.json.

Provenance: the sweep results are read only through the same verification as experiments/analyze.py
(``analyze.load_inputs``), and the figures are refused (exit code 2) unless analysis.json was made from
exactly those files (sha256 recorded in its "inputs"). The output directory is written to a temp
sibling and swapped in as a whole, so no figure of an earlier run survives.

Figures (PNG, light theme, colour-blind-safe categorical order A blue, B orange, C aqua, D yellow):
  paired_differences.png     seed-level paired differences with bootstrap CIs, H1 / H2 / H3
  mismatch_<cell>.png        beta/c mismatch heatmaps (angle, excess NLL) per estimator
  belief_paths.png           true belief paths vs the paths implied by C and A
  intervention_by_round.png  eligible intervention rate and success rate by checkpoint round
  recovery_angles.png        reward-recovery angle by estimator (seed dots + mean)
  h2_profiles.png            H2 companion: 1-D profile deviance over alpha and b0, both arms, per cell
  matched_prefix.png         H2 companion: matched-prefix intervention rate by probe round
  assisted_vs_autonomous.png true belief vs executed (assisted) and autonomous success by round
  likelihood_profiles.png    validation likelihood profiles with / without probes

Usage::

    .venv/bin/python experiments/figures.py --analysis results/pilot/smoke/analysis \\
        --main-sweep configs/sweep_pilot_smoke.json --mismatch-sweep configs/sweep_pilot_smoke_mismatch.json \\
        --out results/pilot/smoke/figures
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Sequence

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

from supervisor_belief_drift import analysis as AN  # noqa: E402
from supervisor_belief_drift import experiment as X  # noqa: E402
from supervisor_belief_drift import sweeps as S  # noqa: E402

EST_COLOR = {"A": "#2a78d6", "B": "#eb6834", "C": "#1baf7a", "D": "#eda100"}
SERIES = ("#2a78d6", "#eb6834", "#1baf7a", "#eda100")
INK, INK2, MUTED, GRID, BASE, SURFACE = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#fcfcfb"
SEQ = LinearSegmentedColormap.from_list("seq_blue", ["#cde2fb", "#86b6ef", "#3987e5", "#256abf", "#184f95", "#0d366b"])
PROFILE_DIR = X.DEFAULT_ROOT / "raw" / "pilot" / "validation" / "profiles"
PROFILE_SUMMARY = X.DEFAULT_ROOT / "pilot" / "validation" / "profiles" / "profiles_summary.json"
ARM_COLOR = {False: "#2a78d6", True: "#eb6834"}


def style() -> None:
    plt.rcParams.update({
        "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE,
        "font.family": "sans-serif", "font.size": 8.5, "axes.titlesize": 9, "axes.labelsize": 8.5,
        "axes.edgecolor": BASE, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
        "text.color": INK, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
        "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True, "lines.linewidth": 2.0,
        "legend.frameon": False, "legend.fontsize": 8,
    })


def _suptitle(fig, title: str, label: str) -> None:
    fig.suptitle(title + (f"\n{label}" if label else ""), fontsize=9.5, color=INK, x=0.01, ha="left")


def _save(fig, path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return path


# ----------------------------------------------------------------------------- paired differences
def _forest_items(an: dict) -> list[dict]:
    """(label, per-seed nll diffs, per-seed cos diffs, nll CI, cos CI, level, margins) from analysis.json."""
    sec = an["sections"]
    items = []
    for key, tag in (("H1_primary", "H1 primary [confirmatory]"), ("H1_secondary_arm", "H1 probe arm [prespec. estimation]")):
        if key in sec:
            r = sec[key]["result"]
            ps = r["per_seed"]
            items.append({"label": f"{tag}\n{r['cell']}", "d_nll": [p["d_nll"] for p in ps],
                          "d_cos": [p["d_cos"] for p in ps], "ci_nll": r["endpoints"]["nll"],
                          "ci_cos": r["endpoints"]["cos"], "level": 95, "margins": None})
    for r in sec.get("H2", {}).get("result", []):
        ps = r["per_seed"]
        items.append({"label": f"H2 C, P0 vs P1 [prespec. estimation]\n{r['cells'][0][:-3]}", "d_nll": [p["d_nll"] for p in ps],
                      "d_cos": [p["d_cos"] for p in ps], "ci_nll": r["intervals"]["nll"],
                      "ci_cos": r["intervals"]["cos"], "level": 95, "margins": None})
    if "H3" in sec:
        r = sec["H3"]["result"]
        for c in r["cells"]:
            ps = r["per_seed"][c]
            items.append({"label": f"H3 equivalence [confirmatory]\n{c}", "d_nll": [p["d_nll"] for p in ps],
                          "d_cos": [p["d_cos"] for p in ps], "ci_nll": r["intervals"][f"{c}/nll"],
                          "ci_cos": r["intervals"][f"{c}/cos"], "level": 90,
                          "margins": (r["margins"]["nll"], r["margins"]["cos"])})
    return items


def fig_paired_differences(an: dict, out: Path, label: str) -> Path | None:
    items = _forest_items(an)
    if not items:
        return None
    n = len(items)
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 0.48 * n + 1.6), sharey=True)
    g = np.random.default_rng(0)  # jitter only (presentation), fixed
    for ax, key, ci_key, mi, xl in ((axes[0], "d_nll", "ci_nll", 0, "NLL difference (nats/decision)"),
                                    (axes[1], "d_cos", "ci_cos", 1, "cosine difference")):
        ax.axvline(0.0, color=BASE, lw=1.0, zorder=1)
        span = []
        for i, it in enumerate(items):
            y = n - 1 - i
            d = np.asarray(it[key], dtype=float)
            ci = it[ci_key]
            ax.scatter(d, y + g.uniform(-0.15, 0.15, d.size), s=10, color=MUTED, alpha=0.8, lw=0, zorder=2)
            ax.hlines(y, ci["pct_lo"], ci["pct_hi"], color=INK, lw=2.0, zorder=3)
            ax.scatter([ci["mean"]], [y], s=34, color=INK, zorder=4, edgecolor=SURFACE, linewidth=1.5)
            span += list(d) + [ci["pct_lo"], ci["pct_hi"]]
        lo, hi = float(np.min(span)), float(np.max(span))
        pad = 0.08 * max(hi - lo, 1e-12)
        ax.set_xlim(lo - pad, hi + pad)
        for i, it in enumerate(items):
            if it["margins"] is None:
                continue
            m = it["margins"][mi]
            y = n - 1 - i
            for s in (-m, m):
                if lo - pad <= s <= hi + pad:
                    ax.vlines(s, y - 0.35, y + 0.35, color="#e34948", lw=1.2, linestyles="--", zorder=2)
            if not (lo - pad <= m <= hi + pad):
                ax.annotate(f"margin ±{m:g} off-scale", (hi + pad, y + 0.22), ha="right", fontsize=6.5, color=INK2)
        ax.set_xlabel(xl)
        ax.ticklabel_format(axis="x", style="sci", scilimits=(-3, 3))
    axes[0].set_yticks(range(n))
    axes[0].set_yticklabels([f"{it['label']} ({it['level']}%)" for it in reversed(items)], fontsize=7)
    axes[0].set_title("NLL: positive = C (or probe arm) better", loc="left")
    axes[1].set_title("Cosine: positive = C (or probe arm) better", loc="left")
    _suptitle(fig, "Seed-level paired differences; dots = seeds, bar = percentile bootstrap CI, black dot = mean",
              label)
    return _save(fig, out / "paired_differences.png")


# ----------------------------------------------------------------------------- mismatch
def fig_mismatch(an: dict, out: Path, label: str) -> list[Path]:
    sec = an["sections"].get("mismatch")
    if not sec:
        return []
    grid = sec["result"]["grid"]
    ratios = sorted({g["beta_ratio"] for g in grid})
    cratios = sorted({g["c_ratio"] for g in grid})
    paths = []
    for cell in sorted({g["cell"] for g in grid}):
        sub = [g for g in grid if g["cell"] == cell]
        ests = [e for e in AN.ESTS if any(g["estimator"] == e for g in sub)]
        metrics = (("angle_mean", "mean angle to θ* (deg)"), ("excess_nll_mean", "mean excess NLL (nats/decision)"))
        fig, axes = plt.subplots(len(metrics), len(ests), figsize=(2.3 * len(ests) + 0.8, 2.3 * len(metrics) + 0.9),
                                 squeeze=False)
        for mi, (mk, mlab) in enumerate(metrics):
            vals = np.array([g[mk] for g in sub], dtype=float)
            vmin, vmax = float(np.nanmin(vals)), float(np.nanmax(vals))
            for ei, est in enumerate(ests):
                ax = axes[mi, ei]
                M = np.full((len(ratios), len(cratios)), np.nan)
                flags = [["" for _ in cratios] for _ in ratios]
                for g in sub:
                    if g["estimator"] != est:
                        continue
                    i, j = ratios.index(g["beta_ratio"]), cratios.index(g["c_ratio"])
                    M[i, j] = g[mk]
                    f = []
                    if g["n_cos_negative"]:
                        f.append(f"cos<0:{g['n_cos_negative']}")
                    if g.get("n_C_collapsed_to_A"):
                        f.append(f"α̂=0:{g['n_C_collapsed_to_A']}")
                    if g.get("n_belief_at_bound"):
                        f.append(f"bnd:{g['n_belief_at_bound']}")
                    flags[i][j] = "\n".join(f)
                im = ax.imshow(M, cmap=SEQ, vmin=vmin, vmax=vmax, origin="lower", aspect="equal")
                for i in range(len(ratios)):
                    for j in range(len(cratios)):
                        if np.isfinite(M[i, j]):
                            frac = (M[i, j] - vmin) / (vmax - vmin) if vmax > vmin else 0.0
                            col = "#ffffff" if frac > 0.55 else INK
                            ax.text(j, i + 0.12, f"{M[i, j]:.3g}", ha="center", va="center", fontsize=7, color=col)
                            if flags[i][j]:
                                ax.text(j, i - 0.25, flags[i][j], ha="center", va="center", fontsize=5.2, color=col)
                ax.set_xticks(range(len(cratios)), [f"{r:g}" for r in cratios])
                ax.set_yticks(range(len(ratios)), [f"{r:g}" for r in ratios])
                ax.grid(False)
                ax.set_xlabel("c assumed / c*")
                if ei == 0:
                    ax.set_ylabel(f"{mlab}\nβ assumed / β*")
                if mi == 0:
                    ax.set_title(f"estimator {est}", loc="left")
            fig.colorbar(im, ax=list(axes[mi]), fraction=0.025, pad=0.02)
        _suptitle(fig, f"[core-post-plan] β/c mismatch grid (descriptive): {cell}; data at β*=10, c*=0.5", label)
        paths.append(_save(fig, out / f"mismatch_{cell}.png"))
    return paths


# ----------------------------------------------------------------------------- belief paths
def _key_cells(cells: Sequence[str]) -> list[str]:
    want = [S.H1_PRIMARY, S.recency_cell_name(0.05, 0.2, None, False), S.recency_cell_name(0.05, 0.8, None, False),
            S.recency_cell_name(0.3, 0.2, None, False), S.betabern_cell_name(20.0, 0.5, False), S.H3_CELLS[0]]
    return [c for c in want if c in cells]


def fig_belief_paths(rows: list[dict], datasets: list[dict], out: Path, label: str) -> Path | None:
    cells = _key_cells(sorted({d["cell"] for d in datasets}))
    if not cells:
        return None
    nc = min(3, len(cells))
    nr = int(np.ceil(len(cells) / nc))
    fig, axes = plt.subplots(nr, nc, figsize=(3.1 * nc, 2.5 * nr + 0.6), squeeze=False, sharey=True,
                             gridspec_kw={"hspace": 0.45})
    for k, cell in enumerate(cells):
        ax = axes[k // nc, k % nc]
        ds = sorted([d for d in datasets if d["cell"] == cell], key=lambda d: d["seed"])
        bt = np.array([d["belief_true"] for d in ds], dtype=float)
        ep = np.arange(bt.shape[1])
        for b in bt:
            ax.plot(ep, b, color=GRID, lw=0.8, zorder=1)
        ax.plot(ep, bt.mean(0), color=INK, lw=2.0, label="true belief (mean)", zorder=3)
        for est, ls in (("C", "-"), ("A", "--")):
            paths = []
            for d in ds:
                r = AN.select(rows, cell=cell, estimator=est, fit_group="matched", seed=d["seed"])
                if r:
                    paths.append(AN.fitted_belief_path(r[0], d["outcome"], d["belief_true"]))
            if paths:
                ax.plot(ep, np.mean(paths, 0), color=EST_COLOR[est], lw=2.0, ls=ls, label=f"{est} fitted (mean)", zorder=2)
        ax.set_title(cell, loc="left", fontsize=7.5)
        ax.set_ylim(0, 1)
        if k // nc == nr - 1 or k + nc >= len(cells):
            ax.set_xlabel("training episode")
        if k % nc == 0:
            ax.set_ylabel("belief b")
    for k in range(len(cells), nr * nc):
        axes[k // nc, k % nc].axis("off")
    axes[0, 0].legend(loc="lower right")
    _suptitle(fig, "[exploratory] True supervisor belief per episode (grey: seeds) and the paths implied by C and A", label)
    return _save(fig, out / "belief_paths.png")


# ----------------------------------------------------------------------------- intervention by round
def fig_intervention_by_round(an: dict, out: Path, label: str) -> Path | None:
    ibr = an["sections"].get("intervention_by_round", {}).get("result", [])
    cells = _key_cells(sorted({r["cell"] for r in ibr}))[:4]
    if not cells:
        return None
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.0))
    for i, cell in enumerate(cells):
        rs = sorted([r for r in ibr if r["cell"] == cell], key=lambda r: r["round"])
        x = [r["round"] for r in rs]
        axes[0].plot(x, [r["intervention_rate"] for r in rs], color=SERIES[i], marker="o", ms=4, label=cell)
        axes[1].plot(x, [r["success_rate"] for r in rs], color=SERIES[i], marker="o", ms=4, label=cell)
    axes[0].set_ylabel("eligible intervention rate")
    axes[1].set_ylabel("episode success rate")
    for ax in axes:
        ax.set_xlabel("checkpoint round")
        ax.set_xticks(range(10))
    axes[1].set_ylim(0, 1)
    axes[0].legend(fontsize=6.5, loc="upper right")
    _suptitle(fig, "[exploratory] Supervisor intervention rate and executed success by round (mean over seeds)", label)
    return _save(fig, out / "intervention_by_round.png")


# ----------------------------------------------------------------------------- executed vs autonomous
def fig_assisted_vs_autonomous(an: dict, out: Path, label: str) -> Path | None:
    """DESIGN §0 condition 3 (exploratory, descriptive): per key cell (H1 primary, recency alpha = 0.05),
    the mean true belief, executed (assisted) success, autonomous counterfactual success and the
    checkpoint weight w_k by round (means over seeds, all episodes of the round)."""
    r = an["sections"].get("assisted_vs_autonomous", {}).get("result", {})
    cells = [c for c in r.get("key_cells", []) if any(x["cell"] == c for x in r.get("by_round", []))]
    if not cells:
        return None
    fig, axes = plt.subplots(1, len(cells), figsize=(3.2 * len(cells), 3.0), squeeze=False, sharey=True)
    for k, cell in enumerate(cells):
        ax = axes[0, k]
        rs = sorted([x for x in r["by_round"] if x["cell"] == cell], key=lambda x: x["round"])
        x = [q["round"] for q in rs]
        ax.plot(x, [q["mean_true_belief"] for q in rs], color=INK, lw=2.0, label="true belief (mean)")
        ax.plot(x, [q["success_rate"] for q in rs], color=SERIES[0], marker="o", ms=4, label="executed success")
        ax.plot(x, [q["autonomous_success_rate"] for q in rs], color=SERIES[1], marker="s", ms=4,
                label="autonomous success")
        if all(q.get("checkpoint_weight") is not None for q in rs):
            ax.plot(x, [q["checkpoint_weight"] for q in rs], color=MUTED, lw=1.0, ls="--", label="checkpoint weight w_k")
        ax.set_title(cell, loc="left", fontsize=7.5)
        ax.set_xlabel("checkpoint round")
        ax.set_xticks(range(len(x)))
        ax.set_ylim(0, 1)
        if k == 0:
            ax.set_ylabel("belief / success rate")
    axes[0, 0].legend(loc="upper left", fontsize=6.5)
    fig.subplots_adjust(top=0.78)                     # room for the two-line title above the panel titles
    _suptitle(fig, "[exploratory] True belief vs executed (assisted) and autonomous counterfactual success by round "
                   "(mean over seeds)", label)
    return _save(fig, out / "assisted_vs_autonomous.png")


# ----------------------------------------------------------------------------- recovery angles
def fig_recovery_angles(rows: list[dict], out: Path, label: str) -> Path | None:
    cells = _key_cells(sorted({r["cell"] for r in rows if r["fit_group"] == "matched"}))
    if not cells:
        return None
    nc = min(3, len(cells))
    nr = int(np.ceil(len(cells) / nc))
    fig, axes = plt.subplots(nr, nc, figsize=(3.0 * nc, 2.4 * nr + 0.6), squeeze=False, sharey=True,
                             gridspec_kw={"hspace": 0.4})
    g = np.random.default_rng(1)
    top = max(float(r["angle_deg"]) for r in rows if r["fit_group"] == "matched" and r["cell"] in cells)
    for k, cell in enumerate(cells):
        ax = axes[k // nc, k % nc]
        for i, est in enumerate(AN.ESTS):
            v = np.array([r["angle_deg"] for r in AN.select(rows, cell=cell, estimator=est, fit_group="matched")], float)
            if v.size == 0:
                continue
            ax.scatter(i + g.uniform(-0.12, 0.12, v.size), v, s=12, color=EST_COLOR[est], alpha=0.85, lw=0)
            ax.hlines(v.mean(), i - 0.28, i + 0.28, color=INK, lw=2.0)
        ax.set_xticks(range(4), AN.ESTS)
        ax.set_title(cell, loc="left", fontsize=7.5)
        if k % nc == 0:
            ax.set_ylabel("angle to θ* (deg)")
        ax.set_ylim(0, 1.08 * top)
    for k in range(len(cells), nr * nc):
        axes[k // nc, k % nc].axis("off")
    _suptitle(fig, "[exploratory] Reward-recovery angle by estimator (dots = seeds, bar = mean), matched β, c", label)
    return _save(fig, out / "recovery_angles.png")


# ----------------------------------------------------------------------------- likelihood profiles
def validation_truth(summary_path: Path | None) -> dict | None:
    """True (alpha*, b0*) of the validation profile cell as saved by experiments/profiles.py."""
    if summary_path is None or not Path(summary_path).exists():
        return None
    cell = json.loads(Path(summary_path).read_text()).get("cell") or {}
    if "alpha" not in cell or "b0" not in cell:
        return None
    return {"alpha": float(cell["alpha"]), "b0": float(cell["b0"])}


def fig_profiles(profile_dir: Path, out: Path, summary_path: Path | None = PROFILE_SUMMARY) -> Path | None:
    files = sorted(Path(profile_dir).glob("seed*_P*.npz")) if Path(profile_dir).exists() else []
    seeds = sorted({f.name.split("_")[0] for f in files})
    if not seeds:
        return None
    sd = seeds[0]
    arms = [(p, Path(profile_dir) / f"{sd}_P{p}.npz") for p in (0, 1)]
    arms = [(p, f) for p, f in arms if f.exists()]
    truth = validation_truth(summary_path)   # from the saved summary, not a code constant

    fig, axes = plt.subplots(2, len(arms), figsize=(4.2 * len(arms), 6.6), squeeze=False,
                             gridspec_kw={"hspace": 0.5})
    for j, (p, f) in enumerate(arms):
        z = np.load(f, allow_pickle=False)
        ax = axes[0, j]
        for est in AN.ESTS:
            k = f"gc_{est}_fine"
            if f"{k}_nll" in z.files:
                ax.plot(z[f"{k}_angles"], z[f"{k}_nll"] - float(z[f"{k}_fitnll"]), color=EST_COLOR[est], label=est)
                ax.axvline(float(z[f"{k}_phistar"]), color=EST_COLOR[est], lw=0.8, ls=":")
        ax.set_xlabel("angle along great circle θ̂ → θ* (deg)")
        ax.set_ylabel("NLL − NLL(θ̂) (nats, profiled)")
        ax.set_title(f"{sd}, probes={p}: reward profile (dotted = θ*)", loc="left")
        ax.legend(loc="upper center", ncol=4)
        ax = axes[1, j]
        dev = 2.0 * (z["grid_nll"] - np.nanmin(z["grid_nll"]))
        cs = ax.contour(z["alpha_grid"], z["b0_grid"], dev, levels=[1.0, 3.84, 5.99, 10.0, 25.0], colors=[SERIES[0]],
                        linewidths=1.2)
        ax.clabel(cs, fontsize=6, fmt="%g")
        ax.scatter([float(z["C_hat_alpha"])], [float(z["C_hat_b0"])], color=EST_COLOR["C"], s=30, zorder=3,
                   label="C fit")
        if truth is not None:
            ax.scatter([truth["alpha"]], [truth["b0"]], marker="x", color=INK, s=30, zorder=3,
                       label=f"truth (α*={truth['alpha']:g}, b0*={truth['b0']:g})")
        ax.set_xlabel("α")
        ax.set_ylabel("b0")
        ax.set_title(f"{sd}, probes={p}: C profile 2ΔNLL over (b0, α)", loc="left")
        ax.legend(loc="upper right", fontsize=6.5)
    _suptitle(fig, "Likelihood profiles with / without probes", "VALIDATION (correctly specified recency data, "
              "pilot seeds; experiments/profiles.py); not H2 evidence"
              + ("" if truth is not None else "; truth marker unavailable (no saved summary)"))
    return _save(fig, out / "likelihood_profiles.png")


# ----------------------------------------------------------------------------- H2 companions (sweep)
WARN = "#c2362f"   # truncated-panel frame / label


def h2_panel_flags(profiles: list[dict]) -> dict[tuple[str, str], dict]:
    """Per (cell pair, parameter) panel of h2_profiles.png: how many profiles reach a grid edge of
    that parameter that is an artificial grid TRUNCATION (alpha = 0.6) or a natural parameter
    BOUNDARY (alpha = 0, b0 = 0, b0 = 1), via ``analysis.profile_edge_flags`` (1-D 95% interval,
    joint 95% region or minimum on the edge), and how many profiles the nuisance check flags."""
    out: dict[tuple[str, str], dict] = {}
    for r in profiles:
        base = r["cell"][:-3]
        ef = AN.profile_edge_flags(r)
        nu = (r.get("optimisation_checks") or {}).get("nuisance") or {}
        for prm in ("alpha", "b0"):
            d = out.setdefault((base, prm), {"n": 0, "truncated": 0, "boundary": 0, "nuisance_flagged": 0})
            es = [e for e in ef["edges"] if e["param"] == prm and e["reached"]]
            d["n"] += 1
            d["truncated"] += int(any(e["kind"] == AN.EDGE_TRUNCATED for e in es))
            d["boundary"] += int(any(e["kind"] == AN.EDGE_BOUNDARY for e in es))
            d["nuisance_flagged"] += int(bool(nu.get("flag", False)))
    return out


def fig_h2_profiles(profiles: list[dict] | None, out: Path, label: str) -> Path | None:
    """1-D profile deviance (min over the other parameter) per seed, no-probe vs probe arm, for every
    profiled cell pair; truth markers from the saved records (recency cells only). Panels in which
    any profile's 95% set or minimum reaches the alpha = 0.6 grid edge get a red frame and a
    "TRUNCATED by grid k/N" label; parameter-boundary contacts (alpha = 0, b0 = 0/1) and
    nuisance-check flags are counted in the panel (``h2_panel_flags``)."""
    if not profiles:
        return None
    pairs = sorted({r["cell"][:-3] for r in profiles})
    flags = h2_panel_flags(profiles)
    n = len(pairs)
    fig, axes = plt.subplots(2, n, figsize=(2.35 * n + 0.6, 5.4), squeeze=False, sharey="row",
                             gridspec_kw={"hspace": 0.6, "wspace": 0.12})
    for j, base in enumerate(pairs):
        for i, (gk, pk, name, prm) in enumerate((("alpha_grid", "profile_alpha_dev", "α", "alpha"),
                                                 ("b0_grid", "profile_b0_dev", "b0", "b0"))):
            ax = axes[i, j]
            truth = None
            for r in sorted((r for r in profiles if r["cell"][:-3] == base), key=lambda r: (r["probes"], r["seed"])):
                ax.plot(r[gk], np.minimum(r[pk], 30.0), color=ARM_COLOR[bool(r["probes"])], lw=1.1, alpha=0.85)
                truth = r.get("truth") or truth
            ax.axhline(3.841458820694124, color=MUTED, lw=0.9, ls="--")
            ax.axhline(5.991464547107979, color=MUTED, lw=0.7, ls=(0, (1, 2)))
            if truth is not None:
                ax.axvline(truth["alpha" if name == "α" else "b0"], color=INK, lw=0.9, ls=":")
            ax.set_ylim(0, 30)
            ax.set_xlabel(name)
            fl = flags[(base, prm)]
            notes = []
            if fl["truncated"]:
                for sp in ax.spines.values():
                    sp.set_edgecolor(WARN)
                    sp.set_linewidth(1.6)
                notes.append((f"TRUNCATED by grid {fl['truncated']}/{fl['n']}", WARN))
            if fl["boundary"]:
                notes.append((f"at parameter boundary {fl['boundary']}/{fl['n']}", INK2))
            if fl["nuisance_flagged"] and i == 0:
                notes.append((f"θ-restart > 1e-3: {fl['nuisance_flagged']}/{fl['n']}", INK2))
            for k, (txt, col) in enumerate(notes):
                ax.text(0.97, 0.96 - 0.075 * k, txt, transform=ax.transAxes, ha="right", va="top", fontsize=5.6,
                        color=col)
            if i == 0:
                ax.set_title(base, loc="left", fontsize=6.5)
            if j == 0:
                ax.set_ylabel(f"2·ΔNLL profile over {name}")
    axes[0, 0].plot([], [], color=ARM_COLOR[False], label="no probes")
    axes[0, 0].plot([], [], color=ARM_COLOR[True], label="probes")
    axes[0, 0].legend(loc="center right", fontsize=6.5)
    _suptitle(fig, "[prespecified-estimation] H2 companion: C profile deviance (theta re-optimised), one line per "
                   "seed; dashed = 3.84, dotted = 5.99 (approximate chi-square thresholds, descriptive),\n"
                   "dotted vertical = truth (recency cells); red frame = some profile TRUNCATED by the grid", label)
    return _save(fig, out / "h2_profiles.png")


def fig_matched_prefix(an: dict, out: Path, label: str) -> Path | None:
    res = an["sections"].get("H2_matched_prefix", {}).get("result") or {}
    br = res.get("by_round") or []
    want = [c for c in _key_cells(sorted({r["cell"][:-1] + "0" for r in br})) if any(r["cell"] == c[:-1] + "1" for r in br)]
    cells = [c[:-1] + "1" for c in want][:4] or sorted({r["cell"] for r in br})[:4]
    if not cells:
        return None
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.0))
    for i, cell in enumerate(cells):
        rs = sorted([r for r in br if r["cell"] == cell], key=lambda r: r["probe_rank"])
        x = [r["probe_rank"] + 1 for r in rs]
        axes[0].plot(x, [r["common_rate_mean"] for r in rs], color=SERIES[i], marker="o", ms=4, label=cell)
        axes[1].plot(x, [r["mean_true_belief_mean"] for r in rs], color=SERIES[i], marker="o", ms=4, label=cell)
    axes[0].set_ylabel("rate on common prefix")
    axes[0].set_title("lines can coincide (shared probe states and supervisor uniforms)", loc="left", fontsize=7)
    axes[1].set_ylabel("true belief (mean)")
    for ax in axes:
        ax.set_xlabel("probe round (time order)")
        ax.set_xticks([1, 2, 3])
    axes[1].set_ylim(0, 1)
    axes[0].legend(fontsize=6.5, loc="upper right")
    _suptitle(fig, "[exploratory] Model-free H2 companion: interventions on identical probe states by probe round "
                   "(mean over seeds)", label)
    return _save(fig, out / "matched_prefix.png")


# ----------------------------------------------------------------------------- driver
def _sha(p: Path) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def make_all(an_path: Path, rows: list[dict], datasets: list[dict], out: Path,
             profile_dir: Path | None = PROFILE_DIR, inputs: Sequence[Path] = (), profiles: list[dict] | None = None,
             profile_summary: Path | None = PROFILE_SUMMARY) -> dict:
    """Render every figure into a temp sibling of ``out`` and swap it in (sweeps.staged_dir)."""
    style()
    an = json.loads(Path(an_path).read_text())
    label = an.get("label", "")
    made: dict[str, list[str]] = defaultdict(list)
    skipped = []
    out = Path(out)
    with S.staged_dir(out, "figures_manifest.json") as tmp:
        for name, fn in (("paired_differences", lambda: fig_paired_differences(an, tmp, label)),
                         ("mismatch", lambda: fig_mismatch(an, tmp, label)),
                         ("belief_paths", lambda: fig_belief_paths(rows, datasets, tmp, label)),
                         ("intervention_by_round", lambda: fig_intervention_by_round(an, tmp, label)),
                         ("recovery_angles", lambda: fig_recovery_angles(rows, tmp, label)),
                         ("h2_profiles", lambda: fig_h2_profiles(profiles, tmp, label)),
                         ("matched_prefix", lambda: fig_matched_prefix(an, tmp, label)),
                         ("assisted_vs_autonomous", lambda: fig_assisted_vs_autonomous(an, tmp, label)),
                         ("likelihood_profiles", lambda: fig_profiles(profile_dir, tmp, profile_summary)
                          if profile_dir else None)):
            r = fn()
            rs = r if isinstance(r, list) else ([r] if r else [])
            if rs:
                made[name] += [str(out / Path(p).name) for p in rs]
            else:
                skipped.append(name)
        man = {"label": label, "figures": dict(made), "skipped_missing_inputs": skipped,
               "inputs": {str(p): _sha(p) for p in [Path(an_path), *inputs] if Path(p).exists()},
               "profile_dir": str(profile_dir) if profile_dir else None,
               "profile_summary": str(profile_summary) if profile_summary else None,
               "manifest": X.manifest(" ".join([sys.executable, *sys.argv]))}
        S.atomic_write_json(man, tmp / "figures_manifest.json")
    return man


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--analysis", type=Path, required=True, help="directory with analysis.json")
    ap.add_argument("--main-sweep", type=Path, required=True)
    ap.add_argument("--mismatch-sweep", type=Path, default=None,
                    help="mismatch sweep config (verified like the analysis; its data come from analysis.json)")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--root", type=Path, default=None)
    ap.add_argument("--no-profiles", action="store_true", help="the analysis was run with --no-profiles")
    ap.add_argument("--profile-dir", type=Path, default=PROFILE_DIR)
    ap.add_argument("--profile-summary", type=Path, default=PROFILE_SUMMARY)
    a = ap.parse_args(argv)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import analyze as AZ   # same verification as the analysis

    try:
        inp = AZ.load_inputs(a.main_sweep, a.mismatch_sweep, a.root, profiles=not a.no_profiles)
        an_file = a.analysis / "analysis.json"
        if not an_file.exists():
            raise S.ProvenanceError(f"{an_file} is missing; run experiments/analyze.py first")
        recorded = json.loads(an_file.read_text()).get("inputs", {}).get("files_sha256")
        if recorded != inp["files"]:
            diff = sorted(k for k in set(recorded or {}) | set(inp["files"])
                          if (recorded or {}).get(k) != inp["files"].get(k))
            raise S.ProvenanceError(f"{an_file} was not made from the current verified results (differing inputs: "
                                    f"{diff[:6]}); rerun experiments/analyze.py with the same configs")
    except (S.ProvenanceError, PermissionError, ValueError) as e:
        print(f"REFUSED: {e}", file=sys.stderr)
        return 2
    sw = inp["main_sweep"]
    root = Path(a.root or X.DEFAULT_ROOT)
    try:
        man = make_all(an_file, inp["main"]["rows"], inp["main"]["datasets"], a.out, a.profile_dir,
                       [root / sw.out / "rows.json", root / sw.out / "datasets.json"],
                       profiles=inp["profiles"]["records"] if inp["profiles"] else None,
                       profile_summary=a.profile_summary)
    except PermissionError as e:
        print(f"REFUSED: {e}", file=sys.stderr)
        return 2
    for k, v in man["figures"].items():
        print(f"{k}: {', '.join(Path(p).name for p in v)}")
    if man["skipped_missing_inputs"]:
        print(f"skipped (inputs missing): {man['skipped_missing_inputs']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
