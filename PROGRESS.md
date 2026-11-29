# Progress log

The branch is `phase1-foundation`. Nothing has been pushed. Every number in this log comes from code
that was actually run, with the command recorded. All data so far use **pilot seeds 1000-1009**. No
main-seed (0-19) dataset has been generated; `experiment.run_unit` refuses main seeds by default.

## Milestone checklist
- [x] **M0 Audit and design.** `docs/DESIGN.md`, plus the shared interfaces `config.py`, `rng.py`,
  `data.py` and `model.py`. Commit `ed248a0`.
- [x] **M1 Foundation.** Environment, policies, supervisors, simulator, logging, stationary estimator
  and tests. The **go/no-go passes**. Commit `1bf77bb`.
- [x] **M2 Inference.** Estimators A-D, probes, shadow evaluation, leakage, CRN and gradient tests,
  parameter recovery, profiles and optimisation checks on pilot seeds. Commit `1bf77bb`; pilot
  results are committed separately.
- [ ] **M3 Freeze.** The researcher signs off on the [R] items (below), the config is frozen with its
  hash recorded here, then the main sweeps run.
- [~] **M4 Theory.** The draft and its corrections are committed. A second independent review and
  the researcher's own verification are pending.
- [ ] **M5 Results.** Figures, tables, failure analysis and manuscript.

## Reproduce
```
.venv/bin/python -m pytest -q                                      # 97 passed in ~23 s
.venv/bin/python experiments/gonogo.py                             # ~22 s, results/pilot/gonogo/
.venv/bin/python experiments/validate_inference.py all --workers 10   # ~6.5 min, results/pilot/validation/
.venv/bin/python experiments/profiles.py --workers 10              # ~1 min, results/pilot/validation/profiles/
.venv/bin/python experiments/theory/verify_identifiability.py      # ~4 min, output pasted in IDENTIFIABILITY.md §11
```
Environment: Python 3.13.11, NumPy 2.5.5, SciPy 1.18.1 on an Apple M3 Pro (macOS 26.5.1). Raw
arrays are written to `results/raw/`, which is gitignored and regenerable.

## Log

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

## Open questions for the researcher (needed before M3, not before M1/M2)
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
