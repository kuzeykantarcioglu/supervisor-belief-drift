# Manuscript outline (NeurIPS style) — organised around the actual findings

Status: DRAFT outline written after the frozen main run (configs/FROZEN.json, code at 89496dc,
results committed in 60a1577). All numbers are from `results/main/analysis/report.md` and
`results/main/analysis/tables/*.csv` (20 paired seeds, 10,000 paired-seed bootstrap resamples,
95% percentile intervals unless stated). Category labels follow DESIGN §1: **[confirmatory]**,
**[prespecified-estimation]**, **[core-post-plan]**, **[exploratory]**. The independent audit
(docs/AUDIT.md) has been folded in; numbers marked "(audit)" were recomputed by the auditors from
the committed results and are not in report.md.

Working title: *When the supervisor changes its mind: learning rewards from interventions under
drifting supervisor beliefs (a synthetic study)*

---

## 0. One-paragraph story (what the data support)

In a synthetic pushing task with a logit intervention model, modelling the supervisor's belief
drift (estimator C) beats a stationary model (A) in held-out intervention log-loss and reward
direction under the prespecified misspecified Beta-Bernoulli supervisor (H1 passes), but the gain is
small in absolute terms (0.006 nats/decision, about 1.9% relative; 0.75° of reward angle) and has
no measurable decision consequence (recovery regret ~1e-4 for every estimator). When belief is
truly constant, C costs almost nothing (H3 passes), but the prespecified margins turn out to be too
wide to discriminate: drifting cells with clear C-over-A effects also fall inside them, so H3 is weak
evidence. Frozen-policy probes (H2) do not measurably improve the reward or belief estimates at
equal data budgets on any estimation endpoint (the one raw-NLL interval that excludes zero is a
held-out-label artifact, see §7.3); if anything the α estimate is slightly looser with probes. The dominant failure mode
is not belief drift but misspecified rationality β or threshold c: a 2× error in c sends A, C and
even the belief oracle D to negative cosine, while the flexible per-round model B stays above 0.97.
The theoretical contribution is a population identifiability result for (θ, b0, α) in a
two-feature special case and its three-feature extension (docs/IDENTIFIABILITY.md).

## 1. Introduction
- Motivation: interventions/corrections as reward signal (HG-DAgger, intervention-based IL, Bayesian
  inverse models of human corrections). Supervisors' trust/beliefs about the robot change with the
  robot's observed successes; a stationary intervention model confounds belief change with reward.
- Question: does modelling belief drift improve reward recovery from interventions, when is the
  belief rate identifiable, and do diagnostic probes help?
- Contributions (stated at the strength the evidence supports):
  1. A simulator and a four-estimator comparison (A stationary, B per-round offset, C recency
     dynamics, D belief oracle) with prespecified hypotheses, frozen configs and paired seeds.
  2. Identifiability conditions (local and global, with counterexamples) for (θ, b0, α).
  3. Empirical findings: small but reliable H1 gain; H3 equivalence with non-discriminative
     margins; null H2; β/c misspecification dominates belief misspecification.
  4. Honest negative results and a reproducible pipeline (freeze guard, resume keys, audit).

