"""Likelihood profiles and observed Fisher information with vs without probes (DESIGN §6.2, SPEC
'likelihood profiles with/without probes'). Pilot seeds only; correctly specified recency data;
validation / H2 companion diagnostics, NOT H2 evidence.

Cell: recency alpha* = 0.05, b0* = 0.2, unlimited budget, matched beta = 10, c = 0.5.

  profiles (pilot seeds 1000, 1001; both probe arms)
    * profile NLL of C over a (b0, alpha) grid, theta re-optimised at every grid point from the
      fitted theta_hat (diagnostics.profile_nll; unpenalised NLL reported);
      derived: 2*dNLL, 1-D grid profiles (min over the other axis), approximate 95% intervals
      (2*dNLL <= 3.84) and the 95% joint region (2*dNLL <= 5.99) area;
    * NLL of A, B, C, D along the great circle through theta_hat and theta*
      (diagnostics.profile_theta_great_circle with direction = theta*, re-optimising belief
      parameters / gamma at each angle). theta* fixes the plotting plane only;
    * likelihood-ratio check at the truth: 2*(NLL(theta*, b0*, alpha*) - NLL(hat)) for C and
      2*(NLL(theta*) - NLL(hat)) for D (evaluation only).
  fisher (all 10 pilot seeds; both arms)
    * observed information of the unpenalised NLL (frozen argmax piece) at the fit and at the true
      parameters for C (and at the fit for A, D): standard errors of theta (deg), b0, alpha and the
      efficient information eigenvalues for (b0, alpha) after profiling theta. Paired by seed.

Outputs:  results/pilot/validation/profiles/{profiles_summary.json, fisher_summary.json, fisher_seeds.csv,
          tables.txt, manifest.json, *.png};  arrays in results/raw/pilot/validation/profiles/*.npz.

Run:  .venv/bin/python experiments/profiles.py --workers 10
"""
from __future__ import annotations

import os

for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
           "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_k, "1")

import argparse  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

from supervisor_belief_drift import config as C  # noqa: E402
from supervisor_belief_drift import diagnostics as dg  # noqa: E402
from supervisor_belief_drift import experiment as X  # noqa: E402
from supervisor_belief_drift import likelihood as L  # noqa: E402
from supervisor_belief_drift import metrics as M  # noqa: E402
from supervisor_belief_drift.simulate import simulate  # noqa: E402

OUT = "pilot/validation/profiles"
ALPHA_STAR, B0_STAR = 0.05, 0.2
PROFILE_SEEDS: tuple[int, ...] = (1000, 1001)
ARMS: tuple[bool, ...] = (False, True)
B0_GRID = np.linspace(0.0, 1.0, 41)
ALPHA_GRID = np.linspace(0.0, 0.2, 41)
GC_FINE = np.linspace(-15.0, 15.0, 121)
GC_WIDE = np.linspace(-180.0, 180.0, 73)
CHI2_1, CHI2_2 = 3.841458820694124, 5.991464547107979   # 95% quantiles, 1 and 2 dof
EST_CFG = C.EstimatorConfig()
BLUE, ORANGE, INK, MUTED = "#2a78d6", "#eb6834", "#0b0b0b", "#52514e"   # dataviz reference palette


def unit(seed: int, probes: bool) -> C.UnitConfig:
    if seed not in C.PILOT_SEEDS:
        raise PermissionError("pilot seeds only")
    sup = C.SupervisorConfig(kind="recency", b0=B0_STAR, alpha=ALPHA_STAR, budget=None)
    return C.UnitConfig(supervisor=sup, protocol=C.ProtocolConfig(probes=probes), seed=seed)


def se_from_info(H: np.ndarray, names: list[str]) -> dict:
    """Standard errors from an information matrix in (theta_t1, theta_t2, belief...) coordinates."""
    ev = np.linalg.eigvalsh(H)
    out = {"min_eig": float(ev[0]), "eigvals": ev.tolist(), "theta_se_deg": float("nan")}
    for k in ("b", "b0", "alpha"):
        if k in names:
            out[f"se_{k}"] = float("nan")
    if ev[0] > 0:
        Hi = np.linalg.inv(H)
        out["theta_se_deg"] = float(np.degrees(np.sqrt(Hi[0, 0] + Hi[1, 1])))
        for k in ("b", "b0", "alpha"):
            if k in names:
                out[f"se_{k}"] = float(np.sqrt(Hi[names.index(k), names.index(k)]))
    return out


