"""Go/no-go sanity check, exactly as prespecified in docs/DESIGN.md §6.4 (SPEC 'Go/no-go').

Design (frozen; nothing here may be tuned against the outcome):
  * pilot seeds 1000-1009 only;
  * recency supervisor, alpha = 0, b0 in {0.2, 0.5, 0.8}; unlimited budget; no probes;
  * estimator A (stationary) with known beta = 10 and c = 0.5 (the generator values);
  * criterion: mean cosine(theta_hat, theta*) > 0.9 in EVERY b0 cell.
Reported alongside (added reporting, criterion unchanged; DESIGN §9):
  * per seed: cosine, angle (deg), b_hat, training and held-out NLL per decision, converged, start agreement;
  * per cell: mean and min cosine, max angle;
  * references: cosine of (1,1,1)/sqrt(3) and of each coordinate axis to theta*;
  * label-permutation null: A refit with I permuted within the eligible set, 3 permutations per seed
    for the first 3 pilot seeds, in every cell.
On failure the only prespecified remedy is feature simplification; this script never applies it.

Outputs: results/pilot/gonogo/{gonogo_seeds.csv, gonogo_permutation.csv, gonogo_summary.json,
rows.csv, rows.json, manifest.json, units/*.json}; raw datasets under results/raw/pilot/gonogo/.

Run:  .venv/bin/python experiments/gonogo.py [--workers N]
"""
from __future__ import annotations

import os

for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
           "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_k, "1")       # before numpy is imported (same values as experiment.THREAD_ENV)

import argparse  # noqa: E402
import dataclasses  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

from supervisor_belief_drift import config as C  # noqa: E402
from supervisor_belief_drift import estimators as E  # noqa: E402
from supervisor_belief_drift import experiment as X  # noqa: E402
from supervisor_belief_drift import metrics as M  # noqa: E402
from supervisor_belief_drift import rng  # noqa: E402
from supervisor_belief_drift.simulate import simulate  # noqa: E402

SWEEP = "pilot/gonogo"
SEEDS: tuple[int, ...] = C.PILOT_SEEDS
B0_CELLS: tuple[float, ...] = (0.2, 0.5, 0.8)
BETA_KNOWN, C_KNOWN = 10.0, 0.5
THRESHOLD = 0.9
PERM_SEEDS: tuple[int, ...] = C.PILOT_SEEDS[:3]
N_PERM = 3
# Permutation-null stream: SeedSequence(master_entropy, spawn_key=(seed, PERM_COMPONENT, cell, k)).
PERM_COMPONENT = 51  # rng.COMPONENT["perm_null"]
SEED_COLUMNS = ("b0", "seed", "cosine", "angle_deg", "hat_b", "train_nll_per_decision", "nll",
                "fit_converged", "starts_within_tol", "starts_max_angle_deg", "n_modes", "clarke_inf",
                "at_bound", "data_train_intervention_rate", "data_success_rate", "data_n_train_eligible")


def cell_unit(b0: float, seed: int) -> C.UnitConfig:
    """The go/no-go dataset for one (b0, seed)."""
    assert seed in C.PILOT_SEEDS
    sup = C.SupervisorConfig(kind="recency", b0=b0, alpha=0.0, budget=None, beta=BETA_KNOWN, c=C_KNOWN)
    return C.UnitConfig(supervisor=sup, protocol=C.ProtocolConfig(probes=False), seed=seed)


def permutation(unit: C.UnitConfig, cell: int, k: int, n: int) -> np.ndarray:
    g = rng.stream(unit.master_entropy, unit.seed, "perm_null", cell, k)  # spawn key (seed, 51, cell, k)
    return g.permutation(n)


def perm_job(args: tuple[int, float, int]) -> list[dict]:
    """Refit A on N_PERM label permutations (within the eligible set) of one (cell, seed) dataset."""
    cell, b0, seed = args
    unit = cell_unit(b0, seed)
    sim = simulate(unit)
    tr = sim.train
    el = np.flatnonzero(tr.features.eligible)
    out = []
    for k in range(N_PERM):
        I = tr.I.copy()
        I[el] = tr.I[el][permutation(unit, cell, k, el.size)]
        fit = E.fit_stationary(dataclasses.replace(tr, I=I), BETA_KNOWN, C_KNOWN, C.EstimatorConfig())
        ts = sim.truth.theta_star
        out.append({"b0": b0, "seed": seed, "perm": k, "cosine": M.cosine(fit.theta, ts),
                    "angle_deg": M.angle_deg(fit.theta, ts), "hat_b": fit.params["b"],
                    "train_nll_per_decision": fit.diagnostics["nll_per_decision"],
                    "fit_converged": fit.converged,
                    "starts_within_tol": fit.diagnostics["start_agreement"]["n_within_tol"],
                    "theta": fit.theta.tolist()})
    return out


def references(theta_star: np.ndarray) -> dict:
    ts = np.asarray(theta_star, dtype=np.float64)
    ref = {"trivial_111": M.cosine(np.ones(3), ts)}
    ref.update({f"axis_{i}": M.cosine(np.eye(3)[i], ts) for i in range(3)})
    ref["theta_star"] = ts.tolist()
    return ref


