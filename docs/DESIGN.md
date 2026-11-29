# Design document

Status: **Phase 0 candidate design (2026-11-28).** Engineering defaults are frozen here. Items marked
**[R]** were scientific choices requiring the researcher's sign-off; decisions 1-9 are approved (§0). Implementation proceeds
on the recommended default. No main-seed (0-19) data are generated before sign-off and the config freeze.
`docs/SPEC.md` remains the authoritative contract. This document specifies SPEC and does not amend it.
Deviations are logged in §9.

## 0. Researcher decisions (2026-11-28)

The researcher **approved the recommended defaults for decisions 1-8** (the [R] items in §3, §5 and
§6.1), subject to these binding conditions:
1. Held-out shadow episodes must not update training histories, fitted parameters, or the supervisor
   belief trajectories used for training. Evaluation labels must not leak into inference. A test
   enforces this.
2. H1 keeps the Beta-Bernoulli s = 2, m0 = 0.5, no-probe primary cell.
3. *Executed* success (with human assistance) is reported separately from *autonomous* policy
   success. Autonomous success is a counterfactual rollout from the same initial state with the same
   robot uniforms and no supervisor. The confound between assisted outcomes and perceived robot
   competence is analysed and discussed.
4. Recovery decision regret is evaluated under the **true** reward Q_θ\* (§5.2).
5. All prespecified decision rules, confidence levels and the H3 equivalence margins stay as they
   are. They are not changed in response to pilot findings and are not recalibrated.
6. Angular reward error and practical effect sizes are reported alongside cosine.
7. The fresh-state control is retained and labelled as an *additional exploratory analysis motivated
   by pilot results*.
8. Negative and null results, including a possibly null H2, are preserved and reported.
9. Disagreements between percentile, BCa and t intervals are reported transparently.

**Decision 9 approved (2026-11-29)**, including all proposed profile grids, H2 cells, sensitivity
analyses, margin-calibration cells and the directional-bias definition (§6.6), with these conditions:
10. Truncated likelihood profiles are flagged, distinguishing grid truncation from a parameter boundary.
11. Nuisance parameters (θ) are properly optimised at every profile grid point, and this is checked.
12. The limitations of likelihood-ratio thresholds under misspecification and at boundaries are
    acknowledged wherever profile intervals are reported.

Scope is fixed: no further expansion, no change to hypotheses, no YAM integration.

## 1. Audit summary (Phase 0)

The full audit, two design prototypes and two adversarial reviews were run on scratch code only. The
items below are those that change the design or the interpretation.

**Inconsistencies between SPEC and the submitted plan.** These are resolved here without changing any
hypothesis:
1. *Directional-bias prediction.* The plan predicts that under rising confidence, the stationary model
   over-attributes fewer interventions to reward. SPEC drops this. It is restored as an exploratory
   analysis (§6.5).
2. *"Other tests are exploratory".* This sentence from the plan is restored. Confirmatory tests are H1
   (one cell) and H3. H2 is prespecified estimation. The β/c mismatch grid is core but post-plan and
   descriptive. Everything else is exploratory.
3. *Go/no-go remedy.* The plan restricts the remedy to "simplify reward features before continuing".
   Any other remedy is a logged deviation.
4. *H2 budget.* The plan matches episode counts, not decision counts. Decision and eligible-decision
   counts are reported per arm.
5. *θ\* fixed or per seed.* SPEC says "fixed true θ\*". One θ\* is used for every seed; per-seed θ\* is
   an exploratory extension.
6. *Indexing.* The plan uses k for both episode and round. Here e = 0..199 indexes episodes and
   r(e) = ⌊e/20⌋ indexes checkpoint rounds. Beliefs update per episode. Estimator B's intercepts are
   per round.
7. *Theory as a requirement.* The plan calls formal identifiability an extension. The TA made it
   required, so it is labeled as a post-plan addition.
8. *"Held-out probes" is undefined.* It does not exist in the no-probe arm, and embedding held-out
   labels in executed episodes leaks them through later states and outcomes. Resolved by shadow
   evaluation episodes (§5.1) **[R]**.

**Statistical findings from pilot prototypes.** These used pilot seeds 1000-1004 only, are not study
results, and are recorded so they can be checked against the final code:
- *Go/no-go.* It should pass easily: the stationary cosine was about 0.999 at α = 0. But cosine has low
  resolution in this reward geometry. The uninformative direction (1,1,1)/√3 already scores 0.962
  against θ\* = (2,2,1)/3, and label-permuted fits score 0.27-0.84. The go/no-go report therefore adds
  angular error, the trivial-direction reference and a permutation null (§6.4).
- *H1 cosine is probably underpowered.* Under the Beta-Bernoulli strength-2 supervisor, the stationary
  pseudo-true angle error is about 1°, smaller than the finite-sample error of about 1.5°. The per-seed
  difference cos_C − cos_A is about 2e-4 ± 7e-4. The NLL half of H1 looks robust: ΔNLL ≈ 0.005 nats,
  positive in 5/5 pilot seeds. The mechanism is that the likelihood conditions on states, so robot
  competence reaches the intervention model only through the state distribution. **The outcome
  "NLL improves but cosine does not" is a likely, reportable result. Neither the protocol nor the
  simulator will be retuned to avoid it.**
