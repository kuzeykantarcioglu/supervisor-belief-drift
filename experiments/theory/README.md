# Theory checks

`verify_identifiability.py` numerically checks the statements in `docs/IDENTIFIABILITY.md`. That document covers the identifiability of η = (φ, b0, α) with frozen-policy probes in two features: local and global results. It also covers an extension to three features, η = (θ ∈ S², b0, α).

The script is deterministic, uses only numpy and scipy, and runs on CPU in about 4 minutes. Block 8 also imports the shared primitives in `supervisor_belief_drift.model`, to check that the theory's Δ is the generator's Δ.

```
.venv/bin/python experiments/theory/verify_identifiability.py
```

What it checks, by output block:

1. Analytic belief derivatives and the Δ and p Jacobians, against finite differences.
2. The closed-form 3×3 minor of Theorem 1 and Corollary 1, including designs where C1 or C2 is identically zero.
3. The global inversion of Theorem 2 and full-circle multistart solution sets, including α* = 1 with k = 0 and a second calibration state. Also Counterexamples 1–5; for Counterexample 3, the tie point is identified but the map is not locally injective.
4. The degeneracy rank table, with the scaling near α = 1 and an identified rank-2 case. Also confounding when β and c are unknown.
5. Fisher information and Cramér–Rao SEs on toy protocol-like designs, comparing four arms: none, probe, and the fresh-state and round-matched-scale controls. Also the per-state-nuisance variant.
6. Population likelihood profiles for the none, probe and fresh-state control arms.
7. The misspecified-(β, c) pseudo-true table, plus a check over seeds 0–5 of whether the reversed reward is the global optimum.
8. The three-feature extension:
   - the 4-column Jacobian, the cyclic det M formula, Theorem 3 and Proposition 10 (Beta-Bernoulli);
   - the Corollary 2 grid and the Theorem 4 full-sphere solution sets;
   - a random design shaped like the simulator, with an eligibility mask.

These are theory toys with population probabilities. They are not the SPEC pushing simulator and are not experimental results. The toy designs use numpy `default_rng` seeds, which are unrelated to the simulator's seed streams.
