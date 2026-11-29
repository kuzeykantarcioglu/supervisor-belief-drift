# Progress log

The branch is `phase1-foundation`. Nothing has been pushed. Every number in this log comes from code
that was actually run, with the command recorded. Pilot data use seeds 1000-1009. Main-seed (0-19)
data were generated only after the freeze (M3), through `run_sweep.py --main`.

## Milestone checklist
- [x] **M0 Audit and design.** `docs/DESIGN.md`, plus the shared interfaces `config.py`, `rng.py`,
  `data.py` and `model.py`. Commit `ed248a0`.
- [x] **M1 Foundation.** Environment, policies, supervisors, simulator, logging, stationary estimator
  and tests. The **go/no-go passes**. Commit `1bf77bb`.
- [x] **M2 Inference.** Estimators A-D, probes, shadow evaluation, leakage, CRN and gradient tests,
  parameter recovery, profiles and optimisation checks on pilot seeds. Commit `1bf77bb`; pilot
  results are committed separately.
- [x] **M3 Freeze (2026-11-29).** Decisions 1-9 signed off (DESIGN §0). `configs/FROZEN.json` pins
  main sweep `7e66aeb482f1…10eb`, mismatch sweep `07a458d9ccc5…7313`, code hash
  `6e36e6764938…a97b` and commit `94b0462`. Main-seed runs follow.
- [~] **M4 Theory.** Two adversarial reviews and a verifier pass are done: no errors remain in any
  stated result, and §9 is corrected. A rank/CRB check on the real simulator is done (pilot). The
  Rothenberg (1971) citation (Econometrica 39(3):577-591, doi:10.2307/1913267) is checked:
  bibliographic details against Crossref, the Econometric Society and RePEc; the statement of
  Theorem 1 against the abstract and a secondary summary only, not the full text. The researcher's own verification is pending.
- [~] **M5 Results.** Main, mismatch and profile runs are done on the frozen code. Results commit
  `60a1577`. The analysis, figures and independent audit (`docs/AUDIT.md`) are done, and the
  manuscript outline is in `paper/OUTLINE.md`. Still to do: manuscript prose, plus the open items
  in AUDIT.md, which need the researcher's decision.

## Reproduce
```
.venv/bin/python -m pytest -q                                      # 228 passed in ~2.3 min
.venv/bin/python experiments/gonogo.py                             # ~22 s, results/pilot/gonogo/
.venv/bin/python experiments/validate_inference.py all --workers 10   # ~6.5 min, results/pilot/validation/
.venv/bin/python experiments/profiles.py --workers 10              # ~1 min, results/pilot/validation/profiles/
.venv/bin/python experiments/theory/verify_identifiability.py      # ~4 min, output pasted in IDENTIFIABILITY.md §11
```
# Phase 3 pipeline (pilot smoke; main seeds are refused until configs/FROZEN.json exists)
.venv/bin/python experiments/run_sweep.py configs/sweep_pilot_smoke.json --workers 10
.venv/bin/python experiments/run_sweep.py configs/sweep_pilot_smoke_mismatch.json --workers 10
.venv/bin/python experiments/run_sweep.py configs/sweep_pilot_smoke.json --stage profiles --workers 10
.venv/bin/python experiments/analyze.py --main-sweep configs/sweep_pilot_smoke.json --mismatch-sweep configs/sweep_pilot_smoke_mismatch.json --out results/pilot/smoke/analysis
.venv/bin/python experiments/figures.py --analysis results/pilot/smoke/analysis --main-sweep configs/sweep_pilot_smoke.json --mismatch-sweep configs/sweep_pilot_smoke_mismatch.json --out results/pilot/smoke/figures
.venv/bin/python experiments/theory/simulator_rank.py --workers 10   # ~4-5 min, results/pilot/theory/
.venv/bin/python experiments/visualize_simulator.py                # ~10 s, results/pilot/simulator_viz/
```
```
Environment: Python 3.13.11, NumPy 2.5.5, SciPy 1.18.1 on an Apple M3 Pro (macOS 26.5.1). Raw
arrays are written to `results/raw/`, which is gitignored and regenerable.

