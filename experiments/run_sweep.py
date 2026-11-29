"""Run one Phase 3 sweep: simulate (or reuse) datasets, fit every fit group, collect rows; or run its
separate likelihood-profile stage.

Usage::

    .venv/bin/python experiments/run_sweep.py configs/sweep_pilot_smoke.json --workers 10
    .venv/bin/python experiments/run_sweep.py configs/sweep_pilot_smoke_mismatch.json --workers 10
    .venv/bin/python experiments/run_sweep.py configs/sweep_pilot_smoke.json --stage profiles --workers 10
    .venv/bin/python experiments/run_sweep.py configs/sweep_main.json --dry-run      # hashes + counts only
    .venv/bin/python experiments/run_sweep.py --write-configs                        # regenerate configs/*.json

Behaviour
  * ``--stage fits`` (default), two phases, each a spawn process pool (``experiment.parallel_map``, at
    most 10 workers, one BLAS thread each): (1) datasets: reuse a valid raw dataset from the sweep's
    ``data_sweep`` (the mismatch sweep reads the main sweep's data), else from its own raw dir, else
    simulate and save; (2) fits: one job per (fit group, dataset), each loading the saved raw arrays.
  * ``--stage profiles`` (sweeps with a ``profiles`` spec, i.e. the main sweeps): H2 likelihood
    profiles of C over (b0, alpha) with theta re-optimised, from the saved raw data and matched C
    fits (DESIGN §6.2). It first verifies the fit stage's outputs (``sweeps.load_verified``).
    Outputs: ``results/raw/<out>/profiles/`` (full grids) and ``results/<out>/profiles/``.
  * Integrity: raw arrays are re-hashed (``sweeps.sim_hash``) every time they are loaded and refused
    if they differ from the hash recorded when they were written.
  * Resumable: a dataset is reused when its raw ``meta.json`` matches the unit-config hash and the
    resume key (``sweeps.resume_key``: compute code + numpy/scipy versions); a fit / profile is
    skipped when its file exists with the same job hash, resume key and dataset hash. Every file is
    written atomically (temp file / temp dir + rename); the manifest, which records the sha256 of
    every compact output, is written last, so an interrupted run is detected by the analysis.
    Just re-run the same command.
  * Outputs: raw arrays, dataset records and full fit JSONs under ``results/raw/<out>/``
    (gitignored); ``results/<out>/{rows.csv, rows.json, datasets.json, manifest.json}``.

Freeze guard and procedure (DESIGN.md header, §8 M3)
  Main seeds (0-19) are refused unless ALL of the following hold (``sweeps.freeze_guard``):
    (a) ``--main`` is passed and the sweep does not write under ``results/pilot/``;
    (b) ``configs/FROZEN.json`` is tracked by git and byte-identical to its HEAD version
        (``git ls-files --error-unmatch``, ``git show HEAD:configs/FROZEN.json``);
    (c) it lists this sweep's expanded-plan hash under "sweep_hashes";
    (d) its "compute_source_sha256" equals ``sweeps.freeze_code_hash()`` at run time: ALL package
        sources plus experiments/{run_sweep,analyze,figures}.py, so any code change after the freeze
        is refused, committed or not;
    (e) its "git_commit" (the commit holding the frozen code) is HEAD, or an ancestor of HEAD whose
        diff to HEAD touches only ``sweeps.FREEZE_ALLOWED_AFTER`` (FROZEN.json itself, PROGRESS.md,
        README.md, docs/, paper/, results/);
    (f) the git working tree outside ``results/`` is clean.
  Pilot-seed sweeps (1000-1009) run without ``--main`` and only under ``results/pilot/``; ``--main``
  with pilot seeds is refused, and sweeps mixing seed sets are refused. ``--write-configs`` refuses
  to overwrite any config that is frozen (marked "frozen": true, named in FROZEN.json
  "config_files", or whose hash FROZEN.json lists).

  Procedure, performed by the researcher or on the researcher's explicit instruction (agents must
  not create FROZEN.json unprompted):
    1. Sign off every [R] item in docs/DESIGN.md (or change it, logging the change in §9) and record
       the sign-off in PROGRESS.md.
    2. If any default changed, regenerate the configs: ``run_sweep.py --write-configs``; review the
       diff of configs/*.json. Optionally set "frozen": true in the reviewed files (the flag is
       excluded from the hash).
    3. Commit all code and configs (commit X). The tree must be clean.
    4. Get the hashes: ``run_sweep.py configs/sweep_main.json --dry-run`` and the same for
       configs/sweep_mismatch.json. Each prints the sweep hash, the code hash
       (``freeze_code_hash``) and HEAD (= X). The sweep hash covers the expanded plan, including
       every config.py default and the profile grid.
    5. Write configs/FROZEN.json, e.g.
       {"sweep_hashes": {"main": "<hash>", "mismatch": "<hash>"},
        "compute_source_sha256": "<code hash>", "git_commit": "<X>",
        "config_files": ["configs/sweep_main.json", "configs/sweep_mismatch.json"],
        "frozen_by": "<researcher>", "date": "YYYY-MM-DD", "note": "[R] items signed off; see PROGRESS.md"}
       record the hashes in PROGRESS.md (M3) and commit FROZEN.json + PROGRESS.md (commit Y, child
       of X). ``--dry-run`` must now say "would run" with ``--main``.
    6. Run ``run_sweep.py configs/sweep_main.json --main --workers 10``, then
       ``run_sweep.py configs/sweep_main.json --main --stage profiles --workers 10``, then
       ``run_sweep.py configs/sweep_mismatch.json --main --workers 10`` (mismatch reuses main's data).
    7. Any later change to a config, a config.py default, the package or the pipeline scripts makes
       the guard refuse (hash or code mismatch); re-freezing is a logged deviation.
"""
from __future__ import annotations

