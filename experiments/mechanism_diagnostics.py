"""Mechanism diagnostics for the beta/c mismatch result (EXPLORATORY, post hoc; reporting revision R2).

Reads only SAVED training data of the frozen main run (no simulation, no fitting): for each seed of the
H1 primary cell and of the recency alpha* = 0, b0 = 0.2 cell, the raw arrays
results/raw/main/data/<data_id>/*.npz, each loaded only if it hashes to the data_hash recorded in the
verified results/main/datasets.json (``sweeps.load_verified_raw``). Computes, at the TRUE parameters:

* the realised belief drift on the logit scale: mean (and 95th percentile) over eligible training
  decisions of |beta* (b_e - mean b) theta*^T (mu_comp - mu_nov)|, i.e. how far the supervisor's
  logit moves because its belief changes;
* the logit offset of a cost error, beta* |c_assumed - c*|, for c x {0.5, 2};
* the fraction of eligible decisions with Delta(theta*, b) above the assumed threshold c x 2 = 1.0,
  at the true belief and for the most favourable belief max_{b in [0,1]} Delta (Delta is affine in b,
  so the maximum is at b = 0 or b = 1);
* the training intervention rate.

Writes ``--out``/mechanism.json. Usage::

    .venv/bin/python experiments/mechanism_diagnostics.py --out results/main/reporting_r2
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

from supervisor_belief_drift import experiment as X
from supervisor_belief_drift import model
from supervisor_belief_drift import sweeps as S

CELLS = ("betabern-s2-m00.5-Binf-P0", "recency-a0-b00.2-Binf-P0")
C_RATIOS = (0.5, 2.0)


def cell_diagnostics(records: list[dict], root: Path) -> dict:
    drift_mean, drift_p95, above_true, above_b0, rate, hi_frac_h = [], [], [], [], [], []
    beta = c = None
    for rec in sorted(records, key=lambda r: r["seed"]):
        sim = S.load_verified_raw(S.raw_data_dir("main", rec["data_id"], root), rec["data_hash"])
        f, tr = sim.train.features, sim.truth
        th = np.asarray(tr.theta_star, dtype=np.float64)
        beta, c = float(tr.beta), float(tr.c)
        el = np.asarray(f.eligible, dtype=bool)
        b = np.asarray(tr.belief_train, dtype=np.float64)[np.asarray(f.episode)]
        y = (np.asarray(f.mu_comp) - np.asarray(f.mu_nov)) @ th          # theta*^T h(s) per decision
        drift = np.abs(beta * (b - b[el].mean()) * y)[el]
        drift_mean.append(float(drift.mean()))
        drift_p95.append(float(np.quantile(drift, 0.95)))
        d_true = model.delta(th, f.psi, f.mu_nov, f.mu_comp, b, f.action_mask)[el]
        d_zero = np.maximum(model.delta(th, f.psi, f.mu_nov, f.mu_comp, 0.0, f.action_mask),
                            model.delta(th, f.psi, f.mu_nov, f.mu_comp, 1.0, f.action_mask))[el]
        above_true.append(float(np.mean(d_true > 2.0 * c)))
        above_b0.append(float(np.mean(d_zero > 2.0 * c)))
        hi_frac_h.append(float(np.mean(y[el] >= 0)))
        rate.append(float(np.mean(np.asarray(sim.train.I)[el])))
    return {"n_seeds": len(drift_mean), "beta_true": beta, "c_true": c,
            "drift_logit_mean": float(np.mean(drift_mean)), "drift_logit_p95_mean": float(np.mean(drift_p95)),
            "cost_error_logit_offset": {f"c_x{r:g}": beta * abs(r * c - c) for r in C_RATIOS},
            "frac_delta_above_2c_true_belief": float(np.mean(above_true)),
            "frac_delta_above_2c_any_belief": float(np.mean(above_b0)),
            "frac_theta_h_nonneg": float(np.mean(hi_frac_h)),
            "train_intervention_rate": float(np.mean(rate))}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--root", type=Path, default=None)
    a = ap.parse_args(argv)
    root = Path(a.root or X.DEFAULT_ROOT)
    v = S.load_verified(S.load_sweep(X.REPO_ROOT / "configs" / "sweep_main.json"), root)
    res = {"label": "EXPLORATORY, post hoc (reporting revision R2): computed from saved training data at the true "
                    "parameters; not a prespecified analysis",
           "inputs": {"datasets_json_sha256": v["files"]["main/datasets.json"]}, "cells": {}}
    for cell in CELLS:
        res["cells"][cell] = cell_diagnostics([d for d in v["datasets"] if d["cell"] == cell], root)
    a.out.mkdir(parents=True, exist_ok=True)
    S.atomic_write_json(res, a.out / "mechanism.json")
    print(json.dumps(res["cells"], indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
