"""Unit runner, results layout, manifests and a spawn-safe process pool (docs/DESIGN.md §2, §4.1).

A *unit* is one simulated dataset (one ``UnitConfig``: condition x seed) plus the estimators fitted
to it at one assumed (beta, c). ``run_unit`` is deterministic: simulate -> fit -> evaluate.

Results layout (``root`` defaults to ``<repo>/results``)::

    results/raw/<sweep>/<unit_id>/{train,eval_features,eval_labels,trace,truth}.npz  (gitignored)
    results/<sweep>/units/<unit_id>.json   configs, hashes, seed-level rows, fit diagnostics
    results/<sweep>/rows.csv, rows.json    all seed-level metric rows of the sweep
    results/<sweep>/manifest.json          git rev + dirty flag, versions, platform, hashes, command

Leakage boundary (``fit_estimators``): A, B and C receive ``sim.train`` only; D additionally
receives ``sim.truth.belief_train``. The assumed (beta, c) are passed explicitly or, for a matched
cell (``assumed=None``), read from the unit's *configuration* -- never from ``Truth``.

Main seeds (config.MAIN_SEEDS) are refused unless ``allow_main_seeds=True``: no main-seed data are
generated before the config freeze (DESIGN.md header).
"""
from __future__ import annotations

import csv
import dataclasses
import hashlib
import json
import math
import multiprocessing as mp
import os
import platform
import shutil
import subprocess
import sys
import time
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Iterable, Sequence

import numpy as np
import scipy

from . import config as C
from . import data as D
from . import estimators as E
from . import metrics as M
from .simulate import simulate

ESTIMATORS: tuple[str, ...] = ("A", "B", "C", "D")
REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_ROOT = REPO_ROOT / "results"
RAW_PARTS = ("train", "eval_features", "eval_labels", "trace", "truth")
_RAW_CLASSES = {"train": D.TrainingData, "eval_features": D.EvalFeatures, "eval_labels": D.EvalLabels,
                "trace": D.Trace, "truth": D.Truth}
# Single-threaded BLAS/OpenMP in workers. Must be in the environment BEFORE numpy is imported, so it
# is set in the parent's environment while spawn-context workers start (they inherit it).
THREAD_ENV: dict[str, str] = {k: "1" for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
                                               "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS")}