def fisher_block(fisher: dict) -> dict:
    out = se_from_info(np.asarray(fisher["matrix"]), list(fisher["names"]))
    if fisher.get("belief_efficient") is not None:
        eff = np.asarray(fisher["belief_efficient"])
        out["belief_eff_eigvals"] = np.linalg.eigvalsh(0.5 * (eff + eff.T)).tolist()
        out["belief_eff_det"] = float(np.linalg.det(eff))
    return out


def true_x(theta_star: np.ndarray) -> np.ndarray:
    return np.r_[theta_star, B0_STAR, ALPHA_STAR]


# ----------------------------------------------------------------------------- fisher on 10 seeds
def fisher_task(args: tuple[int, bool]) -> dict:
    seed, probes = args
    u = unit(seed, probes)
    sim = simulate(u)
    fits, _ = X.fit_estimators(sim, EST_CFG, ("A", "C", "D"), u.supervisor.beta, u.supervisor.c)
    ts = np.asarray(sim.truth.theta_star)
    P = L.prepare(sim.train)
    specC = L.spec_from_config("C", u.supervisor.beta, u.supervisor.c, EST_CFG, tau=0.0)
    row = {"seed": seed, "probes": probes, "n_eligible": P.n,
           "n_probe_decisions": int(np.sum(sim.train.features.is_probe & sim.train.features.eligible))}
    for est, f in fits.items():
        fb = fisher_block(f.diagnostics["fisher"])
        row.update({f"{est}_{k}": v for k, v in fb.items() if k != "eigvals"})
        row[f"{est}_angle_deg"] = M.angle_deg(f.theta, ts)
        row[f"{est}_at_bound"] = ";".join(f.diagnostics["at_bound"])
    row.update({"C_b0_hat": fits["C"].params["b0"], "C_alpha_hat": fits["C"].params["alpha"]})
    ft = dg.observed_fisher(true_x(ts), P, specC)    # information at the TRUE parameters (evaluation only)
    row.update({f"Ctrue_{k}": v for k, v in fisher_block(ft).items() if k != "eigvals"})
    return X.json_safe(row)


# ----------------------------------------------------------------------------- profiles on 2 seeds
def grid_summary(nll: np.ndarray) -> dict:
    """Deviance-based summaries of a (b0, alpha) profile grid."""
    dev = 2.0 * (nll - np.nanmin(nll))
    i, j = np.unravel_index(np.nanargmin(nll), nll.shape)
    prof_a = np.nanmin(dev, axis=0)      # over b0 -> function of alpha
    prof_b = np.nanmin(dev, axis=1)      # over alpha -> function of b0

    def interval(grid, prof):
        ok = grid[prof <= CHI2_1]
        return {"lo": float(ok.min()), "hi": float(ok.max()),
                "touches_grid_edge": bool(prof[0] <= CHI2_1 or prof[-1] <= CHI2_1)}
    cell = (B0_GRID[1] - B0_GRID[0]) * (ALPHA_GRID[1] - ALPHA_GRID[0])
    return {"argmin_b0": float(B0_GRID[i]), "argmin_alpha": float(ALPHA_GRID[j]),
            "ci95_alpha": interval(ALPHA_GRID, prof_a), "ci95_b0": interval(B0_GRID, prof_b),
            "region95_area": float(np.sum(dev <= CHI2_2) * cell),
            "region95_n_points": int(np.sum(dev <= CHI2_2)),
            "dev_at_truth_gridpoint": float(dev[np.argmin(np.abs(B0_GRID - B0_STAR)),
                                                np.argmin(np.abs(ALPHA_GRID - ALPHA_STAR))])}