- *H3 margins are loose.* Real Beta-Bernoulli drift produces gaps inside the ±0.02 NLL and ±0.05
  cosine margins. A ⊂ C at α = 0, so an H3 pass is close to built in and is weak evidence. Margins
  stay as prespecified. A labeled margin-calibration analysis applies the same TOST to drifting cells.
- *H2 is likely near-null.* Under correct specification, probes add information only through which
  states are swapped in, not through repetition. This is a theory finding confirmed by the reviewer's
  fresh-state control (an additional exploratory analysis motivated by pilot results, §0 condition 7;
  `experiments/theory/simulator_rank.py`, IDENTIFIABILITY §9.1). Excess NLL, Fisher information and likelihood profiles are the interpretable
  H2 companions (§6.2).
- *c overestimation can flip θ.* With assumed c = 2c\*, the reversed reward was the global
  likelihood optimum in the prototype simulator (all pilot seeds checked) and in about half the
  theory-toy seeds (7/12 at (2β\*, 2c\*), 1/12 at (β\*, 2c\*)). Estimator B absorbs c
  error through its intercepts. Mismatch-grid rankings therefore reflect each model's intercept-like
  slack and are reported with flags (§6.3).
- *Optimistic and pessimistic b0 converge.* Under common random numbers and outcome feedback (rescued
  episodes raise belief), the two conditions converge. They are not independent replications, and
  the fraction of identical episodes is reported. Main-run measurement (post-freeze audit,
  docs/AUDIT.md SIM-2): at α = 0.05 the belief paths are within 0.05 after about 27 episodes
  (max 44), but trajectories keep differing until episode 72 on average (max 134); at α = 0.3 the
  beliefs are within 0.05 by about episode 5 (max 8) and trajectories differ until episode 7 (max 17).
- *Percentile bootstrap at n = 20 undercovers.* Monte Carlo coverage of nominal 95% was 0.93 (normal)
  and 0.86 (skewed). The literal percentile interval is kept as primary. BCa and t intervals are
  sensitivity checks, and disagreements are flagged as fragile **[R]**.

**Validated on the final code (M1-M2, pilot seeds 1000-1009, correctly specified recency data;
sanity checks, not H1-H3 evidence).** Full tables are in `results/pilot/`.
- *Go/no-go passes.* Mean cosine was 0.99967-0.99981 per b0 cell, with a maximum angle of 2.6°. The
  permutation-null means were 0.25-0.60.
- *C, D recover the truth.* Under recency drift (α ∈ {0.05, 0.3}), C and D have angle ≈ 0.6-1.3° and
  excess NLL ≤ 0.0004. α̂ RMSE is 0.01 (α\* = 0.05) and 0.03-0.04 (α\* = 0.3). b0 is the weakest
  parameter: RMSE 0.02-0.08 at α\* = 0.05 and 0.09-0.14 at α\* = 0.3, with occasional bound hits.
- *A and B degrade under recency drift.* A has angle 2.4-3.9° and excess NLL 0.009-0.022; B has
  1.3-1.6° and 0.005-0.013. So in this simulator, stationary misspecification does bias θ̂
  measurably (cos ≈ 0.9974-0.999 vs C 0.9997-0.9999). Whether this survives the out-of-model
  Beta-Bernoulli H1 cell is the open empirical question.
- *Probes change essentially nothing.* At α\* = 0.05, b0\* = 0.2 the observed information and
  profiles are almost identical with and without probes (SE α 0.0097 vs 0.0102; SE θ 1.42° vs 1.43°).
- *Optimisation is reliable.* 64 starts never change the selected optimum of 16. Smoothing never
  finds a lower objective. Anti-aligned modes are ≥ 500 nats worse.

## 2. Architecture

The package is `src/supervisor_belief_drift/`: plain NumPy/SciPy with no other dependencies.

| Module | Owner (Phase 1-2) | Responsibility |
|---|---|---|
| `config.py` | integrator | Frozen dataclasses, canonical JSON, sha256 config hash |
| `rng.py` | integrator | Addressable `SeedSequence` streams (§4.3), probe-round draw |
| `data.py` | integrator | Data contract and separation of observed, trace and truth (§4.2) |
| `model.py` | integrator | Shared Δ, logit, belief-path primitives used by generator AND estimators |
| `env.py` | simulation | Geometry, deterministic transition, features φ, ψ(s,a) |
| `policies.py` | simulation | Competent heuristic, novice, checkpoint mixtures, probe policy |
| `supervisors.py` | simulation | Recency, Beta-Bernoulli, threshold-fatigue, lapse; belief and choice rules |
| `simulate.py` | simulation | Episode generation, probes, shadow evaluation set → `SimResult` |
| `likelihood.py` | evaluation | Δ, logits, stable NLL and analytic gradients, causal belief filter |
| `estimators.py` | evaluation | Fits for A, B, C, D, multi-start, `predict_logit` |
| `diagnostics.py` | evaluation | Clarke stationarity, mode clusters, observed Fisher, profiles, geometry report |
| `metrics.py` | evaluation | NLL, excess NLL, Brier, cosine, angle, ranking accuracy, regret |
| `stats.py` | evaluation | Paired seed bootstrap (percentile, BCa, t), H1/H2/H3 decision functions |
| `experiment.py`, `cli.py` | integrator | Unit runner, sweeps, manifests, results layout |

