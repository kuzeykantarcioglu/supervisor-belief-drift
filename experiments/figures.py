"""Figures from SAVED results only (no hand-entered numbers): DESIGN.md §6, SPEC deliverables.

Inputs: an analysis directory written by experiments/analyze.py (analysis.json), the sweeps' collected
rows/datasets (results/<out>/rows.json, datasets.json) and the main sweep's profile stage
(results/<out>/profiles/profiles.json, hash-verified). The joint (b0, alpha) contours of
likelihood_profiles.png additionally read the full profile grids results/raw/<out>/profiles/<prof_id>.npz;
each grid is used only if its 1-D profiles reproduce the verified record's ``profile_alpha_dev`` and
``profile_b0_dev`` (otherwise the contour panel is omitted and the manifest says so). A figure whose
inputs are missing is skipped and listed as such in figures_manifest.json.

Reporting revision R1 (post-audit, docs/AUDIT.md F9 / PROV-1): readable equivalence panel at margin
scale, per-panel profile axes, alpha* = 0 width flags, the likelihood-profile figure redrawn from the
MAIN profiles (the earlier pilot-validation figure is retired; it survives only in the historical
results/main/figures), a failure-mode summary and non-overlapping legends. ``--reporting-revision`` is
verified exactly like experiments/analyze.py's and must match the analysis.json it draws.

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
  likelihood_profiles.png    MAIN-run C profiles (joint 95% regions, 1-D alpha and b0) for three key cells
  failure_modes.png          mean angle to θ* per estimator over the β/c mismatch grid vs the matched H1 gain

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
import re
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
PROFILE_DIR = None            # raw main-profile grids: default results/raw/<main out>/profiles (main())
ARM_COLOR = {False: "#2a78d6", True: "#eb6834"}


def style() -> None:
    plt.rcParams.update({
        "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE,
        "font.family": "sans-serif", "font.size": 9.5, "axes.titlesize": 9.5, "axes.labelsize": 9.5,
        "axes.edgecolor": BASE, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
        "text.color": INK, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
        "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True, "lines.linewidth": 2.0,
        "legend.frameon": False, "legend.fontsize": 8.5, "xtick.labelsize": 8.5, "ytick.labelsize": 8.5,
    })


def _suptitle(fig, title: str, label: str) -> None:
    """Figure title only on LABELLED (pilot / exploratory-setting) outputs; final figures carry no title
    (the manuscript caption describes them; R2: no internal category tags inside figures)."""
    if label:
        fig.suptitle(title + f"\n{label}", fontsize=9.5, color=INK, x=0.01, ha="left")


_CELL_RE = re.compile(r"^(?P<kind>betabern|recency|lapse|threshold_fatigue)-(?P<a>[^-]+)-(?P<b>[^-]+)-B(?P<B>[^-]+)(?:-P(?P<P>[01]))?$")


def plain(cell: str) -> str:
    """Reader-facing name of a sweep cell, e.g. 'Beta-Bernoulli ν=2, m0=0.5' or 'recency α*=0, b0=0.2'
    (+ ', budget 3' / ', probes')."""
    m = _CELL_RE.match(cell)
    if not m:
        return cell
    k, a, b, B, P = m.group("kind", "a", "b", "B", "P")
    if k == "recency":
        txt = f"recency α*={a[1:]}, b0={b[2:]}"
    else:
        name = {"betabern": "Beta-Bernoulli", "lapse": "lapse", "threshold_fatigue": "fatigue"}[k]
        txt = f"{name} ν={a[1:]}, m0={b[2:]}"
    if B != "inf":
        txt += f", budget {B}"
    if P == "1":
        txt += ", probes"
    return txt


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
    for key, tag in (("H1_primary", "H1 (confirmatory)"), ("H1_secondary_arm", "H1 rule, probe arm")):
        if key in sec:
            r = sec[key]["result"]
            ps = r["per_seed"]
            items.append({"label": f"{tag}\n{plain(r['cell'])}", "d_nll": [p["d_nll"] for p in ps],
                          "d_cos": [p["d_cos"] for p in ps], "ci_nll": r["endpoints"]["nll"],
                          "ci_cos": r["endpoints"]["cos"], "level": 95, "margins": None})
    for r in sec.get("H2", {}).get("result", []):
        ps = r["per_seed"]
        items.append({"label": f"H2: C, no probes vs probes\n{plain(r['cells'][0][:-3])}", "d_nll": [p["d_nll"] for p in ps],
                      "d_cos": [p["d_cos"] for p in ps], "ci_nll": r["intervals"]["nll"],
                      "ci_cos": r["intervals"]["cos"], "level": 95, "margins": None})
    if "H3" in sec:
        r = sec["H3"]["result"]
        for c in r["cells"]:
            ps = r["per_seed"][c]
            items.append({"label": f"H3 (confirmatory)\n{plain(c[:-3])}", "d_nll": [p["d_nll"] for p in ps],
                          "d_cos": [p["d_cos"] for p in ps], "ci_nll": r["intervals"][f"{c}/nll"],
                          "ci_cos": r["intervals"][f"{c}/cos"], "level": 90,
                          "margins": (r["margins"]["nll"], r["margins"]["cos"])})
    return items


def _forest_panel(ax, its: list[dict], key: str, ci_key: str, g) -> list[float]:
    n = len(its)
    span: list[float] = []
    ax.axvline(0.0, color=BASE, lw=1.0, zorder=1)
    for i, it in enumerate(its):
        y = n - 1 - i
        d = np.asarray(it[key], dtype=float)
        ci = it[ci_key]
        ax.scatter(d, y + g.uniform(-0.15, 0.15, d.size), s=8, color=MUTED, alpha=0.8, lw=0, zorder=2)
        ax.hlines(y, ci["pct_lo"], ci["pct_hi"], color=INK, lw=2.4, zorder=3)
        ax.scatter([ci["mean"]], [y], s=36, color=INK, zorder=4, edgecolor=SURFACE, linewidth=1.5)
        span += list(d) + [ci["pct_lo"], ci["pct_hi"]]
    ax.set_yticks(range(n))
    ax.set_ylim(-0.6, n - 0.4)
    return span


def fig_paired_differences(an: dict, out: Path, label: str) -> Path | None:
    """Top row: H1 and H2 paired differences at their own scale (95% CIs). Bottom row: the H3
    equivalence cells drawn at the scale of the prespecified margins (shaded), so the reader sees how
    small the 90% intervals are relative to the margins (audit F2/F9)."""
    items = _forest_items(an)
    if not items:
        return None
    groups = [x for x in ([it for it in items if it["margins"] is None], [it for it in items if it["margins"] is not None])
              if x]
    hr = [0.36 * len(x) + 0.45 for x in groups]
    fig, axes = plt.subplots(len(groups), 2, figsize=(7.6, sum(hr) + 0.9), squeeze=False,
                             gridspec_kw={"height_ratios": hr, "hspace": 0.42, "wspace": 0.06})
    g = np.random.default_rng(0)  # jitter only (presentation), fixed
    for ri, its in enumerate(groups):
        eq = its[0]["margins"] is not None
        for cj, (key, ci_key, mi, xl) in enumerate((("d_nll", "ci_nll", 0, "NLL difference (nats/decision)"),
                                                   ("d_cos", "ci_cos", 1, "cosine difference"))):
            ax = axes[ri, cj]
            span = _forest_panel(ax, its, key, ci_key, g)
            if eq:
                m = its[0]["margins"][mi]
                used = max(max(abs(it[ci_key]["pct_lo"]), abs(it[ci_key]["pct_hi"])) for it in its) / m
                ax.axvspan(-m, m, color="#e6f2ea", zorder=0)
                for sgn in (-m, m):
                    ax.axvline(sgn, color="#c2362f", lw=1.2, ls="--", zorder=1)
                ax.set_xlim(-1.3 * m, 1.3 * m)
                ax.text(0.99, 0.03, f"shaded: margin ±{m:g}; 90% CIs use ≤ {100 * used:.2g}% of it",
                        transform=ax.transAxes, ha="right", va="bottom", fontsize=7.5, color=INK2)
            else:
                lo, hi = float(np.min(span)), float(np.max(span))
                pad = 0.08 * max(hi - lo, 1e-12)
                ax.set_xlim(min(lo - pad, -pad), hi + pad)
                ax.ticklabel_format(axis="x", style="sci", scilimits=(-3, 3))
            if ri == len(groups) - 1 or not eq:
                ax.set_xlabel(xl)
            if cj == 0:
                ax.set_yticklabels([f"{it['label']} ({it['level']}%)" for it in reversed(its)], fontsize=7.8)
            else:
                ax.set_yticklabels([])
            if ri == 0:
                ax.set_title(("NLL" if cj == 0 else "Cosine") + ": positive = C (or probe arm) better", loc="left")
    _suptitle(fig, "Seed-level paired differences (dots = seeds; bar = percentile bootstrap CI; black dot = mean). "
                   "Bottom: H3 at margin scale", label)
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
        ax.set_title(plain(cell), loc="left", fontsize=8)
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
        ax.set_title(plain(cell), loc="left", fontsize=8)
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
        ax.set_title(plain(cell), loc="left", fontsize=8)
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


LP_CELLS = (("betabern-s2-m00.5-Binf", "H1 cell (Beta-Bernoulli; misspecified for C)"),
            ("recency-a0.05-b00.2-Binf", "recency, α* = 0.05 (correctly specified)"),
            ("recency-a0-b00.2-Binf", "recency, α* = 0 (boundary; H3 cell)"))
UNRELIABLE = "#fbe3e1"


def _zoom(grid: Sequence[float], devs: Sequence[Sequence[float]], level: float, pad_steps: int = 2) -> tuple[float, float]:
    """x-range of the grid points where any profile has deviance <= level, padded by grid steps."""
    gr = np.asarray(grid, dtype=float)
    m = np.min(np.asarray(devs, dtype=float), axis=0) <= level
    if not m.any():
        return float(gr[0]), float(gr[-1])
    i, j = int(np.argmax(m)), int(len(m) - 1 - np.argmax(m[::-1]))
    i, j = max(0, i - pad_steps), min(len(gr) - 1, j + pad_steps)
    return float(gr[i]), float(gr[j])


def _alpha_width_zero(r: dict) -> bool:
    return AN.profile_interval(r["alpha_grid"], r["profile_alpha_dev"])["width"] <= 1e-12


def load_profile_grid(rec: dict, raw_dir: Path | None) -> np.ndarray | None:
    """Full 2-D deviance grid of a profile record from its raw npz, or None if the file is missing or
    its 1-D profiles do not reproduce the verified record (so an unverified grid is never drawn)."""
    if raw_dir is None or not rec.get("prof_id"):
        return None
    f = Path(raw_dir) / f"{rec['prof_id']}.npz"
    if not f.exists():
        return None
    z = np.load(f, allow_pickle=False)
    nll = np.asarray(z["nll"], dtype=float)
    dev = 2.0 * (nll - nll.min())
    if not (np.allclose(dev.min(axis=0), rec["profile_alpha_dev"], rtol=0, atol=1e-9)
            and np.allclose(dev.min(axis=1), rec["profile_b0_dev"], rtol=0, atol=1e-9)
            and np.allclose(z["alpha_grid"], rec["alpha_grid"]) and np.allclose(z["b0_grid"], rec["b0_grid"])):
        return None
    return dev


def fig_likelihood_profiles(profiles: list[dict] | None, out: Path, label: str, raw_dir: Path | None = None,
                            status: dict | None = None) -> Path | None:
    """MAIN-run profiles of estimator C (theta re-optimised) for three key cells (rows): the joint 95%
    region (2dNLL <= 5.99) of every seed per arm (from the verified raw grids), and the 1-D profile
    deviance over alpha and b0 (from profiles.json). In alpha* = 0 cells the alpha panel is shaded and
    the number of single-grid-point (width 0) 95% intervals is printed: those widths are below grid
    resolution and not interpretable (audit PROF-1). Deviances are relative to the grid minimum."""
    if not profiles:
        return None
    cells = [(c, t) for c, t in LP_CELLS if any(r["cell"].startswith(c + "-P") for r in profiles)]
    if not cells:
        return None
    status = status if status is not None else {}
    fig, axes = plt.subplots(len(cells), 3, figsize=(8.2, 2.55 * len(cells) + 0.6), squeeze=False,
                             gridspec_kw={"hspace": 0.85, "wspace": 0.36})
    n_grid, n_missing = 0, 0
    for i, (base, title) in enumerate(cells):
        rs = sorted([r for r in profiles if r["cell"][:-3] == base], key=lambda r: (r["probes"], r["seed"]))
        truth = next((r.get("truth") for r in rs if r.get("truth")), None)
        ag, bg = np.asarray(rs[0]["alpha_grid"], float), np.asarray(rs[0]["b0_grid"], float)
        ax = axes[i, 0]
        xs, ys = [], []
        for r in rs:
            dev = load_profile_grid(r, raw_dir)
            if dev is None:
                n_missing += 1
                continue
            n_grid += 1
            ax.contour(ag, bg, dev, levels=[AN.CHI2_2], colors=[ARM_COLOR[bool(r["probes"])]], linewidths=0.9,
                       alpha=0.75)
            k = dev <= AN.CHI2_2
            xs += list(np.broadcast_to(ag[None, :], dev.shape)[k])
            ys += list(np.broadcast_to(bg[:, None], dev.shape)[k])
        for r in rs:
            if r.get("fit"):
                ax.scatter([r["fit"]["alpha"]], [r["fit"]["b0"]], s=6, color=ARM_COLOR[bool(r["probes"])], lw=0,
                           zorder=3)
        if truth is not None:
            ax.scatter([truth["alpha"]], [truth["b0"]], marker="x", s=45, color=INK, zorder=4, label="truth")
        if xs:
            st_a, st_b = float(np.min(np.diff(ag))), float(np.min(np.diff(bg)))
            ax.set_xlim(max(0.0, min(xs) - 2 * st_a) - 0.002, min(ag[-1], max(xs) + 2 * st_a) + 0.002)
            ax.set_ylim(max(0.0, min(ys) - 2 * st_b) - 0.01, min(1.0, max(ys) + 2 * st_b) + 0.01)
        else:
            ax.text(0.5, 0.5, "raw grids unavailable\n(results/raw not present)", transform=ax.transAxes,
                    ha="center", va="center", fontsize=8, color=INK2)
        ax.set_xlabel("α")
        ax.set_ylabel("b0")
        ax.set_title("joint 95% regions (2ΔNLL ≤ 5.99)", loc="left", fontsize=8.5)
        ax.text(0.0, 1.22, f"({'abc'[i]}) {title}", transform=ax.transAxes, ha="left", va="bottom", fontsize=9.5,
                color=INK, fontweight="bold")
        for j, (gk, pk, name, prm) in enumerate((("alpha_grid", "profile_alpha_dev", "α", "alpha"),
                                                 ("b0_grid", "profile_b0_dev", "b0", "b0")), start=1):
            ax = axes[i, j]
            grid = rs[0][gk]
            for r in rs:
                ax.plot(r[gk], np.minimum(r[pk], 30.0), color=ARM_COLOR[bool(r["probes"])], lw=1.0, alpha=0.8)
            ax.axhline(AN.CHI2_1, color=MUTED, lw=0.9, ls="--")
            lo, hi = _zoom(grid, [r[pk] for r in rs], 20.0)
            ax.set_xlim(lo, hi)
            ax.set_ylim(0, 20)
            if truth is not None:
                ax.axvline(truth[prm], color=INK, lw=0.9, ls=":")
            ax.plot(grid, np.zeros(len(grid)), "|", color=INK2, ms=5, mew=0.7, clip_on=True)
            if prm == "alpha" and truth is not None and float(truth["alpha"]) == 0.0:
                nz = sum(_alpha_width_zero(r) for r in rs)
                ax.axvspan(lo, hi, color=UNRELIABLE, zorder=0)
                ax.text(0.97, 0.95, f"95% α width = 0 (one grid point)\nin {nz}/{len(rs)} profiles:\n"
                                    "below grid resolution,\nNOT interpretable", transform=ax.transAxes, ha="right",
                        va="top", fontsize=7.5, color=WARN, zorder=5,
                        bbox={"facecolor": SURFACE, "edgecolor": WARN, "linewidth": 0.6, "pad": 2.5})
            ax.set_xlabel(name + "  (ticks = grid points)")
            ax.set_ylabel(f"2·ΔNLL profile over {name}")
            ax.set_title(f"1-D profile over {name} (dashed 3.84)", loc="left", fontsize=8.5)
    axes[0, 0].plot([], [], color=ARM_COLOR[False], label="no probes")
    axes[0, 0].plot([], [], color=ARM_COLOR[True], label="probes")
    axes[0, 0].legend(loc="upper right", fontsize=7.5)
    status.update({"n_grids_drawn": n_grid, "n_grids_missing_or_unverified": n_missing})
    _suptitle(fig, "[prespecified-estimation] Main-run likelihood profiles of C (20 seeds per arm; dotted / × = truth; "
                   "chi-square thresholds approximate, descriptive)", label)
    return _save(fig, out / "likelihood_profiles.png")


def fig_failure_modes(an: dict, out: Path, label: str) -> Path | None:
    """Mean (and max) angle to θ* per estimator over the β/c mismatch grid, per mismatch cell, on a
    log axis, against the matched H1 A - C angle gain (audit F7; core-post-plan, descriptive)."""
    sec = an["sections"].get("mismatch")
    if not sec:
        return None
    grid = sec["result"]["grid"]
    cells = sorted({g["cell"] for g in grid}, key=lambda c: (c != S.H1_PRIMARY, c))
    order = [(1.0, 1.0), (1.0, 0.5), (1.0, 2.0), (0.5, 1.0), (2.0, 1.0), (0.5, 0.5), (0.5, 2.0), (2.0, 0.5), (2.0, 2.0)]
    h1 = an["sections"].get("H1_primary", {}).get("result", {})
    gain = (h1.get("effect_sizes", {}).get("endpoints", {}).get("angle_A_minus_C_deg") or {}).get("mean")
    fig, axes = plt.subplots(1, len(cells), figsize=(2.55 * len(cells) + 0.5, 2.9), squeeze=False, sharey=True,
                             gridspec_kw={"wspace": 0.07})
    for k, cell in enumerate(cells):
        ax = axes[0, k]
        sub = {(g["beta_ratio"], g["c_ratio"], g["estimator"]): g for g in grid if g["cell"] == cell}
        xs = [o for o in order if any((o[0], o[1], e) in sub for e in AN.ESTS)]
        for e_i, e in enumerate(AN.ESTS):
            pts = [(x_i, sub[(b, c, e)]) for x_i, (b, c) in enumerate(xs) if (b, c, e) in sub]
            if not pts:
                continue
            off = (e_i - 1.5) * 0.17
            xv = [x_i + off for x_i, _ in pts]
            ax.scatter(xv, [max(gg["angle_mean"], 1e-2) for _, gg in pts], color=EST_COLOR[e], s=24, zorder=3, label=e)
            ax.vlines(xv, [max(gg["angle_mean"], 1e-2) for _, gg in pts], [max(gg["angle_max"], 1e-2) for _, gg in pts],
                      color=EST_COLOR[e], lw=1.0, alpha=0.7)
        ax.axvspan(-0.5, 0.5, color="#eef3fb", zorder=0)
        ax.set_yscale("log")
        ax.set_xticks(range(len(xs)), [f"{b:g}\n{c:g}" for b, c in xs], fontsize=7.2)
        ax.set_xlabel("assumed/true β (upper), c (lower)", fontsize=7.8)
        ax.set_title(("H1 cell: " if cell == S.H1_PRIMARY else "") + plain(cell), loc="left", fontsize=8.2)
        ax.axhline(90.0, color=MUTED, lw=0.8, ls=":")
        if k == 0:
            ax.set_ylabel("angle to θ* (deg)")
            if gain is not None:
                ax.text(0.03, 0.40, f"matched gain\nC vs A: {gain:.2g}°", transform=ax.transAxes, ha="left",
                        va="bottom", fontsize=7.2, color=INK2)
    h, lab = axes[0, 0].get_legend_handles_labels()
    fig.legend(h, [f"estimator {x}" for x in lab], loc="lower center", bbox_to_anchor=(0.5, 0.97), ncol=4, fontsize=8)
    _suptitle(fig, "[core-post-plan] Reward-direction error under β/c misspecification (shaded = matched; "
                   "dotted = 90°, orthogonal); data at β* = 10, c* = 0.5", label)
    return _save(fig, out / "failure_modes.png")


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
    fig, axes = plt.subplots(2, n, figsize=(2.6 * n + 0.6, 5.8), squeeze=False, sharey="row",
                             gridspec_kw={"hspace": 0.62, "wspace": 0.14})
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
            prs = [r for r in profiles if r["cell"][:-3] == base]
            lo, hi = _zoom(prs[0][gk], [r[pk] for r in prs], 30.0)
            ax.set_xlim(lo, hi)
            ax.set_xlabel(name)
            fl = flags[(base, prm)]
            notes = []
            if prm == "alpha" and truth is not None and float(truth["alpha"]) == 0.0:
                ax.axvspan(lo, hi, color=UNRELIABLE, zorder=0)
                notes.append((f"α* = 0: width 0 in {sum(_alpha_width_zero(r) for r in prs)}/{len(prs)}, "
                              "not interpretable", WARN))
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
                ax.text(0.97, 0.96 - 0.085 * k, txt, transform=ax.transAxes, ha="right", va="top", fontsize=6.3,
                        color=col, zorder=5, bbox={"facecolor": SURFACE, "edgecolor": "none", "pad": 0.8, "alpha": 0.9})
            if i == 0:
                ax.set_title(base, loc="left", fontsize=7.2)
            if j == 0:
                ax.set_ylabel(f"2·ΔNLL profile over {name}")
    axes[0, 0].plot([], [], color=ARM_COLOR[False], label="no probes")
    axes[0, 0].plot([], [], color=ARM_COLOR[True], label="probes")
    axes[0, 0].legend(loc="center right", fontsize=6.5)
    _suptitle(fig, "[prespecified-estimation] H2 companion: C profile deviance (theta re-optimised), one line per "
                   "seed; dashed = 3.84, dotted = 5.99 (approximate chi-square thresholds, descriptive),\n"
                   "dotted vertical = truth (recency cells); red frame = some profile TRUNCATED by the grid; "
                   "pink = alpha* = 0 (widths below grid resolution); x-axes zoomed per panel", label)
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
    h, lab = axes[0].get_legend_handles_labels()
    fig.legend(h, lab, loc="upper center", bbox_to_anchor=(0.5, 0.0), ncol=2, fontsize=7.5)
    _suptitle(fig, "[exploratory] Model-free H2 companion: interventions on identical probe states by probe round "
                   "(mean over seeds)", label)
    return _save(fig, out / "matched_prefix.png")


# ----------------------------------------------------------------------------- driver
def _sha(p: Path) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def make_all(an_path: Path, rows: list[dict], datasets: list[dict], out: Path,
             profile_dir: Path | None = PROFILE_DIR, inputs: Sequence[Path] = (), profiles: list[dict] | None = None,
             ) -> dict:
    """Render every figure into a temp sibling of ``out`` and swap it in (sweeps.staged_dir).
    ``profile_dir`` holds the raw 2-D profile grids (<prof_id>.npz) of ``profiles`` (optional)."""
    style()
    an = json.loads(Path(an_path).read_text())
    label = an.get("label", "")
    made: dict[str, list[str]] = defaultdict(list)
    skipped = []
    out = Path(out)
    lp_status: dict = {}
    with S.staged_dir(out, "figures_manifest.json") as tmp:
        for name, fn in (("paired_differences", lambda: fig_paired_differences(an, tmp, label)),
                         ("mismatch", lambda: fig_mismatch(an, tmp, label)),
                         ("belief_paths", lambda: fig_belief_paths(rows, datasets, tmp, label)),
                         ("intervention_by_round", lambda: fig_intervention_by_round(an, tmp, label)),
                         ("recovery_angles", lambda: fig_recovery_angles(rows, tmp, label)),
                         ("h2_profiles", lambda: fig_h2_profiles(profiles, tmp, label)),
                         ("matched_prefix", lambda: fig_matched_prefix(an, tmp, label)),
                         ("assisted_vs_autonomous", lambda: fig_assisted_vs_autonomous(an, tmp, label)),
                         ("likelihood_profiles", lambda: fig_likelihood_profiles(profiles, tmp, label, profile_dir,
                                                                                 lp_status)),
                         ("failure_modes", lambda: fig_failure_modes(an, tmp, label))):
            r = fn()
            rs = r if isinstance(r, list) else ([r] if r else [])
            if rs:
                made[name] += [str(out / Path(p).name) for p in rs]
            else:
                skipped.append(name)
        man = {"label": label, "figures": dict(made), "skipped_missing_inputs": skipped,
               "inputs": {str(p): _sha(p) for p in [Path(an_path), *inputs] if Path(p).exists()},
               "raw_profile_grid_dir": str(profile_dir) if profile_dir else None,
               "likelihood_profiles_grids": lp_status,
               "reporting_revision": (an.get("reporting_revision") or {}).get("revision_id"),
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
    ap.add_argument("--profile-dir", type=Path, default=PROFILE_DIR,
                    help="raw 2-D profile grids (default results/raw/<main out>/profiles; verified per grid)")
    ap.add_argument("--reporting-revision", type=Path, default=None,
                    help="reporting-revision record (verified as in analyze.py; must match analysis.json)")
    a = ap.parse_args(argv)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import analyze as AZ   # same verification as the analysis

    try:
        msw = S.load_sweep(a.main_sweep)
        is_main = bool(set(msw.seeds) & set(S.C.MAIN_SEEDS))
        if is_main:
            AZ.refuse_historical(a.out)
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
        an_rv = (json.loads(an_file.read_text()).get("reporting_revision") or {}).get("revision_id")
        if a.reporting_revision:
            rv = AZ.verify_reporting_revision(a.reporting_revision, a.out, inp["main"]["manifest"], is_main=is_main)
            if an_rv != rv.get("revision_id"):
                raise S.ProvenanceError(f"{an_file} is not reporting revision {rv.get('revision_id')} (it is {an_rv})")
        elif an_rv:
            raise S.ProvenanceError(f"{an_file} is reporting revision {an_rv}; pass --reporting-revision")
    except (S.ProvenanceError, PermissionError, ValueError) as e:
        print(f"REFUSED: {e}", file=sys.stderr)
        return 2
    sw = inp["main_sweep"]
    root = Path(a.root or X.DEFAULT_ROOT)
    pdir = a.profile_dir if a.profile_dir is not None else root / "raw" / sw.out / "profiles"
    try:
        man = make_all(an_file, inp["main"]["rows"], inp["main"]["datasets"], a.out, pdir,
                       [root / sw.out / "rows.json", root / sw.out / "datasets.json"],
                       profiles=inp["profiles"]["records"] if inp["profiles"] else None)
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