# ----------------------------------------------------------------------------- hashing / JSON
def json_safe(v: Any) -> Any:
    """Recursively convert to strict-JSON types (numpy scalars/arrays, tuples; nan/inf -> None)."""
    if isinstance(v, dict):
        return {str(k): json_safe(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [json_safe(x) for x in v]
    if isinstance(v, np.ndarray):
        return json_safe(v.tolist())
    if isinstance(v, (bool, np.bool_)):
        return bool(v)
    if isinstance(v, np.integer):
        return int(v)
    if isinstance(v, (float, np.floating)):
        f = float(v)
        return f if math.isfinite(f) else None
    return v


def dict_hash(d: Any) -> str:
    """sha256 of the canonical (sorted-key, strict) JSON of ``d``."""
    s = json.dumps(json_safe(d), sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(s.encode()).hexdigest()


def cell_hash(unit: C.UnitConfig) -> str:
    """Hash of the unit configuration WITHOUT its seed: identifies the condition (cell)."""
    d = C.to_dict(unit)
    d.pop("seed")
    return dict_hash(d)


def resolve_assumed(unit: C.UnitConfig, assumed: tuple[float, float] | None) -> tuple[float, float, bool]:
    """(beta_assumed, c_assumed, matched). ``None`` means matched: the unit's generator beta/c, which
    the matched design treats as known (SPEC: 'In matched conditions, known beta and c are allowed')."""
    sb, sc = float(unit.supervisor.beta), float(unit.supervisor.c)
    if assumed is None:
        return sb, sc, True
    b, c = (float(x) for x in assumed)
    return b, c, bool(b == sb and c == sc)


def unit_id(unit: C.UnitConfig, est_cfg: C.EstimatorConfig, estimators: Sequence[str],
            assumed: tuple[float, float] | None) -> str:
    """Readable, collision-safe id: condition label, seed and a hash of everything that defines the unit."""
    s = unit.supervisor
    beta, c, _ = resolve_assumed(unit, assumed)
    job = {"unit": C.to_dict(unit), "est_cfg": C.to_dict(est_cfg), "estimators": list(estimators),
           "beta_assumed": beta, "c_assumed": c}
    label = (f"{s.kind}-b0{s.b0:g}-a{s.alpha:g}-s{s.strength:g}-B{'inf' if s.budget is None else s.budget}"
             f"-P{int(unit.protocol.probes)}-ab{beta:g}-ac{c:g}")
    return f"{label}-seed{unit.seed}-{dict_hash(job)[:10]}"


# ----------------------------------------------------------------------------- fitting
def fit_estimators(sim: D.SimResult, est_cfg: C.EstimatorConfig, estimators: Sequence[str],
                   beta: float, c: float) -> tuple[dict[str, E.FitResult], dict[str, float]]:
    """Fit the requested estimators. THE leakage boundary: A-C see ``sim.train`` only; D also sees
    ``sim.truth.belief_train``. Returns (fits, wall seconds per fit)."""
    fits: dict[str, E.FitResult] = {}
    secs: dict[str, float] = {}
    for est in estimators:
        t0 = time.perf_counter()
        if est == "D":
            fits[est] = E.fit_oracle(sim.train, sim.truth.belief_train, beta, c, est_cfg)
        elif est in E.FITTERS:
            fits[est] = E.FITTERS[est](sim.train, beta, c, est_cfg)
        else:
            raise ValueError(f"unknown estimator {est!r}")
        secs[est] = time.perf_counter() - t0
    return fits, secs


def fit_summary(fit: E.FitResult) -> dict:
    """Flat, CSV-friendly fit diagnostics for a seed-level row (full diagnostics go to unit JSON)."""
    d = fit.diagnostics
    sa = d["start_agreement"]
    out = {f"theta_{i}": float(fit.theta[i]) for i in range(3)}
    for k in ("b", "b0", "alpha"):
        out[f"hat_{k}"] = float(fit.params[k]) if k in fit.params else float("nan")
    out.update({
        "fit_converged": bool(fit.converged),
        "train_objective": float(fit.objective),
        "train_nll_per_decision": float(d["nll_per_decision"]),
        "n_train_eligible": int(d["n_eligible"]),
        "u_norm": float(d["u_norm"]),
        "best_start": int(d["best_start"]),
        "starts_within_tol": int(sa["n_within_tol"]),
        "starts_max_angle_deg": float(sa["max_angle_within_tol_deg"]),
        "starts_objective_range": float(sa["objective_range"]),
        "n_modes": int(len(d["modes"])),
        "at_bound": ";".join(d["at_bound"]),
        "clarke_inf": float(d["clarke"]["clarke_inf"]),
        "near_tie_frac_1e-4": float(d["near_tie_frac_1e-4"]),
    })
    if "gamma" in fit.params:
        out["hat_gamma"] = [float(g) for g in fit.params["gamma"]]
    return out


def data_summary(sim: D.SimResult) -> dict:
    """Dataset bookkeeping (counts, rates, belief range as a manipulation check). Not an estimator input."""
    tr, f = sim.train, sim.train.features
    el = np.asarray(f.eligible, dtype=bool)
    b = sim.truth.belief_train
    return {
        "n_train": int(f.n), "n_train_eligible": int(el.sum()), "n_eval": int(sim.eval_features.features.n),
        "n_episodes": int(tr.n_episodes), "n_probe_episodes": int(np.sum(tr.ep_is_probe)),
        "train_intervention_rate": float(tr.I[el].mean()) if el.any() else float("nan"),
        "success_rate": float(np.mean(tr.outcome)),
        "eval_label_rate": float(np.mean(sim.eval_labels.I)) if sim.eval_labels.I.size else float("nan"),
        "belief_first": float(b[0]), "belief_last": float(b[-1]),
        "belief_min": float(b.min()), "belief_max": float(b.max()),
        "probe_rounds": [int(r) for r in sim.truth.probe_rounds],
        "matched_prefix_frac": (float(np.mean(sim.trace.matched_prefix[f.is_probe]))
                                if np.any(f.is_probe) else float("nan")),
        "frac_budget_hit": float(np.mean(sim.trace.ep_budget_hit)),
    }


def _guard_seed(unit: C.UnitConfig, allow_main_seeds: bool) -> None:
    if unit.seed in C.MAIN_SEEDS and not allow_main_seeds:
        raise PermissionError(f"seed {unit.seed} is a main seed; main-seed data are generated only after "
                              "the config freeze (pass allow_main_seeds=True deliberately)")


def run_unit(unit: C.UnitConfig, est_cfg: C.EstimatorConfig, estimators: Sequence[str] = ESTIMATORS,
             assumed: tuple[float, float] | None = None, *, return_sim: bool = False,
             allow_main_seeds: bool = False) -> dict:
    """Simulate one dataset, fit ``estimators`` at the assumed (beta, c) and evaluate each fit.

    Returns a JSON-safe dict (plus the ``SimResult`` under "sim" if ``return_sim``):
      unit_id, unit_config, est_config, hashes, data (summary), rows (one seed-level metric row per
      estimator), fits ({est: FitResult.to_dict()}), timing (wall seconds; excluded from rows so rows
      are bit-reproducible).
    """
    _guard_seed(unit, allow_main_seeds)
    t0 = time.perf_counter()
    sim = simulate(unit)
    t_sim = time.perf_counter() - t0
    out = fit_and_evaluate(unit, sim, est_cfg, estimators, assumed, allow_main_seeds=allow_main_seeds)
    out["timing"] = {"simulate_s": t_sim, "fit_s": out["timing"]["fit_s"]}
    if return_sim:
        out["sim"] = sim
    return out


def fit_and_evaluate(unit: C.UnitConfig, sim: D.SimResult, est_cfg: C.EstimatorConfig,
                     estimators: Sequence[str] = ESTIMATORS, assumed: tuple[float, float] | None = None, *,
                     allow_main_seeds: bool = False) -> dict:
    """The post-simulation half of ``run_unit``: fit ``estimators`` on an existing ``sim`` (which must
    be ``simulate(unit)``, e.g. reloaded from raw npz) and evaluate. Same output as ``run_unit``
    except ``timing`` has no ``simulate_s`` and there is no "sim" key. Used by sweeps to fit several
    (beta, c, estimator-config) variants on one shared dataset without re-simulating."""
    _guard_seed(unit, allow_main_seeds)
    estimators = tuple(estimators)
    beta, c, matched = resolve_assumed(unit, assumed)
    uid = unit_id(unit, est_cfg, estimators, assumed)
    fits, t_fit = fit_estimators(sim, est_cfg, estimators, beta, c)
    dsum = data_summary(sim)
    s = unit.supervisor
    ident = {
        "unit_id": uid, "seed": int(unit.seed), "supervisor_kind": s.kind, "b0": s.b0, "alpha": s.alpha,
        "strength": s.strength, "budget": -1 if s.budget is None else int(s.budget),
        "probes": bool(unit.protocol.probes), "beta_true": float(s.beta), "c_true": float(s.c),
        "beta_assumed": beta, "c_assumed": c, "beta_ratio": beta / float(s.beta),
        "c_ratio": c / float(s.c) if s.c != 0 else float("nan"), "matched": matched,
        "config_hash": C.config_hash(unit), "cell_hash": cell_hash(unit),
        "est_config_hash": C.config_hash(est_cfg),
    }
    rows = []
    for est in estimators:
        ev = M.evaluate(fits[est], sim.eval_features, sim.eval_labels, sim.truth, sim.train)
        row = {**ident, **ev, **fit_summary(fits[est])}
        row.update({f"data_{k}": v for k, v in dsum.items() if k != "probe_rounds"})
        rows.append(json_safe(row))
    out = {
        "unit_id": uid, "unit_config": C.to_dict(unit), "est_config": C.to_dict(est_cfg),
        "estimators": list(estimators), "beta_assumed": beta, "c_assumed": c, "matched": matched,
        "config_hash": ident["config_hash"], "cell_hash": ident["cell_hash"],
        "est_config_hash": ident["est_config_hash"], "data": json_safe(dsum), "rows": rows,
        "fits": {k: json_safe(v.to_dict()) for k, v in fits.items()},
        "timing": {"fit_s": t_fit},
    }
    return out


# ----------------------------------------------------------------------------- saving
def write_json(obj: Any, path: Path) -> None:
    """Strict JSON, written atomically (temp file in the same directory, then os.replace), so a
    crash never leaves a truncated file."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(json_safe(obj), indent=1, sort_keys=False, allow_nan=False) + "\n"
    tmp = path.with_name(f".{path.name}.tmp-{os.getpid()}")
    tmp.write_text(text)
    os.replace(tmp, path)


def write_rows_csv(rows: Sequence[dict], path: Path) -> None:
    """CSV of rows; columns in first-seen order; lists JSON-encoded; None/nan as empty cells."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    cols: list[str] = []
    for r in rows:
        cols += [k for k in r if k not in cols]
    with path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="raise")
        w.writeheader()
        for r in rows:
            rr = json_safe(r)
            w.writerow({k: (json.dumps(v) if isinstance(v, (list, dict)) else ("" if v is None else v))
                        for k, v in rr.items()})


def sweep_dir(sweep: str, root: Path | None = None) -> Path:
    if not sweep or sweep.startswith("/") or ".." in Path(sweep).parts or Path(sweep).parts[0] == "raw":
        raise ValueError(f"bad sweep name {sweep!r}")
    return Path(root or DEFAULT_ROOT) / sweep


def raw_dir(sweep: str, uid: str, root: Path | None = None) -> Path:
    sweep_dir(sweep, root)  # validates
    return Path(root or DEFAULT_ROOT) / "raw" / sweep / uid


def save_unit(result: dict, sweep: str, root: Path | None = None, sim: D.SimResult | None = None) -> Path:
    """Write the unit JSON (and raw npz if a SimResult is given or held in result["sim"]), each
    atomically. Returns the JSON path."""
    sim = sim if sim is not None else result.get("sim")
    uid = result["unit_id"]
    if sim is not None:   # all parts into a temp dir, then one rename (no partial raw dirs)
        rd = raw_dir(sweep, uid, root)
        rd.parent.mkdir(parents=True, exist_ok=True)
        tmp = rd.with_name(f".{rd.name}.tmp-{os.getpid()}")
        if tmp.exists():
            shutil.rmtree(tmp)
        tmp.mkdir()
        for part in RAW_PARTS:
            D.save_npz(getattr(sim, part), tmp / f"{part}.npz")
        if rd.exists():
            shutil.rmtree(rd)
        os.replace(tmp, rd)
    p = sweep_dir(sweep, root) / "units" / f"{uid}.json"
    write_json({k: v for k, v in result.items() if k != "sim"}, p)
    return p


def load_raw(sweep: str, uid: str, root: Path | None = None) -> D.SimResult:
    """Reload a saved SimResult from its raw npz files."""
    rd = raw_dir(sweep, uid, root)
    return D.SimResult(**{part: D.load_npz(_RAW_CLASSES[part], rd / f"{part}.npz") for part in RAW_PARTS})


# ----------------------------------------------------------------------------- manifest
def _git(*args: str) -> str | None:
    try:
        r = subprocess.run(["git", "-C", str(REPO_ROOT), *args], capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return None
    return r.stdout if r.returncode == 0 else None


def source_hash() -> str:
    """sha256 over the package's .py sources (path + bytes): identifies code that git may not track yet."""
    h = hashlib.sha256()
    pkg = Path(__file__).resolve().parent
    for p in sorted(pkg.glob("*.py")):
        h.update(p.name.encode() + b"\0" + p.read_bytes() + b"\0")
    return h.hexdigest()


def manifest(command: str | None = None, config_hashes: Iterable[str] = (), extra: dict | None = None) -> dict:
    """Provenance record: git revision + dirty flag (untracked files count; results/ excluded), source
    hash, python/numpy/scipy versions, platform, thread env, sweep config hash and command."""
    rev = _git("rev-parse", "HEAD")
    status = _git("status", "--porcelain", "--", ".", ":(exclude)results")
    dirty_paths = [ln[3:] for ln in status.splitlines()] if status is not None else None
    hashes = sorted(set(config_hashes))
    m = {
        "created_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "command": command if command is not None else " ".join([sys.executable, *sys.argv]),
        "cwd": os.getcwd(),
        "git_rev": rev.strip() if rev else None,
        "git_dirty": bool(dirty_paths) if dirty_paths is not None else None,
        "git_dirty_paths": dirty_paths,
        "source_sha256": source_hash(),
        "python": sys.version.split()[0], "numpy": np.__version__, "scipy": scipy.__version__,
        "platform": platform.platform(), "machine": platform.machine(), "cpu_count": os.cpu_count(),
        "thread_env": {k: os.environ.get(k) for k in THREAD_ENV},
        "config_hashes": hashes, "sweep_config_hash": dict_hash(hashes),
    }
    if extra:
        m.update(json_safe(extra))
    return m


# ----------------------------------------------------------------------------- parallel execution
def default_workers() -> int:
    return max(1, min(8, (os.cpu_count() or 2) - 1))


@contextmanager
def thread_env():
    """Temporarily put THREAD_ENV into os.environ (inherited by processes spawned inside the block)."""
    old = {k: os.environ.get(k) for k in THREAD_ENV}
    os.environ.update(THREAD_ENV)
    try:
        yield
    finally:
        for k, v in old.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v


def _worker_init() -> None:
    os.environ.update(THREAD_ENV)  # numpy is already imported here; the inherited env did the real work


def parallel_map(fn: Callable[[Any], Any], items: Iterable[Any], n_workers: int | None = None) -> list:
    """Ordered map over ``items``. n_workers <= 1 runs in-process; otherwise a *spawn* pool whose
    workers start with single-threaded BLAS. ``fn`` must be a picklable module-level function."""
    items = list(items)
    n = default_workers() if n_workers is None else int(n_workers)
    if n <= 1 or len(items) <= 1:
        return [fn(x) for x in items]
    ctx = mp.get_context("spawn")
    with thread_env(), ctx.Pool(processes=min(n, len(items)), initializer=_worker_init) as pool:
        return pool.map(fn, items, chunksize=1)


@dataclass(frozen=True)
class Job:
    """One unit to run (picklable)."""

    unit: C.UnitConfig
    est_cfg: C.EstimatorConfig = dataclasses.field(default_factory=C.EstimatorConfig)
    estimators: tuple[str, ...] = ESTIMATORS
    assumed: tuple[float, float] | None = None
    sweep: str | None = None        # save under results/<sweep>/ when set
    root: str | None = None
    save_raw: bool = True
    allow_main_seeds: bool = False


def run_job(job: Job) -> dict:
    """Run (and optionally save) one Job; returns the JSON-safe result without the SimResult."""
    res = run_unit(job.unit, job.est_cfg, job.estimators, job.assumed,
                   return_sim=bool(job.sweep and job.save_raw), allow_main_seeds=job.allow_main_seeds)
    if job.sweep:
        save_unit(res, job.sweep, Path(job.root) if job.root else None)
    res.pop("sim", None)
    return res


def run_units(jobs: Sequence[Job], n_workers: int | None = None) -> list[dict]:
    """Run many units (ordered results)."""
    return parallel_map(run_job, jobs, n_workers)


def finalize_sweep(results: Sequence[dict], sweep: str, root: Path | None = None, command: str | None = None,
                   extra: dict | None = None) -> dict:
    """Write results/<sweep>/{rows.csv, rows.json, manifest.json} for completed unit results."""
    d = sweep_dir(sweep, root)
    rows = [r for res in results for r in res["rows"]]
    write_rows_csv(rows, d / "rows.csv")
    write_json(rows, d / "rows.json")
    man = manifest(command, [res["config_hash"] for res in results],
                   {"sweep": sweep, "n_units": len(results), "unit_ids": [res["unit_id"] for res in results],
                    "est_config_hashes": sorted({res["est_config_hash"] for res in results}),
                    **(extra or {})})
    write_json(man, d / "manifest.json")
    return man


__all__ = ["ESTIMATORS", "THREAD_ENV", "Job", "run_unit", "fit_and_evaluate", "run_job", "run_units", "fit_estimators",
           "fit_summary", "data_summary", "save_unit", "load_raw", "finalize_sweep", "manifest",
           "parallel_map", "thread_env", "resolve_assumed", "unit_id", "cell_hash", "dict_hash",
           "json_safe", "write_json", "write_rows_csv", "source_hash", "default_workers"]