Theory files are `docs/IDENTIFIABILITY.md` and `experiments/theory/` (theory agent). Validation and
diagnostic scripts live in `experiments/`. Tests are in `tests/test_<module>.py`, one file per module
owner.

## 3. Environment and generator (candidate frozen values in `config.py`)

These values were chosen from generator-only diagnostics on pilot seeds: success curves, intervention
rates and Fisher conditioning. No fit on drifting data informed any choice.

- **Task.** The workspace is [0,1]². The goal is g = (0.85, 0.5) with success radius 0.05. The
  obstacle is a disk of radius 0.10 at (0.5, 0.5 + U(±0.08)) per episode. The object has radius 0.03
  and starts at (0.15, 0.5 + U(±0.2)); the pusher starts behind it. The state is object p, pusher r and
  obstacle z, with derived goal distance, clearance and blocked-line flag.
- **Actions (A = 6).** u_g is the direction to the goal and L = 0.04.
  - PUSH: u_g, length L.
  - LEFT45 and RIGHT45: u_g rotated ±45°, length L.
  - NUDGE: u_g, length L/2.
  - RECOVER: away from the obstacle, length L.
  - WAIT: no motion.
- **Transitions.** Dynamics are deterministic. The pusher travels to the contact point, then the
  object moves ℓu. Penetration into the obstacle is projected onto the boundary and logged as a
  contact. The goal is absorbing. Episodes have at most T = 30 decisions.
- **Features φ(s,a,s′).** All lie in [−1,1] with analytic bounds, so no data-driven scaling is needed.
  - Progress: clip((d_g(p) − d_g(p′))/L, −1, 1). The clip binds only at grazing obstacle projections
    (0.01% of pairs, maximum raw 1.004).
  - Safety: −clip(1 − (clearance′)/0.08, 0, 1).
  - Action cost: −(travel + ℓ)/(L + 2ρ).
- **Q.** ψ(s,a) = Σ_{h<5} 0.9^h φ(s_h, a_h), where a_0 = a and a_{h≥1} is the deterministic
  competent-heuristic mode. Q_θ = θ·ψ is linear in θ. The fixed continuation is independent of θ and
  known to the learner. This is a strong known-model assumption and a stated limitation.
- **Reward.** θ\* = (2,2,1)/3, unit norm.
- **Reference policies.** These are scripted and not functions of θ\*, which avoids leakage through
  "known" policies.
  - π_comp puts 0.75 on the heuristic mode and 0.05 on each other action. The mode is RECOVER if
    clearance < 0.015; otherwise a 45° detour if the goal line is blocked; otherwise PUSH.
  - π_nov is fixed at [0.40, 0.10, 0.10, 0.10, 0.05, 0.25].
- **Checkpoints.** π_k = w_k π_comp + (1−w_k) π_nov with w_k = k/9. In the prototype, autonomous
  success rose from 0.02 to 0.97.
- **Supervisor choice.** P(I=1) = σ(β(Δ(θ\*, b_e, s) − c)) with β = 10, c = 0.5 and zero reaction
  delay. Δ(θ,b,s) = max_a θ·ψ_a − θ·μ_nov − b θ·(μ_comp − μ_nov).
- **Intervention mechanics** **[R]**. This is a single-step override: the executed action is
  argmax_a Q_θ\*(s,a), with ties going to the lowest index. The robot resumes control at the next step.
- **Outcome** **[R]**. o_e = 1 iff the goal is reached within T with no obstacle contact, interventions
  included. This is what the supervisor sees. The trace logs reach and contact. Robot-only
  (autonomous) success is defined counterfactually for evaluation only (§0 condition 3): the same
  episode re-run without a supervisor (`simulate.autonomous_outcomes`, `Trace.ep_autonomous_*`).
  It never enters the belief update or the fits. (This sentence corrects stale text that said
  autonomous success was undefined; post-freeze audit SIM-3.)
- **Budget.** At most B interventions per episode. Once the cap is reached, the remaining steps are
  `eligible = False` with I = 0. They are forced non-choices, excluded from the likelihood and the
  metrics, and counted. Levels are unlimited (primary), 6 and 3 **[R]**.