import os

for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
           "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_k, "1")       # before numpy is imported (same values as experiment.THREAD_ENV)

import argparse  # noqa: E402
import dataclasses  # noqa: E402
import hashlib  # noqa: E402
import json  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from collections import Counter  # noqa: E402
from pathlib import Path  # noqa: E402

from supervisor_belief_drift import experiment as X  # noqa: E402
from supervisor_belief_drift import sweeps as S  # noqa: E402


def _atomic_csv(rows: list[dict], path: Path) -> None:
    tmp = path.with_name(f".{path.name}.tmp-{os.getpid()}")
    X.write_rows_csv(rows, tmp)
    os.replace(tmp, path)


def compact_dataset(rec: dict) -> dict:
    """Dataset record for results/<out>/datasets.json (drops nothing the analysis/figures need)."""
    keep = ("data_id", "cell", "roles", "seed", "master_entropy", "config_hash", "cell_hash", "data_hash",
            "data_source", "unit_config", "summary", "belief_true", "outcome", "ep_is_probe", "ep_round", "ep_n_interventions",
            "ep_budget_hit", "ep_autonomous_success", "episode_digest", "round_stats", "matched_prefix", "feature_gap")
    return {k: rec[k] for k in keep if k in rec}


def _guard_fields(guard: dict) -> dict:
    return {"main_seeds": guard["main"], "frozen_file": guard.get("frozen_file"),
            "freeze_code_sha256": S.freeze_code_hash(), "frozen_git_commit": guard.get("frozen_git_commit"),
            "resume_key": S.resume_key(), "compute_source_sha256": S.compute_source_hash()}


def _history(path: Path, man: dict, keys: tuple[str, ...]) -> list[dict]:
    prev = []
    if path.exists():
        try:
            prev = json.loads(path.read_text()).get("run_history", [])
        except (OSError, json.JSONDecodeError):
            prev = []
    return prev + [{k: man.get(k) for k in keys}]


def dry_run(sw: S.Sweep, *, main_flag: bool, root: Path | None, include_optional: bool) -> dict:
    """Never generates data: report the hashes and what the guard would decide."""
    h = S.sweep_hash(sw)
    try:
        S.freeze_guard(sw, main_flag=main_flag)
        verdict = "would run"
    except PermissionError as e:
        verdict = f"would REFUSE: {e}"
    datas, fits = S.expand(sw, root=root, include_optional=include_optional)
    prof = S.expand_profiles(sw, root=root)
    head = X._git("rev-parse", "HEAD")
    print(f"sweep {sw.name!r} -> results/{sw.out}  hash {h}  seeds {list(sw.seeds)}")
    print(f"  {len(sw.cells)} cells, {len(datas)} datasets, {len(fits)} fit jobs "
          f"({dict(Counter(t.fit_name for t in fits))}), {len(prof)} profile jobs")
    print(f"  code hash (freeze_code_hash) {S.freeze_code_hash()}  HEAD {head.strip() if head else None}")
    print(f"  freeze guard{' (--main)' if main_flag else ''}: {verdict}")
    return {"sweep_hash": h, "n_datasets": len(datas), "n_fits": len(fits), "n_profiles": len(prof), "guard": verdict}