def profile_task(args: tuple[int, bool]) -> dict:
    seed, probes = args
    t0 = time.perf_counter()
    u = unit(seed, probes)
    sim = simulate(u)
    beta, c = u.supervisor.beta, u.supervisor.c
    fits, _ = X.fit_estimators(sim, EST_CFG, ("A", "B", "C", "D"), beta, c)
    ts = np.asarray(sim.truth.theta_star)
    fc = fits["C"]
    grid = dg.profile_nll(sim.train, beta, c, EST_CFG, B0_GRID, ALPHA_GRID, fc.theta)
    nll = np.asarray(grid["nll"])
    gc = {}
    for est, f in fits.items():
        bt = sim.truth.belief_train if est == "D" else None
        for name, angs in (("fine", GC_FINE), ("wide", GC_WIDE)):
            gc[(est, name)] = dg.profile_theta_great_circle(f, sim.train, EST_CFG, angs, direction=ts, belief_true=bt)
    P = L.prepare(sim.train)
    specC = L.spec_from_config("C", beta, c, EST_CFG, tau=0.0)
    specD = L.spec_from_config("D", beta, c, EST_CFG, tau=0.0, belief_true=sim.truth.belief_train)
    nll_true_C = L.nll_grad(true_x(ts), P, specC)[0]
    nll_true_D = L.nll_grad(ts.copy(), P, specD)[0]
    summ = {"seed": seed, "probes": probes, "n_eligible": P.n,
            "C_hat": {"theta": fc.theta.tolist(), **fc.params, "nll": fc.nll, "angle_deg": M.angle_deg(fc.theta, ts)},
            "grid": {**grid_summary(nll), "min_nll": float(nll.min()), "fit_nll": fc.nll,
                     "grid_min_minus_fit_nll": float(nll.min() - fc.nll),
                     "frac_success": float(np.mean(grid["success"]))},
            "lr_at_truth": {"C_2dNLL": 2 * (nll_true_C - fc.nll), "C_df": 4,
                            "D_2dNLL": 2 * (nll_true_D - fits["D"].nll), "D_df": 2},
            "great_circle": {}, "fisher": {est: fisher_block(f.diagnostics["fisher"]) for est, f in fits.items()},
            "fisher_C_at_truth": fisher_block(dg.observed_fisher(true_x(ts), P, specC))}
    arrays = {"b0_grid": B0_GRID, "alpha_grid": ALPHA_GRID, "grid_nll": nll, "grid_theta": np.asarray(grid["theta"]),
              "grid_success": np.asarray(grid["success"])}
    for (est, name), g in gc.items():
        v = np.asarray(g["nll"])
        phi_star = M.angle_deg(fits[est].theta, ts)
        imin = int(np.argmin(v))
        summ["great_circle"][f"{est}_{name}"] = {
            "phi_star_deg": phi_star, "argmin_deg": float(g["angles_deg"][imin]),
            "min_minus_fit_nll": float(v[imin] - fits[est].nll), "frac_success": float(np.mean(g["success"])),
            "nll_at_0_minus_fit": float(v[np.argmin(np.abs(np.asarray(g["angles_deg"])))] - fits[est].nll)}
        arrays[f"gc_{est}_{name}_angles"] = np.asarray(g["angles_deg"])
        arrays[f"gc_{est}_{name}_nll"] = v
        arrays[f"gc_{est}_{name}_fitnll"] = np.asarray(fits[est].nll)
        arrays[f"gc_{est}_{name}_phistar"] = np.asarray(phi_star)
    for k in ("b0", "alpha"):
        arrays[f"C_hat_{k}"] = np.asarray(fc.params[k])
    raw = X.DEFAULT_ROOT / "raw" / OUT / f"seed{seed}_P{int(probes)}.npz"
    raw.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(raw, **arrays)
    summ["npz"] = str(raw.relative_to(X.REPO_ROOT))
    summ["wall_s"] = time.perf_counter() - t0
    return X.json_safe(summ)


# ----------------------------------------------------------------------------- figures
def _style(ax) -> None:
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(MUTED)
    ax.tick_params(colors=MUTED, labelsize=8)
    ax.grid(True, color="#e6e5e0", linewidth=0.6)
    ax.set_axisbelow(True)