## Log

### 2026-11-29 — M5: main runs, analysis, audit
- **Runs.** `run_sweep.py configs/sweep_main.json --main --workers 10` took 753 s. The mismatch
  sweep took 218 s. The profile stage took 11,289 s by the manifest timer and 4 h 33 min by wall
  clock; the timer excludes about 85 min when macOS slept on battery, after which `caffeinate` was
  held for the rest of the run. Exit code 0. The code was clean at 89496dc. The log is in
  `results/main/run_log_2026-11-29.txt`.
- **Analysis.** `analyze.py` (7 s) and `figures.py` (5 s) ran on the main and mismatch sweeps, with
  outputs in `results/main/analysis` and `results/main/figures`.
  - H1, primary cell: A − C NLL is 0.0063 [0.0034, 0.0095] and C − A cosine is 4.7e-4
    [1.8e-4, 7.8e-4]. **PASS** (percentile, BCa and t agree). d_z is 0.88 and 0.66, and the angle
    gain is 0.75°.
  - H3: **PASS** under the IUT, but the margins are non-discriminative: the same test passes in
    33 of 52 cells, including the H1 cell.
  - H2: null on every estimation endpoint. The raw-NLL interval in the H1 cell is an artifact of
    held-out labels that differ between arms (AUDIT F1).
  - Mismatch: when c is wrong, C collapses to A. At c×2, A, C and D reach cosine ≈ −0.5. B stays at
    cosine ≥ 0.97.
- **Audit.** Five auditors plus five adversarial verifiers reviewed the results (`docs/AUDIT.md`).
  - Nothing critical was found. H1, H3, provenance, bit-level determinism and leakage were all
    reproduced independently.
  - The confirmed reporting issues are resolved in the documentation and the outline only. Frozen
    code and report.md are unchanged.
  - DESIGN §1, §3, §6.6 and §9 were corrected or extended.

### 2026-11-28 — M0
- I extracted the submitted plan from `private/` for reference only (macOS Vision OCR). The extract
  is not committed, and `private/` is gitignored.
- The Phase 0 workflow ran six agents: spec audit, simulator prototype, evaluation prototype, theory
  draft, and two adversarial reviews. Their findings are in DESIGN.md §1.

### 2026-11-28 — M1 / M2
**Tests.** `pytest -q` → `97 passed in 22.6s`. This includes the regression tests I added in
`tests/test_hardening.py`. I checked by deliberate mutation that they catch the four cases the code
reviewer showed surviving: H1 level, H3 level, BCa acceleration sign and BCa bias sign.

**Go/no-go (DESIGN §6.4): PASS.** Recency supervisor with α = 0, unlimited budget, no probes,
estimator A with known β = 10 and c = 0.5; 10 pilot seeds per cell. A re-run reproduced the per-seed
CSVs byte-for-byte.

| b0 | mean cosine | min cosine | max angle | converged | permutation null mean [range] |
|---|---|---|---|---|---|
| 0.2 | 0.999808 | 0.999558 | 1.70° | 10/10 | 0.245 [0.224, 0.285] |
| 0.5 | 0.999670 | 0.998943 | 2.64° | 10/10 | 0.362 [0.238, 0.838] |
| 0.8 | 0.999810 | 0.999531 | 1.76° | 10/10 | 0.604 [0.378, 0.872] |

Reference: the equal-weights direction (1,1,1)/√3 has cosine 0.962 with θ\*. Cosine above 0.9 is
therefore a weak bar here, and angles and the permutation null are the informative numbers.

**Recovery on correctly specified recency data.** These are sanity checks, not H1-H3 evidence. Table
in `results/pilot/validation/recovery/tables.txt`.
- C and D: mean angle 0.6-1.3°, excess held-out NLL ≤ 0.0004.
- C's α̂: RMSE 0.010 at α\* = 0.05 and 0.028-0.041 at α\* = 0.3.
- C's b0̂: RMSE 0.02-0.08 at α\* = 0.05 and 0.09-0.14 at α\* = 0.3; 1 in 10 fits hits the bound at
  b0\* = 0.8.