- **Supervisors.** Beliefs update after every episode, including probe episodes, using the observed
  outcome. There is no reset at checkpoint boundaries.
  - `recency`: b_{e+1} = (1−α)b_e + α o_e, with α ∈ {0, 0.05, 0.30} and b0 ∈ {0.2 pessimistic,
    0.8 optimistic} **[R]**.
  - `betabern`: b_e = (s·m0 + Σ_{j<e} o_j)/(s + e), with s ∈ {2 primary, 20}.
    m0 = 0.5 is primary (with s = 2 this is the uniform Beta(1,1) prior, i.e. Laplace's rule);
    m0 ∈ {0.2, 0.8} is exploratory **[R]**.
  - `threshold_fatigue` (robustness): the belief is Beta-Bernoulli with s = 2 and m0 = 0.5. The choice
    is deterministic, I = 1[Δ(θ\*,b_e,s) > c_e], with fatigue cost c_e = c(1 + κ·n_prev/100). Here
    n_prev counts interventions in all earlier episodes, probe episodes included, and κ = 0.05
    (see §9).
  - `lapse` (robustness): the belief is Beta-Bernoulli with s = 2 and m0 = 0.5. The supervisor follows
    the logit rule but lapses with probability ε = 0.1 per decision, forcing I = 0. Lapses are not
    flagged and are invisible to the learner.
  - Oracle D always receives the belief component b_e.
- **Probes.** The probe policy is the fixed mixture w = 0.5. Probe rounds are one per third, with the
  partition {0,1,2}, {3,4,5,6}, {7,8,9} defined once and drawn from the seed's `probe_schedule` stream,
  so they are identical across conditions. In each probe round, within-round positions
  {1,5,9,13,17} are replaced by probe slots j = 0..4. Probe slot j uses the same initial state and the
  same robot uniforms in all three probe rounds. Interventions are executed, so the trajectories are
  matched exactly until the first intervention (`matched_prefix`). Supervisor uniforms are independent
  per episode. The no-probe arm runs ordinary episodes in those slots, using the same streams as every
  other ordinary episode.

## 4. Interfaces

### 4.1 Pipeline

```
UnitConfig ─simulate()→ SimResult{train, eval_features, eval_labels, trace, truth}
TrainingData ─fit_X(train, beta_assumed, c_assumed, EstimatorConfig[, belief_true])→ FitResult
FitResult, EvalFeatures ─predict_logit()→ z (M,)   ─metrics(z, EvalLabels, Truth)→ per-seed row
```

### 4.2 Data contract

The contract is `data.py`. Estimators A, B and C receive **only** `TrainingData`. D also receives
`Truth.belief_train`. Prediction receives `EvalFeatures` and, for C, the training outcomes (the causal
filter). `Trace` contains executed actions, which reveal argmax Q_θ\*. Neither `Trace` nor `Truth`
(other than D's belief) is ever an estimator input. Tests enforce this: perturbing labels, trace or
truth leaves fits bit-identical.

### 4.3 Random streams

Every stream is `SeedSequence(master_entropy, spawn_key=(seed, component, *sub))` (`rng.py`). Streams
are keyed by what they randomise, never by condition. The robot and supervisor uniforms are drawn up
front with shape (T,) per episode or slot, giving common random numbers across conditions. Pilot seeds
are 1000-1009; main seeds are 0-19. Estimators are deterministic. Optimizer starts are a fixed
Fibonacci-sphere grid with no RNG.

## 5. Evaluation design

### 5.1 Held-out set: shadow probe episodes **[R]**

Each seed has J = 5 shadow initial states (`eval_init`), which are disjoint draws from the training
streams. From each, the probe policy is rolled out **autonomously** with fixed robot uniforms
(`robot_eval`): interventions are queried but not executed, there is no budget, and there is no belief
update. The rollout stops at the goal or at T. The trajectories are therefore identical in every round
and every condition of a seed.

In round r, shadow episode j is attached before training episode e = 20r + {2,6,10,14,18}[j]. Its
labels are I = 1[U < p\*], where p\* uses the condition's true belief b_e (and the generator's latent
cost or lapse state at e) and the uniforms U come from `label_eval` (r, j). Estimators predict with
their belief at e:
- A: constant b.
- B: shared b plus the round intercept γ_r.
- C: b_e from (b̂0, α̂) and training outcomes o_{<e}.
- D: the true b_e.

There are about 10 × 5 × 26 held-out decisions per seed. The endpoint is defined identically in both
probe arms. A stated limitation: a real supervisor would update on what they watch.

### 5.2 Metrics (per seed, per estimator)

- **Prediction.** NLL = mean over eligible held-out decisions of softplus(z) − I z (co-primary). Excess
  NLL = mean[softplus(z) − p\* z] − H(p\*), the KL divergence from the generator (secondary, labeled
  added). Brier score.
- **Reward recovery.** Cosine θ̂·θ\* (co-primary). Angle in degrees, as a supplement.
- **Action-ranking accuracy.** Computed over held-out states, on unordered action pairs with
  |ΔQ\*| > 1e-9. A pair scores 1 if the sign of Q̂ agrees with Q\*, 0.5 if |ΔQ̂| ≤ 1e-9, and 0
  otherwise.
- **Recovery decision regret** **[R: meaning]**. reg(s) = [max_a Q\*(s,·) − mean_{a ∈ ε-argmax Q̂} Q\*(s,a)]
  / (max Q\* − min Q\*), averaged over held-out states. It is reported over all states and over
  `recovery_state` states. recovery_state = clearance < 0.08 or the goal line is blocked; this
  predicate is θ-independent.

### 5.3 Estimators

Each estimator minimises a penalised Bernoulli NLL over eligible training decisions:
z = β_a(Δ(θ,b_n) − c_a) [+ γ_{r(n)}], with β_a and c_a the assumed values. The reward is θ = u/‖u‖
with the anchor penalty (‖u‖²−1)². Belief parameters are box-bounded in [0,1] (L-BFGS-B, so α = 0 is
reachable) with a weak N(0.5, 1) prior on **each** belief parameter: A and B have one, C two, D
none. Each term is at most 0.125 nats and is reported separately from the NLL. At α̂ = 0, C's
objective equals A's plus 0.125, with identical NLL. Selection is within estimator, so this never
affects which start is chosen.

| Estimator | Parameters | Notes |
|---|---|---|
| A, stationary | u, b | One constant belief. |
| B, per-round | u, b, γ_0..γ_9 | Ridge prior γ_r ~ N(0, σ_γ² = 1) on logit units, fixed, with σ_γ ∈ {0.3, 3} as sensitivity **[R]**. Nests A. γ_r equals a per-round cost. Held-out prediction uses the same-round γ_r. |
| C, dynamic | u, b0, α | Causal recency filter over observed outcomes. Analytic belief sensitivities. |
| D, belief oracle | u | b_e from truth. Still estimates θ and is still exposed to β/c mismatch. |

**Optimisation.** The fit uses the hard max with analytic subgradients (first-argmax convention).
There are 16 deterministic starts: Fibonacci-sphere directions × a fixed (b0, α) grid, identical for
all estimators and seeds. The fit with the lowest training objective is selected, so truth is never
used for selection. Diagnostics are logged per fit:
- per-start objective and status;
- the number of starts within 1e-3 of the best and the maximum angle among them;
- mode clusters;
- at-bound flags;
- the fraction of near-ties in the argmax;
- Clarke min-norm subgradient;
- training calibration.

Each start runs up to three L-BFGS-B passes. Between passes u is renormalised and the optimiser
memory is reset; the NLL is invariant to ‖u‖. If the last pass fails at a kink, the belief and γ
coordinates are polished with u fixed, accepted only if the objective does not rise.
`converged` = L-BFGS-B success OR Clarke ‖·‖∞ ≤ 1e-3; both components are logged. Because the
Clarke norm is scale-dependent, a few fits near α = 0 show large residuals despite Newton
decrements ≤ 2e-4 nats. τ·logsumexp smoothing (τ ∈ {0.01, 0.05}) followed by a hard-max polish is
run as a sensitivity check. Non-converged fits are kept and flagged. Seeds are never dropped.

## 6. Analyses

### 6.1 Confirmatory tests

**H1.** The supervisor is Beta-Bernoulli with s = 2 and m0 = 0.5, unlimited budget, matched β/c and
**no-probe arm** **[R]**. The probe arm is reported as secondary. H1 passes iff both 95% paired
percentile intervals lie strictly above 0: NLL_A − NLL_C and cos_C − cos_A. Each endpoint is
reported separately.

**H3.** The supervisor is recency with α = 0, b0 ∈ {0.2, 0.8}, unlimited budget and no probes,
comparing A with C. Equivalence requires the 90% intervals to lie within ±0.02 nats and ±0.05 cosine
in **both** cells (an intersection-union test) **[R]**. A non-significant result is not equivalence.

The bootstrap resamples the 20 paired seed-level differences 10,000 times with a fixed stream. The
same resample indices are used across endpoints.

### 6.2 H2 (prespecified estimation, no threshold)

H2 compares C with and without probes at identical episode budgets, in the H1 cell and the recency
cells. It reports paired estimates and 95% intervals for NLL, cosine, excess NLL, the true-belief path
difference between arms, eligible-decision counts, observed Fisher information over (b0, α) and
likelihood profiles. A model-free exploratory companion gives intervention rates on the matched
probe prefix by probe round.

### 6.3 β/c mismatch grid (core TA addition; descriptive)

The data are generated at β\* = 10, c\* = 0.5 in the H1 cell (both arms) and in the H3 b0 = 0.2 cell.
Assumed ratios are {0.5, 1, 2}² for all four estimators, on identical data. Each cell reports the
logit-unit offset β\*·Δc and automatic flags: belief parameters at bounds, an anti-aligned global
optimum (cos < 0) and C collapsing to A (α̂ ≈ 0). Optionally, A or C with a free intercept (fitted c)
is run as a separately labeled extension.

### 6.4 Go/no-go (prespecified sanity check)

The check uses pilot seeds 1000-1009. The supervisor is recency with α = 0 and b0 ∈ {0.2, 0.5, 0.8},
unlimited budget, no probes, estimator A with known β and c. It passes iff the mean cosine is > 0.9 in
every cell. The report also gives the per-seed minimum, the angle, the trivial-direction cosine
(1,1,1)/√3 and a label-permutation null. On failure, the plan's remedy is feature simplification.

### 6.5 Exploratory analyses (all labeled)

The exploratory set comprises:
- the other recency/budget/b0 cells, Beta-Bernoulli s = 20 and m0 ∈ {0.2, 0.8};
- the robustness supervisors;
- comparisons involving B or D, secondary metrics and excess NLL;
- smoothing and initialisation sensitivity, and the H3 margin calibration;
- the directional-bias projection: (θ̂_A − θ\*) projected on the late-minus-early shift in mean
  feature gap;
- a belief manipulation check: the range of true beliefs per cell.

### 6.6 Sweep definitions and analysis conventions (Phase 3 infrastructure, set before any main-seed data)

`configs/sweep_main.json` has 52 cells × 20 seeds. `configs/sweep_mismatch.json` refits the
mismatch cells on the same saved datasets. Both are marked unfrozen until M3.
- **Main cells.**
  - Recency: α {0, 0.05, 0.3} × b0 {0.2, 0.8} × budget {∞, 6, 3} × probes {0, 1}.
  - Beta-Bernoulli: s {2, 20} × m0 {0.2, 0.5, 0.8} × budget ∞ × probes {0, 1}.
  - Threshold-fatigue and lapse (s = 2, m0 = 0.5) × probes {0, 1}.
- **Roles.**
  - H1 primary: `betabern-s2-m00.5-Binf-P0`. The secondary arm is P1.
  - H3: the two recency α = 0 cells, unlimited budget, no probes.
  - H2: the H1 cell plus the six unlimited-budget recency cells, each pairing P0 with P1. The
    budget-limited probe pairs are exploratory (`H2_budget`).
  - H3 margin calibration (exploratory): recency α ∈ {0.05, 0.3} for both b0, plus Beta-Bernoulli
    m0 = 0.5 at s ∈ {2, 20}. No probes, unlimited budget.
- **Mismatch.** Ratios {0.5, 1, 2}² for all four estimators, in three cells: the H1 cell in both
  arms and the H3 b0 = 0.2 cell. The β/c = (1,1) refits are checked to be bit-identical to the main
  fits. The "C collapsed to A" flag is α̂ ≤ 1e-8. The logit offset is β\*(c_assumed − c\*).
- **Sensitivity fits (exploratory)** run on the four H1/H3 cells only: B with σ_γ ∈ {0.3, 3}, and A and
  C with τ ∈ {0.01, 0.05}.
- **H2 profiles (prespecified estimation).** The (b0, α) grid is b0 ∈ [0,1] in steps of 0.025 (41
  points) by α at 66 points: steps of 0.0025 up to 0.05, then 0.005, 0.01 and 0.02 up to 0.6. θ is
  re-optimised at each point from several starts (`diagnostics.profile_nll_continuation`, condition
  11): (i) the fitted θ at every point; (ii) seeding with 6 Fibonacci-sphere starts at the check
  points listed below; (iii) neighbour continuation, in which each point is re-optimised from the
  current θ of each of its four grid neighbours, alternating sweep direction, until no
  (point, changed-neighbour) start is left untried (at most 25 sweeps). A point's value is the
  minimum over all its starts, so it never exceeds the single-warm-start value. The grid is fixed in `sweeps.PROFILE_*_GRID` and covered by the sweep
  hash **[R: grid choice]**. Profile widths (2ΔNLL ≤ 3.84), joint 95% area and observed-Fisher SEs
  are reported as no-probe minus probe. Reporting checks (they never change a profile value or the
  grid):
  - *Edge flags* (`analysis.profile_edge_flags`). For each profile and each grid edge, the record
    states whether the 1-D 95% interval (2ΔNLL ≤ 3.84), the joint 95% region (2ΔNLL ≤ 5.99) or the
    profile minimum reaches it. Edges at α = 0, b0 = 0 and b0 = 1 are natural parameter-space bounds
    ("at parameter boundary"). The α = 0.6 edge is an artificial grid limit ("TRUNCATED by grid"); a
    width truncated there is only a lower bound. Counts per cell and arm are written to
    `analysis.json` (`H2_profiles.result[*].profile_checks`), `report.md` and the CSV tables, and
    `h2_profiles.png` frames truncated panels in red.
  - *Nuisance optimisation* (`diagnostics.profile_nuisance_check`). This is an independent final
    check on the refined surface. At a deterministic subset of grid points, θ is re-optimised again
    from 11 Fibonacci-sphere starts, a different set from the 6 seeding directions. The subset (also
    used for seeding, there on the warm-start surface) is the points on or next to the joint 95%
    contour, the 1-D interval end points and their outside neighbours, a lattice of every 8th
    index (plus the last) on both axes, and the minimum. The check reports the largest improvement
    over the refined value, overall and at the contour and minimum points. Any profile
    improving by more than 1e-3 nats is flagged, along with the number of points whose 95%
    membership would change. The refinement statistics (seeded and neighbour improvements, sweeps,
    convergence, largest lowering versus the single warm start overall and where 2ΔNLL ≤ 20, and
    joint-95% membership changes versus the warm start) are stored per profile, and the warm-start
    surface is kept in the raw npz. This is a multi-start local search and cannot certify a global θ
    optimum. Single-pass L-BFGS-B at hard-max kinks leaves differences of about 1e-3 nats, which the
    1e-3 flag can still catch. Two more checks are logged per profile: the optimiser success
    fraction over the grid, and the gap between the grid minimum and the fitted NLL. The grid
    values exclude the weak belief prior, which is constant at a fixed point, but the fit minimises
    NLL + prior. So the raw gap can be negative, down to the prior offset prior(b̂0, α̂) −
    prior(grid argmin) (at least −0.25 nats). The prior-corrected gap must be ≥ −1e-6; anything
    lower is flagged as "grid below fit".
  - *Likelihood-ratio limitations.* The χ² thresholds 3.84 and 5.99 are large-sample approximations.
    They are invalid at boundary truths: at α\* = 0 (the H3 cells) the limiting law is a χ² mixture,
    and b0\* near 0 or 1 is also a boundary case. They are also invalid under misspecification. In
    the Beta-Bernoulli H1 cells C is misspecified, so the profile concerns the pseudo-true (b0, α)
    of the recency model, and nominal coverage is not guaranteed. No sandwich correction is applied.
    Profile widths and areas are therefore reported descriptively, as relative comparisons between
    the arms on identical grids, and not as calibrated confidence sets. The same caveat is in
    `analysis.json` (`H2_profiles.limitations`) and `report.md`.
- **Matched-prefix intervention rates by probe round (exploratory).** These count only steps whose
  states are identical in all three probe rounds. On the pilot data this measure is nearly
  uninformative: about 21 common decisions per round. The probe states are shared across rounds;
  the supervisor uniforms are keyed by episode (§3) and hence shared across cells and conditions of
  a seed, not across rounds. (Corrected after the post-freeze audit, F12.)
- **Directional bias (exploratory).** The gap is g = ψ(a\*) − μ_b at the true belief, compared between
  rounds {0,1,2} and {7,8,9}. θ̂_A − θ\* is projected on the tangent component of the mean-gap shift.
- **Bootstrap.** Each comparison family shares one fixed resample stream, keyed by the family name.
  Every paired difference asserts that seeds are aligned with the planned seed list.
- **Row categories.** Only A and C rows in the H1-primary and H3 cells are confirmatory. B and D rows
  there are exploratory.
- **Freeze (M3).** `configs/FROZEN.json` lists the sweep hashes, the code hash and the git commit. It
  must be committed and identical to HEAD. Main seeds run only with `--main`, a matching config and
  code hash, and a clean tree. The analysis refuses any result whose manifest, row set, raw-data
  hashes or seed coverage does not match the plan.
- **Estimated runtime** (10 workers; pilot smoke × 20/3, re-estimated on 2026-11-29 with the
  autonomous counterfactual and the profile nuisance check): data about 6.5 min, fits about 7 min,
  mismatch about 4 min, profiles about 3.6 h (multi-start continuation profile plus the final
  check: 462 s per profile on the pilot smoke run). Raw data is about 1 GB and gitignored.

## 7. Theory (TA addition)

The theory appears in `docs/IDENTIFIABILITY.md`, the two-feature recency model with known β, c and
reference policies:
- Theorem 1 gives a local sufficient condition via a closed-form 3×3 Jacobian minor.
- Corollary 1 gives an explicit construction.
- Theorem 2 gives global identifiability for that construction. For that design it fails at
  α\* = 0, where an exact reward-sign and belief flip produces identical probabilities. One more
  h = 0 calibration state removes the flip (Theorem 2(d)).
- Three-feature extension: Theorem 3 (local, 4×4 minor), Corollary 2 (explicit construction) and
  Theorem 4 (global for that construction). Proposition 10 extends the minor to any two-parameter
  belief family, including Beta-Bernoulli.

The theory also covers counterexamples, degeneracies, and Fisher information with and without probes.
An adversarial review confirmed the core lemmas and theorems. It found one error (the local claim of
Counterexample 3) and one misattribution: the Fisher probe benefit comes from state selection, not
repetition. Both were corrected in Phase 1, and the corrected document awaits a second independent
review (M4). The results do **not** cover the simulator's realised designs, which have been checked
only numerically. They also do not cover the Beta-Bernoulli pseudo-true parameter (C is misspecified
there), mismatched β/c, the robustness supervisors, finite samples or ties (IDENTIFIABILITY §9).
The paper must not imply that they do.

## 8. Milestones

The live checklist is in `PROGRESS.md`.

- **M0 Audit and design.** This document, `PROGRESS.md` and the shared interfaces.
- **M1 Foundation.** Environment, policies, supervisors, simulator, logging, stationary estimator and
  tests. Go/no-go run.
- **M2 Inference.** Estimators A-D; probes and shadow evaluation; leakage, paired-seed and gradient
  tests; parameter recovery and likelihood profiles on pilot seeds.
- **M3 Freeze.** Researcher sign-off on the [R] items, then the config freeze (hash committed in
  PROGRESS.md), then main sweeps.
- **M4 Theory finalised and independently reviewed.** Numerical checks on the real simulator where
  meaningful.
- **M5 Results.** Figures and tables from saved results only; manuscript.

## 9. Deviation and decision log

| Date | Item | Type | Note |
|---|---|---|---|
| 2026-11-28 | Held-out "probes" made concrete as shadow observation-only probe episodes | Interpretation **[R]** | §5.1 |
| 2026-11-28 | Excess NLL added as a labeled secondary for H2 | Added analysis | Raw NLL stays co-primary |
| 2026-11-28 | Angle, trivial-direction and permutation-null references added to go/no-go | Added reporting | Criterion unchanged |
| 2026-11-28 | Percentile bootstrap primary; BCa and t sensitivity | New choice (plan silent) **[R]** | |
| 2026-11-28 | β/c mismatch grid {0.5,1,2}² on assumed values only | Post-plan (TA) | Descriptive |
| 2026-11-28 | Progress feature clipped to [−1,1] (grazing projections exceed by ≤ 1.2%) | Implementation detail | Max ψ change vs prototype 6e-15 |
| 2026-11-28 | Fatigue κ set to 0.05 (was 0.5 candidate) | Robustness parameter, unprespecified | κ = 0.5 silenced the threshold supervisor (rate ≈ 0 from round 3). Chosen from generator-only pilot rates, before any fit: per-round rate 0.24 → 0.015, cost 0.50 → 0.62 over the session |
| 2026-11-28 | Belief prior applies per belief parameter (not "identical across estimators") | Documentation correction | Does not affect selection |
| 2026-11-28 | Optimiser: renormalising restarts plus nuisance polish | Implementation detail | Never raises the objective |
| 2026-11-28 | Conventions: shadow rows `is_probe = True`; `matched_prefix` includes the first intervention step; unlimited budget written as −1 in result rows | Implementation detail | |
| 2026-11-28 | Sweep roles, sensitivity scope, profile grid and directional-bias definition (§6.6) | New choices (plan silent); profile grid **[R]** | Set before any main-seed data |
| 2026-11-28 | Freeze pins config hash, code hash and commit; analysis verifies provenance | Reproducibility safeguard | After pipeline review |
| 2026-11-28 | Researcher approved decisions 1-8 with conditions (§0) | Sign-off | Decision 9 approved 2026-11-29 (next row) |
| 2026-11-29 | Researcher approved decision 9 (§6.6 grids, H2 cells, sensitivity scope, margin-calibration cells, directional bias) with profile conditions 10-12 (§0) | Sign-off | Before any main-seed data |
| 2026-11-29 | Profile θ optimisation: single warm start replaced by multi-start continuation (warm start + 6-direction Fibonacci seeding + neighbour continuation); the nuisance check became an independent 11-direction final check | Implementation fix for condition 11 (grid, cells and thresholds unchanged) | On the pilot smoke profiles the single warm start missed θ optima: up to 0.06 nats at contour or minimum points, the grid minimum beaten in 3 of 42, one joint-95% membership change, and up to 498 nats at far points. Fixed before the freeze; no main-seed data existed |
| 2026-11-29 | Observation: about 5% of interventions execute WAIT, which is argmax Q\* in 1.4% of decisions under the H = 5 fixed-continuation Q, so a takeover can mean "pause" | Limitation (no change) | Found while drawing pilot illustrations, before the freeze. The likelihood is unaffected; to discuss in the paper |
| 2026-11-29 | M3 freeze: `configs/FROZEN.json` (commit 89496dc; code 94b0462; sweep hashes 7e66aeb4…, 07a458d9…). Freeze status lives in FROZEN.json; the per-config `"frozen": false` flag is stale and deliberately not edited (it is excluded from the sweep hash and the guard honours FROZEN.json) | Freeze | No main-seed data before the freeze (audit PROV checks) |
| 2026-11-29 | Main, mismatch and profile stages run on a clean tree at 89496dc; results committed in 60a1577; no deviation from the frozen plan. Profile stage: 11,289 s by the manifest timer, 16,373 s wall clock (macOS sleep on battery is excluded by the monotonic timer) | Run record | |
| 2026-11-29 | Main-run WAIT share: 7.5% of executed takeover actions in the H1 cell (pilot estimate above: about 5%). Takeovers are argmax-Q\* overrides, not WAIT-only | Measurement update (no change) | Audit SIM-4 |
| 2026-11-29 | Independent post-freeze audit (5 auditors + 5 adversarial verifiers): no critical finding; confirmed reporting issues recorded in `docs/AUDIT.md`. Resolved in documentation and the paper only; frozen code (incl. analysis.py and figures.py, which are in the freeze hash) and report.md are NOT changed | Post-freeze review | Any code-side reporting fix would need a re-freeze on the researcher's instruction |
| 2026-11-29 | Reporting revision R1 on the researcher's instruction: `analysis.py`, `analyze.py`, `figures.py` changed (reporting only), recorded in `configs/REPORTING_REVISION_R1.json`. FROZEN.json, configs, data, fits and profiles untouched; experimental code hash `11be612b…` unchanged; no rerun. New outputs in `results/main/reporting_r1/` (the frozen `results/main/analysis` and `figures` are protected and never overwritten); `experiments/verify_reporting_revision.py` checks every frozen number is identical. The pilot validation figure `likelihood_profiles.png` is retired in favour of a main-run version. `tests/test_sweeps.py::test_run_sweep_cli_refuses_main_config` asserted the pre-freeze state (no FROZEN.json) and had failed since the freeze; its precondition is updated | Reporting deviation (post-freeze, logged) | Audit open item 1 resolved; open item 2 (continuous-alpha profiles) still not run |
| 2026-11-29 | Reporting revision R2 after the strict rubric audit (`docs/RUBRIC_AUDIT.md`), on the researcher's instruction. Changes: `figures.py` only (plain labels, no in-figure category tags, print-width sizing); `analysis.py` byte-identical to R1. Also added two exploratory, post hoc reporting scripts that read saved data only: `mechanism_diagnostics.py` and extra macros in `paper_numbers.py`. Re-rendered the pilot simulator illustration (`visualize_simulator.py`, title spacing only). Recorded in `configs/REPORTING_REVISION_R2.json`; outputs in `results/main/reporting_r2/`; no rerun | Reporting deviation (post-freeze, logged) | New experiments (diverse θ\*, joint c) assessed and not run |