def plot_all(out_dir: Path, raw_dir: Path) -> list[str]:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    files = []
    z = {(s, p): np.load(raw_dir / f"seed{s}_P{int(p)}.npz") for s in PROFILE_SEEDS for p in ARMS}
    colors = {False: BLUE, True: ORANGE}
    labels = {False: "no probes", True: "probes"}
    # 1) 2-D deviance grids
    fig, axes = plt.subplots(len(PROFILE_SEEDS), 2, figsize=(9, 3.6 * len(PROFILE_SEEDS)), squeeze=False,
                             constrained_layout=True)
    levels = np.linspace(0, 40, 21)
    for i, s in enumerate(PROFILE_SEEDS):
        for j, p in enumerate(ARMS):
            d = z[(s, p)]
            dev = np.clip(2 * (d["grid_nll"] - d["grid_nll"].min()), 0, 40)
            ax = axes[i, j]
            cs = ax.contourf(d["alpha_grid"], d["b0_grid"], dev, levels=levels, cmap="Blues_r")
            ax.contour(d["alpha_grid"], d["b0_grid"], dev, levels=[CHI2_2], colors=[INK], linewidths=1.2)
            ax.plot(float(d["C_hat_alpha"]), float(d["C_hat_b0"]), "o", ms=8, mfc="white", mec=INK, label="fit (C)")
            ax.plot(ALPHA_STAR, B0_STAR, "x", ms=9, mew=2, color=ORANGE, label="truth")
            ax.set_title(f"seed {s}, {labels[p]}", fontsize=10, color=INK)
            ax.set_xlabel("alpha", fontsize=9)
            ax.set_ylabel("b0", fontsize=9)
            ax.tick_params(labelsize=8)
            if i == 0 and j == 0:
                ax.legend(fontsize=8, loc="upper right")
    fig.colorbar(cs, ax=axes, shrink=0.8, label="2 x (profile NLL - min), clipped at 40; black = 95% region")
    fig.suptitle("Profile NLL of C over (b0, alpha), theta re-optimised (recency a*=0.05, b0*=0.2)", fontsize=10)
    fn = out_dir / "profile_grid.png"
    fig.savefig(fn, dpi=130)
    plt.close(fig)
    files.append(fn.name)
    # 2) 1-D grid profiles
    fig, axes = plt.subplots(len(PROFILE_SEEDS), 2, figsize=(9, 3.2 * len(PROFILE_SEEDS)), squeeze=False,
                             constrained_layout=True)
    for i, s in enumerate(PROFILE_SEEDS):
        for p in ARMS:
            d = z[(s, p)]
            dev = 2 * (d["grid_nll"] - d["grid_nll"].min())
            axes[i, 0].plot(d["alpha_grid"], dev.min(axis=0), color=colors[p], lw=2, label=labels[p])
            axes[i, 1].plot(d["b0_grid"], dev.min(axis=1), color=colors[p], lw=2, label=labels[p])
        for k, (ax, truth, name) in enumerate(((axes[i, 0], ALPHA_STAR, "alpha"), (axes[i, 1], B0_STAR, "b0"))):
            _style(ax)
            ax.axhline(CHI2_1, color=MUTED, lw=1, ls="--")
            ax.axvline(truth, color=MUTED, lw=1, ls=":")
            ax.set_ylim(0, 30)
            ax.set_xlabel(name, fontsize=9)
            ax.set_ylabel("2 x profile dNLL", fontsize=9)
            ax.set_title(f"seed {s}: profile over {name} (dotted = truth, dashed = 3.84)", fontsize=9)
        axes[i, 0].legend(fontsize=8, frameon=False)
    fn = out_dir / "profile_1d.png"
    fig.savefig(fn, dpi=130)
    plt.close(fig)
    files.append(fn.name)
    # 3) great circles (C solid, D dashed)
    fig, axes = plt.subplots(len(PROFILE_SEEDS), 2, figsize=(10, 3.4 * len(PROFILE_SEEDS)), squeeze=False,
                             constrained_layout=True)
    for i, s in enumerate(PROFILE_SEEDS):
        for j, rng in enumerate(("fine", "wide")):
            ax = axes[i, j]
            _style(ax)
            for p in ARMS:
                d = z[(s, p)]
                for est, ls in (("C", "-"), ("D", "--")):
                    a = d[f"gc_{est}_{rng}_angles"]
                    v = 2 * (d[f"gc_{est}_{rng}_nll"] - float(d[f"gc_{est}_{rng}_fitnll"]))
                    ax.plot(a, v, color=colors[p], lw=2 if est == "C" else 1.2, ls=ls, label=f"{est}, {labels[p]}")
                    ph = float(d[f"gc_{est}_{rng}_phistar"])
                    ax.plot(ph, np.interp(ph, a, v), "o", ms=6, color=colors[p], mec="white")
            ax.axhline(CHI2_1, color=MUTED, lw=1, ls=":")
            ax.set_xlabel("angle from theta_hat towards theta* (deg)", fontsize=9)
            ax.set_ylabel("2 x (NLL - fit NLL)", fontsize=9)
            if rng == "fine":
                ax.set_ylim(-1, 40)
            else:
                ax.set_yscale("symlog", linthresh=10)
                ax.set_ylim(bottom=0)
            ax.set_title(f"seed {s}: great circle ({rng}); dots = theta*", fontsize=9)
        axes[i, 0].legend(fontsize=7, frameon=False)
    fn = out_dir / "profile_great_circle.png"
    fig.savefig(fn, dpi=130)
    plt.close(fig)
    files.append(fn.name)
    return files