def run_fits(sw: S.Sweep, config: Path, guard: dict, *, workers: int, root: Path | None, include_optional: bool,
             command: str) -> dict:
    stored = json.loads(Path(config).read_text()).get("sweep_hash")
    if stored is not None and stored != guard["sweep_hash"]:
        print(f"WARNING: {config} stores sweep_hash {stored[:12]} but the expanded plan hashes to "
              f"{guard['sweep_hash'][:12]} (config.py defaults or builders changed; regenerate with --write-configs)")
    datas, fits = S.expand(sw, root=root, include_optional=include_optional, allow_main_seeds=guard["main"])
    print(f"sweep {sw.name!r} -> results/{sw.out}  hash {guard['sweep_hash']}  seeds {list(sw.seeds)}")
    print(f"  {len(sw.cells)} cells, {len(datas)} datasets, {len(fits)} fit jobs "
          f"({dict(Counter(t.fit_name for t in fits))})")
    if sw.label:
        print(f"  label: {sw.label}")

    t0 = time.perf_counter()
    recs = X.parallel_map(S.run_data_task, datas, workers)
    t_data = time.perf_counter() - t0
    how = Counter("skipped" if r["skipped"] else r["data_source"].split(":")[0] for r in recs)
    print(f"  data phase: {t_data:.1f} s  {dict(how)}")
    by = {r["data_id"]: r for r in recs}
    fits = [dataclasses.replace(t, raw_path=by[t.data_id]["raw_dir"], data_hash=by[t.data_id]["data_hash"])
            for t in fits]

    t1 = time.perf_counter()
    stat = X.parallel_map(S.run_fit_task, fits, workers)
    t_fit = time.perf_counter() - t1
    n_skip = sum(s["skipped"] for s in stat)
    fit_cpu = sum(s["seconds"] for s in stat)
    print(f"  fit phase: {t_fit:.1f} s  ran {len(stat) - n_skip}, skipped {n_skip}  (worker-seconds {fit_cpu:.0f})")

    rows, drecs = S.collect(sw, fits, datas, root)
    d = X.sweep_dir(sw.out, root)
    d.mkdir(parents=True, exist_ok=True)
    _atomic_csv(rows, d / "rows.csv")
    S.atomic_write_json(rows, d / "rows.json")
    S.atomic_write_json([compact_dataset(r) for r in drecs], d / "datasets.json", indent=None)
    data_secs = [r.get("data_seconds", 0.0) for r in recs if not r["skipped"]]
    man = X.manifest(command, [r["config_hash"] for r in drecs], {
        "stage": "fits", "sweep": sw.name, "label": sw.label, "out": sw.out, "data_sweep": sw.data_sweep,
        "sweep_hash_expanded_plan": guard["sweep_hash"], **_guard_fields(guard), "config_file": str(config),
        "config_file_sha256": hashlib.sha256(Path(config).read_bytes()).hexdigest(), "seeds": list(sw.seeds),
        "include_optional": include_optional, "workers": workers,
        "n_datasets": len(datas), "n_fits": len(fits), "n_rows": len(rows),
        "data_phase": {"wall_s": t_data, "counts": dict(how), "worker_s_new": sum(data_secs)},
        "fit_phase": {"wall_s": t_fit, "ran": len(stat) - n_skip, "skipped": n_skip, "worker_s_new": fit_cpu},
        "data_sources": dict(Counter(r["data_source"].split(":")[0] for r in drecs)),
        "files": {fn: S.file_sha256(d / fn) for fn in S.OUTPUT_FILES},
    })
    man["run_history"] = _history(d / "manifest.json", man, (
        "created_utc", "command", "git_rev", "git_dirty", "compute_source_sha256", "resume_key",
        "sweep_hash_expanded_plan", "workers", "data_phase", "fit_phase"))
    S.atomic_write_json(man, d / "manifest.json")      # last: it vouches for the files above
    print(f"  wrote {d}/rows.csv ({len(rows)} rows), datasets.json, manifest.json; total "
          f"{time.perf_counter() - t0:.1f} s")
    return man


