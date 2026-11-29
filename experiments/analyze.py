"""Analyse saved Phase 3 sweep results (DESIGN.md §6): H1/H2/H3, H2 companions, mismatch grid,
exploratory tables.

Reads results/<out>/{rows.json, datasets.json, manifest.json} of the main sweep (and optionally the
mismatch sweep) and results/<out>/profiles/ (the main sweep's profile stage), as written by
experiments/run_sweep.py, ONLY through ``sweeps.load_verified`` / ``verify_linked`` /
``load_verified_profiles``: the analysis refuses (exit code 2) unless the saved results are exactly
what the CURRENT configs plan (expanded-plan hash, file sha256, the planned row and dataset sets,
the mismatch sweep's data link and, for main seeds, the freeze). Writes analysis.json, report.md and
tables/*.csv into ``--out`` (swapped in as a whole; no stale files). Every section is labelled
confirmatory / prespecified-estimation / core-post-plan / exploratory, and pilot-seed inputs are
labelled as such in every output. Nothing is simulated or fit.

``--n-boot`` other than the prespecified 10,000 is refused for main seeds unless
``--exploratory-nboot`` is given; any non-prespecified value labels every output EXPLORATORY.

Usage::

    .venv/bin/python experiments/analyze.py --main-sweep configs/sweep_pilot_smoke.json \\
        --mismatch-sweep configs/sweep_pilot_smoke_mismatch.json --out results/pilot/smoke/analysis
"""
from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

from supervisor_belief_drift import analysis as AN
from supervisor_belief_drift import config as C
from supervisor_belief_drift import experiment as X
from supervisor_belief_drift import stats
from supervisor_belief_drift import sweeps as S


def load_inputs(main_cfg: Path, mm_cfg: Path | None, root: Path | None, *, profiles: bool,
                frozen_path: Path = S.FROZEN_PATH) -> dict:
    """Verified inputs of an analysis (raises sweeps.ProvenanceError on any mismatch)."""
    msw = S.load_sweep(main_cfg)
    mv = S.load_verified(msw, root, frozen_path=frozen_path)
    out = {"main_sweep": msw, "main": mv, "mm_sweep": None, "mm": None, "profiles": None,
           "profiles_status": "computed", "files": dict(mv["files"]),
           "sweep_hashes": {"main": mv["sweep_hash"]}}
    if mm_cfg:
        mm = S.load_sweep(mm_cfg)
        mmv = S.load_verified(mm, root, frozen_path=frozen_path)
        S.verify_linked(msw, mv, mm, mmv)
        out.update(mm_sweep=mm, mm=mmv)
        out["files"].update(mmv["files"])
        out["sweep_hashes"]["mismatch"] = mmv["sweep_hash"]
    if msw.profiles is None:
        out["profiles_status"] = "the main sweep defines no profile stage"
    elif not profiles:
        out["profiles_status"] = "NOT RUN (--no-profiles): the prespecified H2 profile companion is missing"
    else:
        pv = S.load_verified_profiles(msw, mv, root, frozen_path=frozen_path)
        out["profiles"] = pv
        out["files"].update(pv["files"])
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--main-sweep", type=Path, required=True, help="main sweep config (its out dir is read)")
    ap.add_argument("--mismatch-sweep", type=Path, default=None, help="mismatch sweep config (optional)")
    ap.add_argument("--out", type=Path, required=True, help="output directory for the analysis")
    ap.add_argument("--root", type=Path, default=None, help="results root (default <repo>/results)")
    ap.add_argument("--n-boot", type=int, default=stats.N_BOOT,
                    help=f"bootstrap resamples (prespecified {stats.N_BOOT}; other values are exploratory)")
    ap.add_argument("--exploratory-nboot", action="store_true",
                    help="allow a non-prespecified --n-boot on main seeds (outputs labelled EXPLORATORY)")
    ap.add_argument("--no-profiles", action="store_true",
                    help="analyse without the profile stage (the report lists the H2 profile companion as missing)")
    a = ap.parse_args(argv)
    t0 = time.perf_counter()
    try:
        msw = S.load_sweep(a.main_sweep)
        is_main = bool(set(msw.seeds) & set(C.MAIN_SEEDS))
        if a.n_boot != stats.N_BOOT and is_main and not a.exploratory_nboot:
            raise PermissionError(f"--n-boot {a.n_boot} differs from the prespecified {stats.N_BOOT} on main seeds; "
                                  "pass --exploratory-nboot to run it as a labelled exploratory analysis")
        inp = load_inputs(a.main_sweep, a.mismatch_sweep, a.root, profiles=not a.no_profiles)
        mv, mmv, pv = inp["main"], inp["mm"], inp["profiles"]
        res = AN.analyze(mv["rows"], mv["datasets"], mmv["rows"] if mmv else None, mmv["datasets"] if mmv else None,
                         seeds=msw.seeds, n_boot=a.n_boot, profiles=pv["records"] if pv else None,
                         profiles_status=inp["profiles_status"])
    except (S.ProvenanceError, PermissionError, ValueError) as e:
        print(f"REFUSED: {e}", file=sys.stderr)
        return 2
    res["inputs"] = {"main_config": str(a.main_sweep), "mismatch_config": str(a.mismatch_sweep or ""),
                     "sweep_hashes": inp["sweep_hashes"], "files_sha256": inp["files"],
                     "profiles_status": inp["profiles_status"], "planned_seeds": list(msw.seeds)}
    res["manifest"] = X.manifest(" ".join([sys.executable, *sys.argv]), [], {"analysis_seconds": time.perf_counter() - t0})
    try:
        paths = AN.write_outputs(res, a.out)
    except PermissionError as e:
        print(f"REFUSED: {e}", file=sys.stderr)
        return 2
    print(f"label: {res['label'] or '(none)'}; seeds {res['seeds']}; rows main {res['n_rows']['main']}, "
          f"mismatch {res['n_rows']['mismatch']}; profiles: {inp['profiles_status']}")
    sec = res["sections"]
    r = sec["H1_primary"]["result"]
    e = r["endpoints"]
    print(f"[confirmatory] H1 {r['cell']}: pass={r['pass']} (bca {r['pass_bca']}, t {r['pass_t']}, fragile "
          f"{r['fragile']}); dNLL {e['nll']['mean']:.5f} [{e['nll']['pct_lo']:.5f}, {e['nll']['pct_hi']:.5f}]; "
          f"dcos {e['cos']['mean']:.2e} [{e['cos']['pct_lo']:.2e}, {e['cos']['pct_hi']:.2e}]")
    r = sec["H3"]["result"]
    print(f"[confirmatory] H3 {r['cells']}: pass={r['pass']} (bca {r['pass_bca']}, t {r['pass_t']})")
    print(f"wrote {len(paths)} files to {a.out} in {time.perf_counter() - t0:.1f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