def plot_fisher(rows: list[dict], out_dir: Path) -> str:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    keys = (("C_se_alpha", "SE alpha (C, at fit)"), ("C_se_b0", "SE b0 (C, at fit)"),
            ("C_theta_se_deg", "SE theta, deg (C, at fit)"), ("Ctrue_se_alpha", "SE alpha (C, at truth)"))
    fig, axes = plt.subplots(1, len(keys), figsize=(3.0 * len(keys), 3.2), constrained_layout=True)
    by = {(r["seed"], r["probes"]): r for r in rows}
    seeds = sorted({r["seed"] for r in rows})
    for ax, (k, title) in zip(axes, keys):
        _style(ax)
        for s in seeds:
            v = [by[(s, False)].get(k), by[(s, True)].get(k)]
            if None not in v:
                ax.plot([0, 1], v, color="#b5b4ad", lw=1)
        for x, p, col in ((0, False, BLUE), (1, True, ORANGE)):
            v = np.array([by[(s, p)].get(k) for s in seeds], dtype=float)
            ax.plot(np.full(v.size, x), v, "o", ms=6, color=col, mec="white")
            ax.plot([x - 0.15, x + 0.15], [np.nanmean(v)] * 2, color=INK, lw=2)
        ax.set_xticks([0, 1], ["no probes", "probes"])
        ax.set_xlim(-0.4, 1.4)
        ax.set_title(title, fontsize=9)
    fig.suptitle("Observed-information standard errors, paired by pilot seed (bar = mean)", fontsize=10)
    fn = out_dir / "fisher_se.png"
    fig.savefig(fn, dpi=130)
    plt.close(fig)
    return fn.name


