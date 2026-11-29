# Independent audit of the frozen main results (2026-11-29)

**Scope.** This audit covers the results produced on frozen code: `configs/FROZEN.json`, commit
89496dc. They were committed in 60a1577.

**Method.** A workflow ran five independent auditors, each assigned one dimension. Each auditor's
findings then went to an adversarial verifier told to refute them.

- The dimensions were: confirmatory statistics; provenance and determinism; simulator and evaluation
  validity; likelihood profiles and H2; and reporting and figures.
- Auditors were told not to modify the repository and to recompute rather than trust the project's
  conclusions. Their scratch scripts are in the session scratchpad and are not part of the repository.
- The full per-agent transcript is in the session's workflow journal.

**Bottom line.** No finding is critical.

- **H1 and H3.** Both decisions were reproduced exactly with independent code.
  - H1 (primary cell): A − C NLL = 0.0063 [0.0034, 0.0095]; C − A cos = 4.7e-4 [1.8e-4, 7.8e-4]. PASS.
  - H3: IUT PASS.
- **Provenance.**
  - The freeze hashes match.
  - The data were bit-identical on re-simulation.
  - Fits were bit-identical on refit.
  - `analyze.py` reproduced every output byte-for-byte.
- **Leakage.** The checks found none: shadow-label attack, disjoint held-out states, and estimator
  input-randomisation tests.
- **Fixes.** The confirmed issues concern interpretation and reporting. They are fixed in the
  documentation and the paper outline, not in frozen code. `analysis.py` and `figures.py` are inside
  the freeze hash, so changing the report or figure code would need a re-freeze on the researcher's
  instruction (see "Open items").

## Checks that passed (selected, with numbers)

**Statistics**
- H1 and H3 were recomputed with an independent bootstrap stream; the results match `analysis.json`
  with max abs diff 0.
- Three further RNG streams all keep the H1 lower bounds above 0: NLL 0.00334-0.00345, cosine
  1.81e-4 to 1.91e-4.
- Only `fit_group == matched` rows enter confirmatory numbers. Exactly 120 rows are confirmatory.
- Seeds are paired 0-19. Resampling uses one shared 10,000 × 20 matrix per family.
- Held-out NLL was re-derived from raw arrays and matches to ≤ 1.1e-16. Recovery regret was
  re-derived under the true reward (condition 4) and matches exactly.
- In the 9 of 20 seeds per α\* = 0 cell where α̂ = 0, C reproduces A exactly, as nesting implies.

**Provenance**
- Sweep and freeze-code hashes recomputed: they match FROZEN.json.
- `git diff 89496dc..60a1577` touches only `results/`.
- Manifests record `git_dirty false` and the matching hashes.
- All 1040 raw datasets were re-hashed with 0 mismatches.
- Re-simulating two (cell, seed) units from scratch gave bit-identical data and 0 differing fit
  values across all fit groups.
- The 240 matched mismatch rows equal the main rows.

**Simulator and evaluation**
- Belief recursion: max error 0 over all 1040 datasets. The pre-update belief is used, so there is
  no off-by-one.
- Generator probabilities: max error 0.
- Held-out and training states: 0 exact matches.
- Shadow trajectories are identical across rounds and across all 52 cells of a seed.
- Perturbing evaluation labels or uniforms leaves the training data bit-identical (condition 1).
- Fits do not change when evaluation labels are flipped, evaluation ψ is randomised or θ\* is negated.
- The autonomous counterfactual matches an independent rerun in 1000 of 1000 episodes (condition 3).

**Profiles**
- The flag counts reproduce from the raw npz files: 0 truncated, 153 at a parameter boundary,
  80 with the argmin on an edge, 14 nuisance-flagged.
- The refined surface is ≤ the warm start everywhere.
- Every profile converged with at most 23 of 25 sweeps.
- Independent re-optimisation with 30 random starts matches the stored values near the region.
- The sign conventions are consistent.

## Confirmed findings and their resolution

Severity is the verifier's corrected severity.

