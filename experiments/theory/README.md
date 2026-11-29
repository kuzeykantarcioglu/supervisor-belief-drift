# Theory checks

Two scripts. `verify_identifiability.py` checks the statements in `docs/IDENTIFIABILITY.md` on theory toys. `simulator_rank.py` checks the local rank condition and Cramér–Rao bounds on realised designs of the actual simulator, for pilot seeds only.

## verify_identifiability.py

`docs/IDENTIFIABILITY.md` covers the identifiability of η = (φ, b0, α) with frozen-policy probes in two features: local and global results. It also covers an extension to three features, η = (θ ∈ S², b0, α).

The script is deterministic, uses only numpy and scipy, and runs on CPU in about 4 minutes. Block 8 also imports the shared primitives in `supervisor_belief_drift.model`, to check that the theory's Δ is the generator's Δ.

```
.venv/bin/python experiments/theory/verify_identifiability.py
```

What it checks, by output block:

1. Analytic belief derivatives and the Δ and p Jacobians, against finite differences.
2. The closed-form 3×3 minor of Theorem 1 and Corollary 1, including designs where C1 or C2 is identically zero.
3. Global inversion and solution sets:
   - the global inversion of Theorem 2 and full-circle multistart solution sets, including α* = 1 with k = 0 and a second calibration state;
   - Counterexamples 1–5. For Counterexample 2 this includes the third equivalent point (−π/3, 0.8, 0.158312) and a multistart that finds exactly three solutions. For Counterexample 3, the tie point is identified but the map is not locally injective.
4. Degeneracies and confounding:
   - the degeneracy rank table, with the scaling near α = 1 and an identified rank-2 case;
   - the α = 1, k = 0 case of Proposition 2(d);
   - confounding when β and c are unknown.
5. Fisher information and Cramér–Rao SEs on toy protocol-like designs, comparing four arms: none, probe, and the fresh-state and round-matched-scale controls. Also the per-state-nuisance variant.
6. Population likelihood profiles for the none, probe and fresh-state control arms.
7. The misspecified-(β, c) pseudo-true table, plus a check over seeds 0–5 of whether the reversed reward is the global optimum.
8. The three-feature extension:
   - the 4-column Jacobian, the cyclic det M formula, Theorem 3 and Proposition 10 (Beta-Bernoulli);
   - the Corollary 2 grid and the Theorem 4 full-sphere solution sets;
   - a random design shaped like the simulator, with an eligibility mask;
   - the (t, f) chart artefact against an orthonormal frame, and the chart-free Theorem 3 in the projection chart, including θ* = e₃;
   - one cell per episode reaching rank 4.

These are theory toys with population probabilities. They are not the SPEC pushing simulator and are not experimental results. The toy designs use numpy `default_rng` seeds, which are unrelated to the simulator's seed streams.

## simulator_rank.py

This is **Numerical evidence (pilot)**, summarised in `docs/IDENTIFIABILITY.md` §9.1. On realised designs of `supervisor_belief_drift.simulate`, it computes three things for the eligible-decision intervention probabilities, at the true parameters with the true argmax frozen:

- the rank and conditioning of the Jacobian with respect to (θ in an orthonormal tangent chart, b0, α);
- the Fisher information;
- the Cramér–Rao SEs.

It compares these with the validation fits in `results/pilot/validation/`.

```
.venv/bin/python experiments/theory/simulator_rank.py --workers 10
```

- **Design.** Recency supervisor with matched β and c, α* ∈ {0, 0.05, 0.3} × b0* ∈ {0.2, 0.8} × budget {unlimited, 3} × pilot seeds 1000–1009. The script refuses main seeds.
- **Arms.** It compares four arms: `none`, `probe`, and two fresh-state controls, `fresh_probe` and `fresh_ord`. The controls draw from the registered diagnostic-only streams `fresh_init` (200) and `fresh_robot` (201) in `rng.COMPONENT`. The fresh-state controls and every comparison against them are an **additional exploratory analysis motivated by pilot results** (`docs/DESIGN.md` §0, condition 7), not part of the prespecified protocol; the output tables, the `category` column of the CSVs and the `fresh_state_control` entry of `simulator_rank_summary.json` carry this label.
- **Outputs.** It writes to `results/pilot/theory/`, and takes about 4 minutes with 10 workers.

The results are local, conditional on the realised design, and are not H1–H3 evidence.