# ----------------------------------------------------------------------------- main
def paired_fisher_summary(rows: list[dict]) -> dict:
    by = {(r["seed"], r["probes"]): r for r in rows}
    seeds = sorted({r["seed"] for r in rows})
    keys = ("n_eligible", "C_se_alpha", "C_se_b0", "C_theta_se_deg", "C_belief_eff_det", "Ctrue_se_alpha",
            "Ctrue_se_b0", "Ctrue_theta_se_deg", "Ctrue_belief_eff_det", "D_theta_se_deg", "A_theta_se_deg",
            "A_se_b", "C_alpha_hat", "C_b0_hat", "C_angle_deg")
    out = {}
    for k in keys:
        a = np.array([np.nan if by[(s, False)].get(k) is None else by[(s, False)][k] for s in seeds], float)
        b = np.array([np.nan if by[(s, True)].get(k) is None else by[(s, True)][k] for s in seeds], float)
        d = b - a
        ok = np.isfinite(d)
        out[k] = {"mean_no_probes": float(np.nanmean(a)), "mean_probes": float(np.nanmean(b)),
                  "mean_diff_probes_minus_none": float(np.mean(d[ok])) if ok.any() else None,
                  "n_probes_smaller": int(np.sum(d[ok] < 0)), "n_pairs": int(ok.sum())}
    emp = {}
    for p in ARMS:
        rs = [by[(s, p)] for s in seeds]
        emp[f"probes={int(p)}"] = {"sd_alpha_hat": float(np.std([r["C_alpha_hat"] for r in rs], ddof=1)),
                                   "sd_b0_hat": float(np.std([r["C_b0_hat"] for r in rs], ddof=1)),
                                   "rms_angle_deg": float(np.sqrt(np.mean([r["C_angle_deg"] ** 2 for r in rs])))}
    return {"paired": out, "empirical_spread_C": emp,
            "note": "observed information of the unpenalised NLL (frozen argmax piece); arms differ in realised data "
                    "as well as probes (common random numbers); 10 pilot seeds; descriptive only."}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--workers", type=int, default=10)
    ap.add_argument("--plots-only", action="store_true", help="redraw figures from the saved npz/JSON")
    a = ap.parse_args(argv)
    if a.workers > 10:
        ap.error("at most 10 workers")
    out_dir = X.sweep_dir(OUT)
    raw_dir = X.DEFAULT_ROOT / "raw" / OUT
    out_dir.mkdir(parents=True, exist_ok=True)
    t0 = time.perf_counter()
    if not a.plots_only:
        prof_tasks = [(s, p) for s in PROFILE_SEEDS for p in ARMS]
        fish_tasks = [(s, p) for s in C.PILOT_SEEDS for p in ARMS]
        res = X.parallel_map(_dispatch, [("profile", t) for t in prof_tasks] + [("fisher", t) for t in fish_tasks],
                             a.workers)
        prof = res[:len(prof_tasks)]
        fish = res[len(prof_tasks):]
        wall = time.perf_counter() - t0
        fsum = paired_fisher_summary(fish)
        X.write_json({"cell": {"alpha": ALPHA_STAR, "b0": B0_STAR}, "units": prof,
                      "grids": {"b0": B0_GRID.tolist(), "alpha": ALPHA_GRID.tolist()}, "wall_seconds": wall},
                     out_dir / "profiles_summary.json")
        X.write_json({**fsum, "seeds": list(C.PILOT_SEEDS), "rows": fish}, out_dir / "fisher_summary.json")
        X.write_rows_csv(fish, out_dir / "fisher_seeds.csv")
        X.write_json(X.manifest(" ".join([sys.executable, *sys.argv]),
                                [C.config_hash(unit(s, p)) for s in C.PILOT_SEEDS for p in ARMS],
                                {"part": "profiles", "wall_seconds": wall, "est_config": C.to_dict(EST_CFG)}),
                     out_dir / "manifest.json")
        txt = tables(prof, fish, fsum)
        (out_dir / "tables.txt").write_text(txt + "\n")
        print(txt)
        print(f"wall {wall:.1f} s")
        figs = plot_all(out_dir, raw_dir) + [plot_fisher(fish, out_dir)]
    else:
        import json
        fish = json.loads((out_dir / "fisher_summary.json").read_text())["rows"]
        figs = plot_all(out_dir, raw_dir) + [plot_fisher(fish, out_dir)]
    print("figures:", ", ".join(str(out_dir / f) for f in figs))
    return 0


def _dispatch(job: tuple[str, tuple[int, bool]]) -> dict:
    kind, args = job
    return profile_task(args) if kind == "profile" else fisher_task(args)