| ID | Sev. | Finding | Resolution |
|---|---|---|---|
| F1 / H2-NLL / PROF-7 | major | The H2 raw-NLL "probe benefit" in the H1 cell is not an estimation gain (C noprobe − probe 0.0019 [0.0007, 0.0030]). In drifting cells the held-out **labels** are drawn from each arm's own true belief path, so they differ between arms. Oracle NLL moves by 0.0023 [0.0010, 0.0035]. A and D shift too: 0.0024 and 0.0021. C's excess NLL (KL to the generator) difference is −1.6e-5 [−1.6e-4, 1.3e-4]. In the α\* = 0 cells the label difference is exactly 0. | The prespecified raw-NLL interval is kept as computed. The paper reports H2 as **null on every estimation endpoint**, leads the H2 prediction discussion with excess NLL, and states the label-path explanation. The phrase "NLL favours the probe arm" was removed from the outline. |
| PROF-1 / F3 / PROF-6 | major | At α\* = 0 the approved α grid step (0.0025) is about 5 SE in recency-a0-b00.2 and 1-2 SE in a0-b00.8. Consequences: (1) `width95_alpha` = 0 in all 40 a0-b00.2 profiles; (2) the deviance is referenced to the grid minimum, which can sit up to 1.94 nats above the fit (2ΔNLL understated by up to 3.9); (3) b0 sets shift compared with continuous-α profiles; (4) some joint regions are split. Per-seed width differences are 0 or ±1 grid step. | The grid is unchanged (approved, decision 9). The paper states that profile widths in the α\* = 0 cells are below grid resolution and not interpretable. H2 statements there rest on Fisher SEs, under the boundary caveat F10. A resolution diagnostic, `grid_min − fit_nll`, is quoted: > 0.1 nats in 67 of 280 profiles. |
| PROF-2 | minor | The "probe arm's b0 interval is wider in a0-b00.8" result is grid-fragile. With continuous α the difference is −0.0087 [−0.0188, ≈0]. The Fisher se_b0 difference includes 0. The α-direction result is robust: Fisher se_α is larger with probes in 20 of 20 seeds (about 9%), though this is at a boundary truth. | The outline was softened: "no tightening; if anything slightly looser in α (boundary caveat)". |
| H3-margins / F2 | minor/note | The H3 margins barely discriminate. Applying the same 90% TOST to all 52 cells, 33 pass, including the H1 primary cell. 23 of the passing cells also show C > A significantly. All 19 failures are recency α > 0 cells and fail on NLL only. No cell can fail the cosine margin: the largest single-seed \|Δcos\| is 0.039, and the reward-agnostic direction is at 0.038 from θ\*. The H3 intervals use about 1/60 of the NLL margin. | Margins are unchanged (condition 5). The paper reports H3 as passed under the rule, with these numbers stated next to the PASS. This was anticipated in DESIGN §1 before the freeze. |
| F10 / PROF-8 | minor | Observed-Fisher SEs are bootstrapped at the α = 0 boundary, where α̂ = 0 in 8-9 of 20 fits per arm. Wald SEs are invalid there. | The boundary and misspecification caveat in the paper is extended from the LR thresholds to the Fisher SEs. The H3-cell se_α rows are marked non-interpretable. |
| F7 | note | The H1 cosine gain is sub-degree (0.75°). With any c misspecification, C collapses to A (α̂ ≤ 1e-8) in 20 of 20 seeds, in 6 of 8 mismatched cells. At β×2, c×1, C wins on NLL but loses on cosine: −0.0017 [−0.0028, −0.0009]. | This is in the paper story. The β×2 cell is cited as a concrete case of "NLL gains alone do not establish reward recovery". |
| outline C≈D / SIM-1 | minor | "C within ~0.001 nats of D in every cell" is false for threshold-fatigue cells. There C beats the belief oracle by 0.031 nats, because D has a fixed c while C's belief path absorbs the cost drift. | Outline corrected. |
| PROF-4 | minor | Of the 153 boundary profiles, 80 are α = 0 contacts in the α\* = 0 cells and 73 are b0 = 0/1 contacts in drifting recency cells. | Outline corrected. |
| SIM-4 / SIM-5 | minor/note | Takeovers execute argmax Q\* and are not WAIT-only. WAIT is 7.5% of takeover actions in the H1 cell. In 22% of takeovers the robot's own action is executed anyway. | Outline corrected; DESIGN §9 updated. |
| SIM-6 | note | The H1 belief range is compressed (0.43 → 0.73 while autonomous success goes 0.07 → 0.96). This comes mainly from the cumulative-mean Beta-Bernoulli rule. Rescues shift belief up by about 0.2-0.3, which compresses the range only modestly. | Discussed in the paper as context for the small H1 effect. |
| SIM-8 | note | b0 twins share 86-98% of episodes in drifting recency cells. Cell counts overstate independent evidence. | The paper says "about half as many independent data configurations as cells". |
| SIM-9 | note | "True reward" means the H = 5 fixed-continuation surrogate Q\* = ψ·θ\*, not environment return. | Stated next to the regret results. |
| SIM-7 | note | The held-out set is 5 autonomous trajectories at w = 0.5 per seed, about 116 distinct states, of which 75% are recovery states. No distribution-matching confound was found for H2. | Stated in the methods. |
| SIM-2 / SIM-3 / F12 | minor/note | Stale DESIGN text: b0 convergence time; "robot-only success not defined"; uniforms "shared across rounds". | DESIGN corrected (§1, §3, §6.6). |
| F4 / PROV-4 | minor/note | README and PROGRESS still said no main results existed. No §9 row recorded the freeze or main runs. Config `"frozen": false` flags are stale. | README, PROGRESS and DESIGN §9 updated. The configs are not edited because they are frozen; the guard uses FROZEN.json. |
| F6 | minor | `report.md` has no interpretive prose. The "Intervention rate by round" section is empty; its content is in the figure and `intervention_by_round__table.csv`. | Interpretation lives in the paper and in this file. `report.md` is unchanged because it is a frozen artifact. |
| F5 / PROF-3 | minor | The interval-agreement table omits H2_budget (3 disagreements) and mismatch (13, mostly ≈1e-8 differences where C collapsed to A). It also calls H2 rows "decision-relevant". Among the 42 H2-profile/SE intervals, 8 exclude 0, 6 of them in the α\* = 0 boundary cells; the six quantities are correlated. | The paper reports all of these counts, labels the H2 rows as estimation, and notes the multiplicity. |
| F11 | minor | The H2 section omits non-converged counts. There are 8 non-converged matched C fits overall, one in the H2 probe-arm cell recency-a0.3-b00.2-P1. | The paper quotes the counts from `convergence__table.csv`. No fit was dropped. |
| PROV-1 / PROF-5 / F8 | minor | `results/main/figures/likelihood_profiles.png` is drawn from **pilot validation** profiles. These were computed with the pre-fix single-warm-start code and are not hash-pinned. The figure is titled "VALIDATION … not H2 evidence". | It is excluded from the main-results figures. If used at all, it is captioned as a pilot illustration made with the pre-fix single-start profile. `h2_profiles.png` (main data) is the profile figure. |
| F9 | minor | Readability: `h2_profiles.png` uses a 0-0.6 α axis in every panel, so narrow profiles look like lines. `paired_differences.png` draws only the +0.02 NLL margin. The `matched_prefix.png` legend overlaps a line. | These are noted for the camera-ready figures. Fixing them needs a figure-code change, which is in the freeze hash (see "Open items"). |
| F13 | note | The independent final nuisance check covers 2.5-8% of grid points. The largest miss is 15.9 nats at a far point (2ΔNLL 1213). Near the region the misses are ≤ 6.6e-4. | The paper states that θ is verified near the 95% regions and only spot-checked far away. |
| PROV-2 / PROV-3 / PROV-5 / PROF-9 / F14 | note | (1) The key `compute_source_sha256` means freeze-code hash in FROZEN.json but compute-only hash in manifests; each matches its function. (2) The profile timer excludes sleep: 11,289 s against 16,373 s wall clock. (3) The profiles manifest has a placeholder `sweep_config_hash` (sha256 of "[]"). (4) The two report sections use different bootstrap streams for the same SE difference. (5) Two section category labels are inconsistent. | Documented here. The paper uses the wall clock and cites one bootstrap family. |

## Open items (need the researcher's decision; not done)

1. **Report and figure code fixes.** These are the F2/F1 caveat text in `report.md`, the H2_budget
   and mismatch rows in the agreement table, the F9 figure readability fixes, and switching
   `likelihood_profiles.png` to the main profiles. All touch `analysis.py` and `figures.py`, which
   are in the freeze hash, so they would need a logged re-freeze of reporting code only. No compute
   change is involved, so the datasets, fits and profiles would be reused via the resume key.
2. **Continuous-α profile supplement.** An exploratory, labelled continuous-α or finer-grid profile
   for the α\* = 0 cells is not run, because scope is locked. The auditors' scratch computations
   indicate what it would show (PROF-1, PROF-2).
