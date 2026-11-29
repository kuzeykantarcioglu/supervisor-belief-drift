# Learning from Human Interventions under Changing Supervisor Beliefs

A controlled simulation and theoretical study of whether evolving supervisor beliefs bias reward inference
from human interventions (Stanford CS329H individual project). A falling intervention rate can mean
that the robot improved, that the supervisor came to trust it, or both. We compare stationary (A),
per-round (B), dynamic-belief (C) and belief-oracle (D) intervention models, with prespecified
hypotheses, frozen configurations and paired seeds. All data are synthetic: no human-subject or
robot data are used, and no real-world validation is claimed.

## Results (frozen main run, seeds 0-19; manuscript in `paper/`)
- **H1 (confirmatory): passes, with a small effect.** In the Beta-Bernoulli primary cell, C beats A
  by 0.0063 [0.0034, 0.0095] nats per decision and by 0.75° of reward angle. Decision regret is
  about 1e-4 for every estimator.
- **H3 (confirmatory): passes.** The prespecified margins barely discriminate, though: the same test
  also passes in 33 of 52 cells.
- **H2 (probes, estimation): null on every estimation endpoint.** One raw-NLL interval excludes 0;
  this is a held-out-label artifact.
- **β/c misspecification is the dominant failure mode.** A factor-2 error in the assumed cost moves
  the A, C and D reward estimates by 26-120°. B's per-round intercepts stay within 14°.

Where to find things:
- Frozen record: `results/main/analysis/report.md` and `results/main/figures/` (commit 60a1577).
- Post-audit reporting revisions: `results/main/reporting_r1/` and `results/main/reporting_r2/` (used by the paper; see below).
- Audit: `docs/AUDIT.md`. Design and deviation log: `docs/DESIGN.md` (§9). Theory:
  `docs/IDENTIFIABILITY.md`.

## Setup
Tested with Python 3.13.11 on macOS arm64 (`requires-python >= 3.11` is untested below 3.13). On the tested platform, reruns are bit-identical; on other platforms, expect agreement to within floating-point tolerance. CPU only, no GPU or external services.
```
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-lock.txt   # exact versions of the frozen runs
.venv/bin/python -m pip install -e .                       # the package (src/supervisor_belief_drift)
.venv/bin/python -m pytest -q                              # 238 tests, ~2.5 min
```
Dependencies: numpy, scipy, matplotlib and pytest, pinned in `requirements-lock.txt`.
`pyproject.toml` lists them unpinned. Seeds are fixed: pilot seeds 1000-1009, main seeds 0-19. All
randomness comes from `SeedSequence` streams keyed by seed and component (`src/.../rng.py`).

## Reproduce the paper
Main runs (refused unless `configs/FROZEN.json` matches the code; the code differs from the freeze
after reporting revision R1, so reproduce them at commit 89496dc; times are on an Apple M3 Pro,
10 workers):
```
git checkout 89496dc
.venv/bin/python experiments/run_sweep.py configs/sweep_main.json --main --workers 10                     # ~13 min
.venv/bin/python experiments/run_sweep.py configs/sweep_mismatch.json --main --workers 10                 # ~4 min
.venv/bin/python experiments/run_sweep.py configs/sweep_main.json --main --stage profiles --workers 10    # ~4.5 h
git checkout -
```
Analysis, figures, verification and manuscript numbers, from the saved results at the current commit:
```
.venv/bin/python experiments/analyze.py --main-sweep configs/sweep_main.json --mismatch-sweep configs/sweep_mismatch.json \
    --reporting-revision configs/REPORTING_REVISION_R2.json --out results/main/reporting_r2/analysis
.venv/bin/python experiments/figures.py --analysis results/main/reporting_r2/analysis --main-sweep configs/sweep_main.json \
    --mismatch-sweep configs/sweep_mismatch.json --reporting-revision configs/REPORTING_REVISION_R2.json \
    --out results/main/reporting_r2/figures
.venv/bin/python experiments/verify_reporting_revision.py --frozen results/main/analysis \
    --revision results/main/reporting_r2/analysis --out results/main/reporting_r2
.venv/bin/python experiments/mechanism_diagnostics.py --out results/main/reporting_r2     # needs results/raw (see below)
.venv/bin/python experiments/paper_numbers.py --analysis results/main/reporting_r2/analysis \
    --mechanism results/main/reporting_r2/mechanism.json --out paper/generated
.venv/bin/python experiments/visualize_simulator.py                                         # appendix illustration
cd paper && tectonic main.tex && tectonic supplement.tex   # any LaTeX engine; put the official neurips_2025.sty in paper/ first
```
- Analysis and figures take seconds. They re-verify every input's sha256, and they refuse to
  overwrite the historical `results/main/analysis` and `results/main/figures`.
- Every result number in the manuscript (apart from design constants cited to docs/) is a macro in `paper/generated/numbers.tex` produced by
  `paper_numbers.py`. Every figure is produced by `figures.py`. The appendix simulator illustration
  is produced by `experiments/visualize_simulator.py` (pilot seed).
- Two outputs need the gitignored `results/raw/` directory, which the main runs regenerate:
  - the joint-region panels of `likelihood_profiles.png` (120 grids, 12 MB of
    `results/raw/main/profiles/*.npz`; without them the panel is omitted and the figure manifest says
    so);
  - `mechanism_diagnostics.py` (raw training arrays).
  Each raw file is verified against the committed hashes before it is used. To let graders rebuild
  the figure, ship `results/raw/main/profiles/` in the code .zip.
- The manuscript uses the official `neurips_2025.sty` if it is placed in `paper/`. Otherwise it
  falls back to `paper/neurips_layout_check.sty`, a local stand-in with the same geometry that is
  for page checks only.

## Reporting revisions R1 and R2
R1 is recorded in `configs/REPORTING_REVISION_R1.json` and logged in DESIGN §9. After the post-freeze
audit, on the researcher's instruction, only the reporting code (`analysis.py`, `analyze.py`,
`figures.py`) was changed. It adds the audit's caveats next to the results they qualify, a complete
interval-agreement table and readable figures. No data, fit or profile was recomputed.
- The experimental code hash is unchanged.
- `results/main/reporting_r1/VERIFY.md` confirms that all 53,578 frozen `analysis.json` values and
  all 39 frozen tables are identical.
- R2 (`configs/REPORTING_REVISION_R2.json`) followed the strict rubric audit (`docs/RUBRIC_AUDIT.md`).
  - Changes: figure readability only; `analysis.py` is unchanged, and there are two exploratory
    reporting scripts that read saved data.
  - `results/main/reporting_r2/VERIFY.md` repeats the frozen-number check, and the manuscript uses R2.

## Pilot validation
```
.venv/bin/python experiments/gonogo.py                              # ~22 s
.venv/bin/python experiments/validate_inference.py all --workers 10 # ~6.5 min
.venv/bin/python experiments/theory/verify_identifiability.py       # ~4 min (theory checks)
.venv/bin/python experiments/theory/simulator_rank.py --workers 10  # ~5 min (pilot rank / CRB)
```

## Code provenance
All code in this repository was written for this project; no external code was adapted or copied.
It was written by AI coding agents under the researcher's direction, and the researcher reviews and
approves it (see the manuscript's disclosures). Third-party libraries are used only as dependencies.

See `PROGRESS.md` for the history, `docs/SPEC.md` for the experimental contract and `AGENTS.md` for
the agent instructions.