def tables(prof: list[dict], fish: list[dict], fsum: dict) -> str:
    """Text tables for the run log and tables.txt."""
    from validate_inference import table   # same directory (experiments/)

    pr = []
    for u in prof:
        g, h, fc, ft = u["grid"], u["C_hat"], u["fisher"]["C"], u["fisher_C_at_truth"]
        pr.append({"seed": u["seed"], "P": int(u["probes"]), "n_elig": u["n_eligible"], "b0_hat": h["b0"],
                   "a_hat": h["alpha"], "ang": h["angle_deg"],
                   "a_lo": g["ci95_alpha"]["lo"], "a_hi": g["ci95_alpha"]["hi"],
                   "b0_lo": g["ci95_b0"]["lo"], "b0_hi": g["ci95_b0"]["hi"],
                   "edge": int(g["ci95_alpha"]["touches_grid_edge"] or g["ci95_b0"]["touches_grid_edge"]),
                   "area": g["region95_area"], "dev_truth": g["dev_at_truth_gridpoint"],
                   "gmin_fit": g["grid_min_minus_fit_nll"], "ok": g["frac_success"],
                   "lrC": u["lr_at_truth"]["C_2dNLL"], "lrD": u["lr_at_truth"]["D_2dNLL"],
                   "se_a": ft.get("se_alpha"), "se_b0": ft.get("se_b0"), "se_th": ft.get("theta_se_deg"),
                   "se_a_fit": fc.get("se_alpha")})
    gcr = []
    for u in prof:
        for k, v in u["great_circle"].items():
            gcr.append({"seed": u["seed"], "P": int(u["probes"]), "curve": k, **v})
    fr = [{"seed": r["seed"], "P": int(r["probes"]), **r} for r in fish]
    ps = [{"quantity": k, **v} for k, v in fsum["paired"].items()]
    em = [{"arm": k, **v} for k, v in fsum["empirical_spread_C"].items()]
    return "\n".join([
        "== Profiles (C, grid b0 x alpha = 41 x 41 on [0,1] x [0,0.2]); 95% grid-profile intervals ==",
        table(pr, [("seed", "seed", "d"), ("P", "P", "d"), ("n_elig", "n_elig", "d"), ("b0_hat", "b0_hat", ".4f"),
                   ("a_hat", "a_hat", ".4f"), ("ang", "ang", ".3f"), ("a_lo", "a_lo", ".3f"), ("a_hi", "a_hi", ".3f"),
                   ("b0_lo", "b0_lo", ".3f"), ("b0_hi", "b0_hi", ".3f"), ("edge", "edge", "d"),
                   ("area", "area95", ".4f"), ("dev_truth", "2dNLL@truth_gp", ".2f"),
                   ("gmin_fit", "gridmin-fit", "+.2e"), ("ok", "succ", ".3f"),
                   ("lrC", "LR_C(df4)", ".2f"), ("lrD", "LR_D(df2)", ".2f"),
                   ("se_a", "se_a@truth", ".4f"), ("se_a_fit", "se_a@fit", ".4f"), ("se_b0", "se_b0@truth", ".4f"),
                   ("se_th", "se_th@truth", ".3f")]),
        "", "== Great circles through theta_hat towards theta* (NLL re-optimised over belief params) ==",
        table(gcr, [("seed", "seed", "d"), ("P", "P", "d"), ("curve", "curve", "s"), ("phi_star_deg", "phi*", ".3f"),
                    ("argmin_deg", "argmin", ".2f"), ("min_minus_fit_nll", "min-fit", "+.2e"),
                    ("nll_at_0_minus_fit", "nll(0)-fit", "+.2e"), ("frac_success", "succ", ".3f")]),
        "", "== Observed information SEs, all 10 pilot seeds (C at fit / at truth; A, D at fit) ==",
        table(fr, [("seed", "seed", "d"), ("P", "P", "d"), ("n_eligible", "n_elig", "d"),
                   ("C_alpha_hat", "a_hat", ".4f"), ("C_b0_hat", "b0_hat", ".4f"), ("C_at_bound", "C_bnd", "s"),
                   ("C_se_alpha", "se_a", ".4f"), ("Ctrue_se_alpha", "se_a*", ".4f"), ("C_se_b0", "se_b0", ".4f"),
                   ("Ctrue_se_b0", "se_b0*", ".4f"), ("C_theta_se_deg", "se_th", ".3f"),
                   ("Ctrue_theta_se_deg", "se_th*", ".3f"), ("C_belief_eff_det", "det_eff", ".3e"),
                   ("Ctrue_belief_eff_det", "det_eff*", ".3e"), ("D_theta_se_deg", "D_se_th", ".3f"),
                   ("A_theta_se_deg", "A_se_th", ".3f"), ("C_angle_deg", "C_ang", ".3f")]),
        "", "== Paired (probes minus no probes) over seeds ==",
        table(ps, [("quantity", "quantity", "s"), ("mean_no_probes", "no_probes", ".5g"), ("mean_probes", "probes", ".5g"),
                   ("mean_diff_probes_minus_none", "mean_diff", "+.4g"), ("n_probes_smaller", "n_probe<none", "d"),
                   ("n_pairs", "n", "d")]),
        "", "== Empirical spread of C estimates across the 10 seeds (compare with mean SEs) ==",
        table(em, [("arm", "arm", "s"), ("sd_alpha_hat", "sd_a_hat", ".4f"), ("sd_b0_hat", "sd_b0_hat", ".4f"),
                   ("rms_angle_deg", "rms_ang", ".3f")])])


if __name__ == "__main__":
    raise SystemExit(main())