def summarise(seed_rows: list[dict], perm_rows: list[dict]) -> dict:
    cells = {}
    for b0 in B0_CELLS:
        rs = [r for r in seed_rows if r["b0"] == b0]
        cos = np.array([r["cosine"] for r in rs])
        ang = np.array([r["angle_deg"] for r in rs])
        ps = np.array([r["cosine"] for r in perm_rows if r["b0"] == b0])
        cells[f"b0={b0:g}"] = {
            "n_seeds": len(rs), "mean_cosine": float(cos.mean()), "min_cosine": float(cos.min()),
            "mean_angle_deg": float(ang.mean()), "max_angle_deg": float(ang.max()),
            "mean_hat_b": float(np.mean([r["hat_b"] for r in rs])),
            "n_converged": int(sum(bool(r["fit_converged"]) for r in rs)),
            "min_starts_within_tol": int(min(r["starts_within_tol"] for r in rs)),
            "pass": bool(cos.mean() > THRESHOLD),
            "perm_null": {"n": int(ps.size), "mean_cosine": float(ps.mean()), "min_cosine": float(ps.min()),
                          "max_cosine": float(ps.max())},
        }
    return {"criterion": f"mean cosine > {THRESHOLD} in every cell", "cells": cells,
            "gonogo_pass": bool(all(c["pass"] for c in cells.values()))}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--workers", type=int, default=None, help="process count (default: experiment.default_workers())")
    ap.add_argument("--root", type=Path, default=None, help="results root (default: <repo>/results)")
    a = ap.parse_args(argv)
    t0 = time.perf_counter()
    est_cfg = C.EstimatorConfig()
    jobs = [X.Job(cell_unit(b0, s), est_cfg, ("A",), (BETA_KNOWN, C_KNOWN), SWEEP,
                  None if a.root is None else str(a.root)) for b0 in B0_CELLS for s in SEEDS]
    results = X.run_units(jobs, a.workers)
    t_main = time.perf_counter() - t0
    perm = [r for rs in X.parallel_map(perm_job, [(i, b0, s) for i, b0 in enumerate(B0_CELLS) for s in PERM_SEEDS],
                                       a.workers) for r in rs]
    t_all = time.perf_counter() - t0

    seed_rows = []
    for res in results:
        row = res["rows"][0]
        assert row["estimator"] == "A" and row["alpha"] == 0.0 and row["budget"] == -1 and not row["probes"]
        seed_rows.append({k: row[k] for k in SEED_COLUMNS})
    summary = summarise(seed_rows, perm)
    summary.update({"references": references(C.EnvConfig().theta_star), "seeds": list(SEEDS),
                    "perm_seeds": list(PERM_SEEDS), "n_perm_per_seed": N_PERM, "beta_known": BETA_KNOWN,
                    "c_known": C_KNOWN, "estimator": "A", "est_config": C.to_dict(est_cfg),
                    "wall_seconds": {"main": t_main, "total": t_all},
                    "note": "Prespecified sanity check on pilot seeds (DESIGN §6.4); not a study result."})
    d = X.sweep_dir(SWEEP, a.root)
    X.write_rows_csv(seed_rows, d / "gonogo_seeds.csv")
    X.write_rows_csv(perm, d / "gonogo_permutation.csv")
    X.write_json(summary, d / "gonogo_summary.json")
    X.finalize_sweep(results, SWEEP, a.root, command=" ".join([sys.executable, *sys.argv]),
                     extra={"gonogo_pass": summary["gonogo_pass"], "perm_component": PERM_COMPONENT})

    print(f"{'b0':>4} {'seed':>5} {'cosine':>9} {'angle':>7} {'b_hat':>7} {'nll_tr':>8} {'nll_ho':>8} "
          f"{'conv':>5} {'agree':>5} {'maxang':>7}")
    for r in seed_rows:
        print(f"{r['b0']:>4g} {r['seed']:>5d} {r['cosine']:>9.6f} {r['angle_deg']:>7.3f} {r['hat_b']:>7.4f} "
              f"{r['train_nll_per_decision']:>8.5f} {r['nll']:>8.5f} {str(r['fit_converged']):>5} "
              f"{r['starts_within_tol']:>5d} {r['starts_max_angle_deg']:>7.4f}")
    for name, c in summary["cells"].items():
        pn = c["perm_null"]
        print(f"{name}: mean cos {c['mean_cosine']:.6f}  min cos {c['min_cosine']:.6f}  max angle "
              f"{c['max_angle_deg']:.3f}  converged {c['n_converged']}/{c['n_seeds']}  pass {c['pass']}  | "
              f"perm null (n={pn['n']}) mean {pn['mean_cosine']:.3f} [{pn['min_cosine']:.3f}, {pn['max_cosine']:.3f}]")
    ref = summary["references"]
    print("references: cos((1,1,1)/sqrt3, theta*) = {:.4f}; axes = {:.4f}, {:.4f}, {:.4f}".format(
        ref["trivial_111"], ref["axis_0"], ref["axis_1"], ref["axis_2"]))
    print(f"GO/NO-GO: {'PASS' if summary['gonogo_pass'] else 'FAIL'}  ({t_all:.1f} s; results in {d})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
