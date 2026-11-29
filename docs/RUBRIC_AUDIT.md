# Strict rubric and scientific-quality audit (2026-11-29)

**Scope.** This audit covers the manuscript draft `paper/main.tex` at f89657a and the repository.

**Criteria.** It was checked against:
- the official CS329H Autumn 2026 requirements (https://web.stanford.edu/class/cs329h/);
- the graded proposal and the TA feedback;
- the frozen results, the theory and the post-freeze audit (`docs/AUDIT.md`).

**Method.**
- Five independent "critical grader" agents each reviewed one lens: rubric compliance, mathematics, statistics and numbers, literature and citations, and scientific validity and readability.
- Each grader's findings then went to an adversarial verifier. Severities below are the verifiers'.
- There were 83 findings in total. None is critical. Every reported number was re-derived independently, and all of them match the frozen results.

**Course requirements used.**
- Manuscript: NeurIPS style, at most 8 pages excluding references.
- Manuscript grading weights: intro 10%, methods 15%, results 20%, conclusion 5%, formatting 10%.
- Code grading: 5% for documentation (README, docstrings, pinned dependencies, fixed seeds) and 5% for functionality (reproduces every figure and table).
- Three 150-word disclosures are required. Submission is a Gradescope PDF, a code .zip and a repository link.

## Rubric-to-evidence matrix (after fixes)

| Criterion | Where it is satisfied | Status |
|---|---|---|
| Introduction & background (10%) | §1 (problem, H1–H3, contributions, course links with corrected lecture numbers: L2–3, 5–6, 7, 11, 15); §2 (three related-work strands, including MILE's fixed cost, reward/planner non-identifiability and EIL) | ok |
| Methods (15%) | §3 (Eq. 1, supervisors, A–D, probes, held-out data); §4 (A0–A3, Theorem 1, explicit design, global result, probe accounting, identifiability ≠ estimation); §5 (design, decision rules, go/no-go, **deviations from the plan**) | ok |
| Results & discussion (20%) | Table 1 (all prespecified tests with CIs); §6.1 (H1 effect sizes: d_z, %, angle, excess NLL, Brier, paired regret, bias projection, C vs B); §6.2 + Fig. 1 + Table 2 (mismatch with decision consequences); §6.3 (H3 with margin caveat); §6.4 (H2 null with label-artifact diagnosis); §7 (mechanism, three alternative readings, detectability, internal and external validity) | ok |
| Conclusion & future work (5%) | §8 (limitations; four concrete future-work items; conclusion) | ok |
| Formatting (10%) | Main text ends on p. 8 under a NeurIPS-geometry stand-in with author-year citations; review notes off; bibliography cleaned; Table 1 at native size | **author action:** compile with the official `neurips_2025.sty` |
| Code documentation (5%) | README (setup, commands, times); `requirements-lock.txt`; fixed seeds (`rng.py`); module docstrings; 239 tests | ok |
| Code functionality (5%) | Figures from `figures.py` and `visualize_simulator.py`; tables and every result number from `paper_numbers.py` | partial: the joint-region panels of the profile figure need the gitignored raw grids (README) |
| External-code attribution | README "Code provenance"; Reproducibility paragraph | ok (none adapted) |
| Three disclosures | Headed placeholders after the references | **author writes them** |
| Submission (PDF + zip + repo link) | — | **author action:** push or share the repository (agents never push) |
| Proposal: H1/H2/H3, co-primary and secondary endpoints, paired bootstrap, seed-level reporting | Table 1, §6, App. B Fig. 3 | ok |
| Proposal: likelihood profiles with/without probes | §6.4, App. B Fig. 2 | ok |
| Proposal: robustness supervisors, budgets, α/b0 grid | §3, §5, §6.1, §6.5 | ok |
| Proposal: go/no-go, failure cases, deviations | §5, §6.2–6.3 | ok |
| TA: β/c misspecification in the core | §6.2, §7, Fig. 1, Table 2 | ok |
| TA: two-feature identifiability with probes | §4, App. A (full proofs of Theorems 1–2) | ok; **the author must verify the proofs** |
| TA: optional YAM check | §5, deviation (v) | not run, and stated |

## Prioritised weaknesses and what was done

Items 1–8 were fixed with reporting-only changes: text, `paper_numbers.py`, the figures under reporting revision R2, and `mechanism_diagnostics.py`. No new experiment was run.

1. **The comparison behind the headline was not scaled or explained** (V1–V3, S3).
   - The 35–161× ratio is dropped.
   - §7 now gives the logit-scale sizes: realised drift 0.17 logits against a 2.5–5 logit cost shift.
   - It adds the support fact: at c×2 the assumed threshold exceeds Δ for every belief in 99% of decisions.
   - It adds the scale-homogeneity argument (a β error keeps the threshold in place; a c error moves it).
   - It states three alternative readings: size versus kind, geometry, and fixed reward scale.
   - The title is scoped to "in a controlled simulation".
2. **B's robustness was overstated** (S1, V4). It is now limited to the H1 cell, given with mean and seed bounds, stated to hold by construction, and contrasted with the recency α\*=0 cell (mean 21°, seeds up to 68°).
3. **Decision consequences of the mismatch were missing** (V5, S7). Table 2 now has a ranking-accuracy column (0.99 → 0.36 at c×2) and seed ranges, and the text gives regret.
4. **Course-lecture numbers were wrong** (C1, LIT-2): L10 and L12–13 were cited for the wrong topics and L7 was missing. They are corrected.
5. **There was no deviations-from-plan statement** (C5, C10). A six-item paragraph was added, covering the shadow-episode interpretation, the interval method, pilot-set constants, WAIT takeovers, YAM and the ablations not run.
6. **Some prespecified or secondary items were not reported**: Brier, go/no-go, sensitivity, the directional bias, the C-vs-B comparison, and CIs for the fatigue and budget claims (C8, C9, C14, C15, S12, V7, V8). All are now reported.
7. **Theory statements were stronger than the proofs** (T1–T9, T12). Fixes:
   - The main-text design now states its reference policies and conditions.
   - The Fisher accounting holds the outcome history fixed, and the "iff" is replaced.
   - "Explains" is replaced by "consistent with, in the six correctly specified pairs".
   - The pseudo-true parameter is (θ, b0, α).
   - The α\*=0 flip is called a reflection.
   - Notation is consistent, and the theorem is evaluated at η\*.
   - The global proof is written out in full.
   - The three-feature condition is stated.
8. **Formatting and literature** (C2, C4, LIT-1, LIT-3–7, LIT-12–14, R2). Fixes:
   - Review notes are off, and the "from proposal" bibliography notes are removed.
   - Five verified-missing references are added.
   - The DAgger citation and the Skalse citation are corrected, and Efron is now cited.
   - The non-monotone human trust–correction evidence is added as an external-validity threat.
   - Table 1 is rescaled, figures use plain labels at print width, and the simulator figure's overlapping titles are fixed.
9. **Remaining items need the author.**
   - Compile with the official style and re-check the page count.
   - Verify App. A personally.
   - Write the three disclosures.
   - Push or share the repository, tagging 89496dc (freeze) and the submission commit.
   - Decide whether to include the 12 MB of profile grids in the code .zip.
   - Confirm on Ed whether appendices and disclosures count toward the page limit.
10. **Remaining scientific limitations, stated in the paper and not fixable without new runs:** one θ\*, fixed true β\*/c\*, synthetic supervision, non-discriminative H3 margins, and a coarse α grid at α\*=0.

## Would new experiments materially help?

The verifiers' consensus is that **neither is required**. The weaknesses that mattered were in framing and scaling, and are fixed above.

- **Diverse θ\*.** This tests reading (ii), geometry, but it confounds direction with the supervision regime: with c fixed, the intervention rate rises to about 30%. The mechanism is predicted to recur, because Δ exceeds 2c in under 2% of decisions for every direction checked, so only the size of the effect would change. If run at all, use a small, labelled, post-freeze extension: three directions with similar regimes, on the H1 cell, comparing matched with c×{0.5, 2}.
- **Joint cost estimation.** B already acts as a free-intercept estimator. Theory predicts (b0, c) confounding at small α. A C+c variant would change at most one sentence of the conclusion.
- **Cheapest informative option, if any.** A finer cost dose-response (c ratios 0.8–1.25) on the existing data: one config file, no new data, about a minute of CPU. It would test "size versus kind" directly. Not run (scope locked); this is the researcher's decision.

## Final check of the revised manuscript (2026-11-29)

Three further independent read-only checkers reviewed the revised manuscript.

**Audit fixes and regressions.**
- All 55 findings of minor severity or above were addressed, or left as justified author actions.
- One pre-existing mathematical slip was found and fixed. Theorem 2(d) needs both reference policies on action 0, not merely h = 0.
- Other fixes made:
  - the sweep size is now "26 configurations × 2 arms";
  - a broken cross-reference is repaired;
  - B's robustness is now split into the β-correct and β-wrong rows;
  - the toy-design reversals are stated;
  - the small-α confounding claim is restricted to what is proved;
  - the R2 diagnostics are labelled post hoc;
  - the deviation-log scope is corrected;
  - bound statements are now rounded conservatively.

**Numbers.** Every number was recomputed independently. None is wrong in substance, and none is mislabelled.

**Citations.**
- All five added references were verified, and the lecture mapping was confirmed against the course page.
- The Reddy et al. sentence was corrected, "non-monotone" was replaced with "opposite direction in some conditions", and White (1982) was added for misspecification.

**Layout.** The Reproducibility statement was moved after the references. The main text now ends at about 70% of page 8.