- At α\* = 0, α̂ = 0 exactly in 3-7 of 10 fits, and α̂ ≤ 2e-3 always. A and C agree: held-out
  ΔNLL ≤ 1e-3 and angle ≤ 0.68°.
- Under drift, A has mean angle 2.4-3.9° and excess NLL 0.009-0.022; B has 1.3-1.6° and
  0.005-0.013. The stationary bias is real but small in cosine units (≈ 0.0025).
- Budget 3: 37% of decisions are ineligible. C's angle rises from 1.2° to 1.45°; A's reaches 4.3°.

**Optimisation and profiles.**
- 64 starts never change the optimum chosen from 16; the largest change is 2.6e-4°.
- Smoothing never finds a lower objective. In 8-20% of fits it stops at a worse kink, by up to
  0.22 nats.
- Anti-aligned local modes are at least 500 nats worse, and no selected fit has cosine < 0.
- Probes change the observed information and profiles negligibly at α\* = 0.05, b0\* = 0.2: SE of α
  is 0.0097 without probes and 0.0102 with them.

**Generator diagnostics.** Autonomous success rises over rounds from 0.05 to 0.97. Under recency
α = 0.05, b0 = 0.2 the belief rises from 0.32 to 0.94. Under Beta-Bernoulli s = 2 it rises only from
0.44 to 0.73. The b0 = 0.2 and b0 = 0.8 conditions share 88% of episodes at α = 0.05 and 97% at
α = 0.3, because of outcome feedback under common random numbers.

**Integrator decisions.** All are logged in DESIGN §9.
- Fatigue κ is 0.05, not 0.5. At κ = 0.5 the threshold supervisor stopped intervening from round 3
  on. I chose 0.05 from generator-only pilot rates, before any fit.
- The progress feature is clipped to [−1, 1].
- The belief-prior statement in DESIGN is corrected.
- The `perm_null` RNG stream is registered.

**Known limitations, to report.**
- `converged` uses an infinity-norm Clarke residual, which depends on parameter scale. A handful of
  fits near α = 0 show residuals up to 0.5 despite Newton decrements ≤ 2e-4 nats.
- One unexplained observation: in one cell, the spread of b0̂ across seeds is about 3× smaller than
  its standard error. A label-only parametric bootstrap matches the standard error, so this is
  chance or outcome feedback. More seeds were not run.
- Paired statistics pair by position. The Phase 3 analysis must assert seed alignment.

**Theory.** All nine findings from the first review are fixed. The draft adds a three-feature
extension (Theorems 3-4, Proposition 10) and a "Relation to the simulator" section. A second
independent review is pending.

### 2026-11-28 — Phase 3 infrastructure and theory review
- **Pipeline** (commit `e7bf244`): sweeps, freeze guard, resumable runner, provenance-verified
  analysis, and figures generated from saved results. An independent review found 1 high, 4 medium
  and 8 low issues. All were fixed, and a verifier confirmed each fix with a break attempt.
  `pytest` → `150 passed in 57.9s`. The pilot smoke run (seeds 1000-1002) works end to end: data
  51 s, fits 54 s, mismatch 33 s, profiles 7.5 min. Estimated main run: about 62 min, 47 of them
  for profiles.
- **Residual low-severity gaps (documented, not fixed):**
  - A deliberately forged `meta.json` hash together with corrupted raw data is accepted.
  - Pilot analyses do not check the code hash; main seeds do, through FROZEN.json.
  - A `--skip-optional` run reports an empty sensitivity section without saying it was skipped.
- **Theory.** The second adversarial review found no errors in any theorem, proposition, lemma or
  corollary, including the three-feature results. It found stale and overclaimed text in §9, an
  incomplete Counterexample 2, and some wording issues. All are fixed. The verifier found one
  remaining overclaim (CRB spread), which I corrected: belief-parameter spread exceeds the CRB by
  18-31% in 5 of 32 rows.
- **Simulator rank/CRB (numerical evidence, pilot).**
  - All 480 realised designs are full rank (4), with no near-ties.
  - The CRB matches the observed-information SEs within 1.8% (θ), 3.2% (b0) and 5.2% (α).
  - Probes change the CRB SEs by at most ±7%, and the fresh-state control reproduces this. Probes
    add essentially no information beyond the state substitution.