## 2. Related work
- Learning from interventions / corrections (HG-DAgger, IWR, Sirius-type, "learning from
  interventions" Bayesian models); inverse RL from suboptimal demonstrators; Boltzmann-rationality
  misspecification (β, c) literature.
- Trust dynamics in HRI (trust as Beta-Bernoulli / recency-weighted performance estimates).
- Identifiability in IRL and in dynamic latent-variable models; Rothenberg (1971) local
  identification via information-matrix rank (bibliographic details verified; theorem statement
  checked against abstract and a secondary summary only — say so or re-check the primary source).
- Active/diagnostic queries for identifiability (probe design).

## 3. Problem setup and model
- Pushing task, features ψ (known), linear Q_θ = θ·ψ, unit-norm θ.
- Intervention model: P(I=1) = σ(β(Δ − c)) with Δ the supervisor's expected regret under its
  belief b about the robot; b updated from **executed** outcomes (recency rule with α; Beta-
  Bernoulli for the misspecified supervisor; threshold-fatigue and lapse robustness generators).
- Interventions are single-step argmax-Q\* overrides (the executed action can be WAIT: 7.5% of
  takeovers in the H1 cell; in 22% of takeovers the robot's own action is executed anyway — the
  supervisor decides from expected regret Δ, not the sampled action). Fixed schedule; probes =
  frozen-policy episodes on a deterministic schedule (P1 arm) at identical data budgets.
- Held-out set: shadow observation-only probes, 5 autonomous w = 0.5 trajectories per seed
  (~116 distinct states, 75% recovery states), labelled with the arm's own true pre-update belief.
- Known vs unknown: β, c assumed known (matched) except in the mismatch grid; ψ known.

## 4. Identifiability (theory)
- Two-feature case: local sufficient condition with probes (rank of the Jacobian), global
  identifiability result, degeneracies/counterexamples (α at boundary, b0 confounded when no
  outcome variation, ...). Unknown β, c (§6 of IDENTIFIABILITY.md). Do probes help (§7) — the
  population answer and why the finite-sample H2 null is consistent with it.
- Three-feature extension and numerical rank/CRB evidence on the simulator (pilot only).
- Status caveat: theory drafted by an AI agent, adversarially reviewed twice, researcher review
  pending — must be stated in the paper (and in the AI-use disclosure).

## 5. Estimators and inference
- A, B, C, D definitions; hard-max objective, L-BFGS-B, Fibonacci-sphere multi-start; convergence
  diagnostics (no fits dropped).
- Likelihood profiles of C over (b0, α) (41 × 66 grid) with multi-start continuation for θ and an
  independent 11-start final check (§6.6 of DESIGN); observed-Fisher SEs.
- Evaluation: held-out intervention NLL per decision, cosine/angle to θ*, Brier, ranking accuracy,
  recovery regret under the TRUE reward (condition 4); executed vs autonomous success reported
  separately (condition 3).
- Statistics: paired-seed bootstrap (10,000), percentile primary, BCa and t as sensitivity
  (condition 9); H1 rule; H3 TOST/IUT at 90% with ±0.02 nats and ±0.05 cosine; effect sizes
  (condition 6).

## 6. Experimental design
- 52 main cells × 20 seeds (seeds 0-19; pilot seeds 1000+ never reused), mismatch grid 3×3 on
  3 cells (core-post-plan, TA addition), sensitivity fits for B (σ_γ) and smoothing τ.
- Freeze protocol: configs/FROZEN.json, deviation log DESIGN §9 (list the pre-freeze deviations:
  profile θ-optimisation fix etc.). Compute: 753 s main, 218 s mismatch, 11,289 s profiles on a
  laptop (M3 Pro, 10 workers).

## 7. Results (order = strength of evidence)

### 7.1 H1 [confirmatory] — PASS, small effect
- Primary cell betabern-s2-m00.5-Binf-P0: A − C NLL 0.0063 [0.0034, 0.0095], C − A cosine
  4.7e-4 [1.8e-4, 7.8e-4]; BCa and t agree; 18/20 and 16/20 seeds positive; d_z 0.88 / 0.66;
  angle gain 0.75° [0.29, 1.18]; relative NLL gain 1.9%.
- Probe arm (secondary, not the decision): same conclusion (0.0058; 5.3e-4).
- Figure: paired_differences.png. Table: H1 per-seed.
- Context: all 16 Beta-Bernoulli / lapse / threshold-fatigue cells and all 24 drifting recency
  cells show C > A in NLL with 95% intervals above 0, and in cosine everywhere except the two
  betabern-s20-m00.8 arms, where the cosine interval includes 0 (exploratory table
  C_vs_A_all_cells); recency drift effects are 3-4× larger
  (2-7% relative NLL). Caveat (audit SIM-8): b0 twins share 86-98% of episodes, so these are about
  half as many independent data configurations as cells — not independent replications.
- C vs D (oracle belief): |C − D| < ~0.001 nats in the Beta-Bernoulli, lapse and recency cells — the
  recency model recovers almost all of the oracle's benefit even when misspecified. Exception:
  threshold-fatigue cells, where C BEATS the belief oracle by 0.031 nats (audit), because D has a
  fixed c while C's fitted belief path absorbs the fatigue-driven cost drift.
- C vs B: C beats B by 0.0037 nats in the primary cell.
- Must say: absolute effect is small; cosine is a weak bar here (equal weights already 0.962);
  decision regret is ~1e-4 for all estimators (regret is under the H = 5 fixed-continuation
  surrogate Q\* = ψ·θ\*, not environment return), so no evidence of practical policy improvement.
- Why so small: the realised belief range in the H1 cell is compressed (round-mean belief 0.43 →
  0.73 while autonomous success goes 0.07 → 0.96), mostly by the lagging cumulative-mean
  Beta-Bernoulli rule; assisted outcomes (rescues) shift belief up by ~0.2-0.3 (audit SIM-6).

### 7.2 H3 [confirmatory] — PASS, but margins non-discriminative
- α* = 0 cells (b0 0.2, 0.8): all four 90% intervals inside margins; C is very slightly WORSE than
  A in NLL (−1.4e-4 nats; the price of two extra parameters; significant at b0 = 0.2), cosine
  difference ~1e-5. In 9/20 seeds per cell α̂ = 0 exactly and C reproduces A.
- Margin calibration: the same TOST "passes" on drifting cells with real effects, including the H1
  primary cell itself. Applied to all 52 cells (audit): 33 pass, 23 of them with C > A also
  significant; all 19 failures are recency α > 0 cells and fail on NLL only; no cell could fail the
  cosine margin (largest single-seed |Δcos| 0.039, and the reward-agnostic equal-weights direction
  is only 0.038 from θ\*). The H3 intervals use ~1/60 of the NLL margin.
- Report H3 as passed under the prespecified (unchanged) rule, put these numbers next to the PASS,
  and say the informative evidence is the tight interval around zero, not the PASS.

### 7.3 H2 [prespecified-estimation] — no measurable probe benefit (null)
- C probe vs no-probe, identical budgets: cosine and excess-NLL differences straddle zero in every
  cell. Raw NLL straddles zero in every recency cell. In the primary Beta-Bernoulli cell the
  prespecified raw-NLL difference is 0.0019 [0.0007, 0.0030], but this is NOT an estimation gain
  (audit F1): in drifting cells the held-out labels are drawn from each arm's own true belief path,
  and probe episodes change that path (belief_path_mean_diff 0.0093). The oracle's NLL moves by
  0.0023 [0.0010, 0.0035], A by 0.0024 and D by 0.0021 — the probe arm's labels are simply easier.
  Excess NLL (KL to the generator): −1.6e-5 [−1.6e-4, 1.3e-4]. Report the raw-NLL interval as
  computed, then this explanation; lead the prediction discussion with excess NLL.
- => H2 is null on every estimation endpoint.
- Profiles and SEs: no tightening. Fisher se_α is larger with probes in the α\* = 0, b0 = 0.8 cell
  in 20/20 seeds (~9%, −1.34e-4 [−1.8e-4, −9e-5]), but α̂ is at the boundary there (α̂ = 0 in 8-9/20
  fits), where Wald/Fisher SEs are not calibrated. The grid b0-width "wider with probes" result in
  that cell is grid-fragile (continuous-α recomputation −0.0087 [−0.019, ≈0]; Fisher se_b0 includes
  0) — do not headline it.
- Grid resolution (audit PROF-1): at α\* = 0 the approved α step (0.0025) is ~5 SE (b0 = 0.2) or
  1-2 SE (b0 = 0.8); width95_α = 0 in all 40 a0-b00.2 profiles; deviance is referenced to the grid
  minimum, which is > 0.1 nats above the fit in 67/280 profiles (max 1.94). Profile widths in the
  α\* = 0 cells are therefore below grid resolution and not interpretable; per-seed width
  differences are 0 or ±1 grid step.
- Multiplicity: 8 of 42 H2-profile/SE intervals exclude 0 (6 in the α\* = 0 boundary cells;
  the six quantities are correlated). Interval-method disagreements: 5 on H2/H2-profile rows,
  3 more on H2_budget and 13 in the mismatch C-vs-A rows (mostly ~1e-8 differences where C
  collapsed to A) — all estimation rows, none decision-relevant.
- Profile diagnostics: 0 truncated by the grid; 153 at a parameter boundary (80 α = 0 contacts in
  the α\* = 0 cells, 73 b0 = 0/1 contacts in drifting recency cells); 14 profiles with a final-check
  improvement > 1e-3 nats, all at far points (largest 15.9 nats at 2ΔNLL 1213), ≤ 6.6e-4 near the
  95% regions and no membership change. The final check covers 2.5-8% of grid points: θ is verified
  near the regions and spot-checked far away. LR thresholds are not calibrated (boundary truths,
  misspecification) — widths are relative comparisons only (condition 12).
- Non-converged fits: 8 matched C fits overall (one in the H2 probe-arm cell recency-a0.3-b00.2-P1);
  none dropped (convergence__table.csv).
- Matched-prefix intervention rates (model-free, exploratory) and budgets 6/3 (exploratory).
- Interpretation: population identifiability holds without probes on these designs (rank evidence),
  so probes add little information at equal budget; consistent with §4/§7 of the theory.

### 7.4 β/c mismatch [core-post-plan, descriptive] — the dominant failure mode
- At β*=10, c*=0.5: matched cell C angle 1.07°; c assumed 2× → A, C and D cosine ≈ −0.5 (angle
  ~120°) for β ratio ≥ 1; c assumed 0.5× → angle 20-33°; C collapses to A (α̂ = 0) in every
  off-c cell. B (per-round offset absorbs c) stays at cosine ≥ 0.97 (angle ≤ 14°) everywhere.
- β misspecification alone (c correct) is milder (angle 12-14°).
- At β×2, c×1 C still wins on NLL (0.0106 [0.0056, 0.0158]) but LOSES on cosine
  (−0.0017 [−0.0028, −0.0009]) — a concrete case of SPEC's "NLL gains alone do not establish reward
  recovery". C collapses to A (α̂ ≤ 1e-8) in 20/20 seeds in 6 of the 8 mismatched cells.
- Message: belief modelling helps only when the threshold/rationality are right; flexible offsets
  are a robust fallback; fitting β/c is future work (not run — scope locked). The c-overestimation
  flip was predicted from the pilot/theory before the freeze (DESIGN §1).
- Figure: mismatch_*.png.

### 7.5 Robustness and secondary [exploratory]
- Budgets (eligibility 51-97%): C robust; A's angle grows.
- Threshold-fatigue and lapse supervisors: C > A persists.
- Executed vs autonomous success (condition 3): executed 0.74 vs autonomous 0.53 in Beta-Bernoulli
  cells; ~22% of episodes rescued by the supervisor; belief correlates differently with executed
  vs autonomous outcomes — the assisted-outcome confound (belief is updated from assisted outcomes).
- Fresh-state control (additional exploratory analysis motivated by pilot results, condition 7):
  pilot-only, `experiments/theory/simulator_rank.py`, IDENTIFIABILITY §9.1 — not part of the main run.
- Pre-registration credit: the loose H3 margins, the near-null H2 and the c-overestimation flip
  were all anticipated in DESIGN §1 BEFORE the freeze (pilot/theory findings) and the rules were
  deliberately left unchanged — say this explicitly; it is what makes these results credible.
- Directional bias projection (A's error lies along the belief-confounded direction).
- Convergence: no fits dropped; list non-converged counts.

## 8. Limitations (must all appear)
- Synthetic supervisor only; no human data, no hardware, no evidence of physical policy improvement.
- Known ψ, known β/c in the main grid; single-step argmax-Q\* takeovers (some execute WAIT); fixed
  probe schedule; "true reward" is the H = 5 surrogate Q\*.
- Beta-Bernoulli cells: C is misspecified; profile concerns a pseudo-true (b0, α).
- LR thresholds: large-sample, invalid at boundaries and under misspecification; no sandwich.
- Profile θ search is multi-start local; cannot certify the global optimum; verified near the 95%
  regions only. α grid too coarse at α\* = 0 (widths not interpretable there). Fisher SEs at the
  α = 0 boundary are not calibrated.
- Assisted-outcome confound; cosine bar weak; regret negligible.
- H3 margins non-discriminative (prespecified; not changed).
- 20 seeds; effect sizes small; multiple exploratory comparisons not corrected; b0-twin cells are
  near-replicates (common random numbers).
- Theory: AI-drafted, researcher review pending; population-level only.

## 9. Future work
- Fit β/c jointly (separately labelled extension); human-subject validation; adaptive probes;
  richer belief models; physical robot (YAM) — explicitly out of scope here.

## 10. Reproducibility and AI-use statement
- Commands from PROGRESS.md "Reproduce"; FROZEN.json hashes; deviation log; audit summary.
- AI-use disclosure per course policy (code, analysis and theory drafting by AI agents under the
  researcher's direction; researcher approvals recorded in DESIGN §0).

## Figures and tables plan
1. Simulator schematic + simulator visualisation (results/pilot/simulator_viz/, pilot seed).
2. paired_differences.png (H1/H2/H3 in one panel) — main figure.
3. belief_paths.png + intervention_by_round.png (manipulation check).
4. mismatch_betabern-s2-m00.5-Binf-P0.png (main), others in appendix.
5. h2_profiles.png (main data). NOT likelihood_profiles.png: it is drawn from pilot validation
   profiles made with the pre-fix single-warm-start code (audit PROV-1) — appendix at most, captioned
   as a pilot illustration.
6. assisted_vs_autonomous.png; recovery_angles.png; matched_prefix.png (appendix).
Tables: H1 endpoints + effect sizes; H3 intervals + margin calibration; H2 summary; mismatch grid
(condensed); convergence/profile-flag counts; deviation log.

## A. Audit outcomes
See docs/AUDIT.md. Summary: no critical finding; H1/H3, provenance, determinism and leakage checks
all reproduced independently. Two major interpretation issues (H2 raw-NLL label artifact; α-grid
resolution at α\* = 0) and several minor ones are folded into §7-§8 above. Report and figure code
were not changed (they are in the freeze hash); the open items in AUDIT.md need the researcher's
decision.