def run_profiles(sw: S.Sweep, config: Path, guard: dict, *, workers: int, root: Path | None, command: str) -> dict:
    if sw.profiles is None:
        raise S.ProvenanceError(f"sweep {sw.name!r} defines no profiles stage")
    S.load_verified(sw, root)        # the fit stage must be complete and match this config
    datas, _ = S.expand(sw, root=root, include_optional=False, allow_main_seeds=guard["main"])
    need = {t.data_id for t in S.expand_profiles(sw, root=root)}
    datas = [t for t in datas if t.data_id in need]
    tasks = S.expand_profiles(sw, root=root, allow_main_seeds=guard["main"])
    print(f"sweep {sw.name!r} profiles -> results/{sw.out}/profiles  hash {guard['sweep_hash']}")
    print(f"  {len(tasks)} profile jobs: {len(sw.profiles.cells)} cells x {len(sw.seeds)} seeds, grid "
          f"{len(sw.profiles.b0_grid)} b0 x {len(sw.profiles.alpha_grid)} alpha")
    t0 = time.perf_counter()
    recs = X.parallel_map(S.run_data_task, datas, workers)     # verifies the raw arrays (all skipped)
    by = {r["data_id"]: r for r in recs}
    if not all(r["skipped"] for r in recs):
        raise S.ProvenanceError("profile stage needed to (re)create datasets; rerun the fit stage first")
    tasks = [dataclasses.replace(t, raw_path=by[t.data_id]["raw_dir"], data_hash=by[t.data_id]["data_hash"])
             for t in tasks]
    stat = X.parallel_map(S.run_profile_task, tasks, workers)
    wall = time.perf_counter() - t0
    n_skip = sum(s["skipped"] for s in stat)
    cpu = sum(s["seconds"] for s in stat)
    print(f"  profile phase: {wall:.1f} s  ran {len(stat) - n_skip}, skipped {n_skip}  (worker-seconds {cpu:.0f})")
    profs = S.collect_profiles(tasks, {k: v["data_hash"] for k, v in by.items()})
    d = X.sweep_dir(sw.out, root) / "profiles"
    S.atomic_write_json(profs, d / "profiles.json", indent=None)
    man = X.manifest(command, [], {
        "stage": "profiles", "sweep": sw.name, "label": sw.label, "out": sw.out, "data_sweep": sw.data_sweep,
        "sweep_hash_expanded_plan": guard["sweep_hash"], "profile_plan_hash": S.profile_plan_hash(sw),
        **_guard_fields(guard), "config_file": str(config), "seeds": list(sw.seeds), "workers": workers,
        "n_profiles": len(tasks), "profile_spec": sw.profiles.to_dict(),
        "profile_phase": {"wall_s": wall, "ran": len(stat) - n_skip, "skipped": n_skip, "worker_s_new": cpu},
        "files": {fn: S.file_sha256(d / fn) for fn in S.PROFILE_FILES},
    })
    man["run_history"] = _history(d / "manifest.json", man, (
        "created_utc", "command", "git_rev", "git_dirty", "resume_key", "sweep_hash_expanded_plan",
        "workers", "profile_phase"))
    S.atomic_write_json(man, d / "manifest.json")
    print(f"  wrote {d}/profiles.json ({len(profs)} records), manifest.json")
    return man


def run(config: Path, *, main_flag: bool, workers: int, root: Path | None, include_optional: bool,
        dry_run_only: bool, command: str, stage: str = "fits") -> dict:
    sw = S.load_sweep(config)
    if dry_run_only:
        return dry_run(sw, main_flag=main_flag, root=root, include_optional=include_optional)
    guard = S.freeze_guard(sw, main_flag=main_flag)
    workers = max(1, min(int(workers), S.MAX_WORKERS))
    if stage == "profiles":
        return run_profiles(sw, config, guard, workers=workers, root=root, command=command)
    return run_fits(sw, config, guard, workers=workers, root=root, include_optional=include_optional, command=command)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("config", nargs="?", type=Path, help="sweep JSON (configs/*.json)")
    ap.add_argument("--main", action="store_true", help="required for main seeds (with a committed FROZEN.json)")
    ap.add_argument("--stage", choices=("fits", "profiles"), default="fits",
                    help="fits: datasets + fits (default); profiles: H2 likelihood profiles from saved fits")
    ap.add_argument("--workers", type=int, default=10, help=f"process workers (<= {S.MAX_WORKERS})")
    ap.add_argument("--root", type=Path, default=None, help="results root (default <repo>/results)")
    ap.add_argument("--skip-optional", action="store_true", help="skip optional (sensitivity) fit groups")
    ap.add_argument("--dry-run", action="store_true",
                    help="print the sweep hash, code hash, HEAD, job counts and the freeze-guard verdict; "
                         "generates nothing")
    ap.add_argument("--write-configs", action="store_true", help="regenerate configs/*.json from sweeps.py")
    a = ap.parse_args(argv)
    try:
        if a.write_configs:
            for p in S.write_default_configs():
                print(f"wrote {p}  hash {S.sweep_hash(S.load_sweep(p))}")
            return 0
        if a.config is None:
            ap.error("config is required")
        run(a.config, main_flag=a.main, workers=a.workers, root=a.root, include_optional=not a.skip_optional,
            dry_run_only=a.dry_run, command=" ".join([sys.executable, *sys.argv]), stage=a.stage)
    except (PermissionError, S.ProvenanceError, S.DataIntegrityError) as e:
        print(f"REFUSED: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