### 2026-11-29 — Researcher conditions, decision 9, profile optimisation fix (pre-freeze)
- **Sign-off.** Decisions 1-8 (with conditions) and decision 9 (with profile conditions) are approved
  and recorded in DESIGN §0 (conditions 1-12). The open questions below are therefore answered.
- **Conditions implemented and adversarially verified** (two independent verifiers, break attempts on
  pilot seeds 1000-1005, every condition SATISFIED):
  - shadow labels cannot reach training, beliefs or fits (80/80 attack runs bit-identical);
  - autonomous counterfactual success (`trace.ep_autonomous_*`, re-derived independently with 0
    mismatches) reported apart from executed (assisted) success, with the confound discussed;
  - regret under the true reward;
  - decision rules, levels, margins, cells and grids unchanged from 8bdf702;
  - effect sizes (angle difference, Cohen's dz, relative NLL) on the hypothesis's own resamples;
  - fresh-state control labelled exploratory;
  - percentile/BCa/t disagreement table;
  - profile edge flags (grid truncation vs parameter boundary) and likelihood-ratio limitations.
- **Profile optimisation fix (condition 11).** The verifiers found that the single-warm-start profile
  missed θ optima: on 42 pilot smoke profiles it was off by up to 0.06 nats at contour or minimum
  points, the grid minimum was beaten in 3, one joint-95% membership changed, and far points were off
  by up to 498 nats. It is replaced by a multi-start continuation profile (DESIGN §6.6 and §9). The
  independent 11-direction final check on the clean smoke rerun gives a largest improvement at
  contour or minimum points of 4.8e-5 nats over all 42 profiles, and 0 membership changes. Two far
  points stay flagged: 0.57 nats at deviance 916, and 0.002 nats at deviance 1184.
- **Clean smoke rerun from empty** (pilot seeds 1000-1002; a pipeline check, not evidence). Main
  sweep 110 s, mismatch 33 s, profiles 2065 s (462 s per profile), analysis and figures a few
  seconds. H1 passes on percentile and BCa but not t (fragile). H3 passes.
- **Pilot simulator illustrations** are in `results/pilot/simulator_viz/` (`experiments/visualize_simulator.py`):
  trajectories with interventions, frozen-policy probe rounds, a per-step timeline, shadow
  episodes. While drawing them I found that about 5% of interventions execute WAIT (a limitation,
  DESIGN §9).
- `pytest` → `228 passed in 137.24s`.
- **Re-estimated main run** (10 workers): data about 6.5 min, fits about 7 min, mismatch about 4 min,
  profiles about 3.6 h (280 × 462 s).

## Open questions for the researcher (answered 2026-11-28/29; DESIGN §0)
These are the [R] items in DESIGN.md. Each already has a recommended default.
1. **Held-out construct:** shadow observation-only probe episodes (DESIGN §5.1)?
2. **H1 primary cell:** Beta-Bernoulli s = 2 with m0 = 0.5 (uniform prior) and the **no-probe**
   arm?
3. **Outcome and intervention mechanics:** executed success with interventions included, and a
   single-step override?
4. **Budget levels:** unlimited (primary), 6 and 3? **b0 levels:** 0.2 and 0.8?
5. **Estimator B:** fixed σ_γ = 1, with σ_γ ∈ {0.3, 3} as sensitivity?
6. **H3:** recency α = 0 with b0 ∈ {0.2, 0.8}, both cells required to pass?
7. **Interval method:** percentile primary, with BCa and t as sensitivity?
8. **"Recovery decision regret":** normalised regret of the greedy action under θ̂, over all held-out
   states and over recovery states. Is that what you meant?
9. **Profile grid for the H2 likelihood profiles** (DESIGN §6.6) and the other §6.6 conventions:
   H2 cells, margin-calibration cells, sensitivity scope and the directional-bias definition.

**After sign-off:** freeze (commit FROZEN.json with sweep and code hashes) → main and mismatch sweeps
and profiles (about 4 h) → analysis and figures → audit → manuscript.
