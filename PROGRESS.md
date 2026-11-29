# Progress log

The branch is `phase1-foundation`. Nothing has been pushed. This log records results only from code
that was actually run, together with the commands that ran it.

## Milestone checklist
- [x] **M0 Audit and design.** `docs/DESIGN.md` and the shared interfaces (`config.py`, `rng.py`,
  `data.py`).
- [ ] **M1 Foundation.** Environment, policies, supervisors, simulator, stationary estimator, tests
  and the go/no-go run.
- [ ] **M2 Inference.** Estimators A-D, probes, shadow evaluation, leakage and gradient tests,
  parameter recovery and likelihood profiles.
- [ ] **M3 Freeze.** Researcher sign-off on the [R] items in DESIGN.md, then the config freeze with its
  hash recorded here, then main sweeps on seeds 0-19.
- [ ] **M4 Theory** finalised and independently reviewed.
- [ ] **M5 Results.** Figures, tables, failure analysis and manuscript.

## Log

### 2026-11-28 — M0
- I extracted the submitted plan from `private/` (macOS Vision OCR) for reference only. It is not
  committed, and `private/` is gitignored.
- A Phase 0 workflow ran six agents: spec audit, simulator prototype, evaluation prototype, theory
  draft, and adversarial reviews of the designs and of the theory. All prototype code is scratch
  only. The prototypes used pilot seeds 1000-1004 and no main seeds. Their findings are summarised in
  DESIGN.md §1.
- The theory draft is in `docs/IDENTIFIABILITY.md` and `experiments/theory/`. The reviewer confirmed
  Lemmas 1-4 and Theorems 1, 2 and 2′. The reviewer flagged one error (the local part of
  Counterexample 3) and one misattribution (the Fisher probe benefit). Both corrections are pending.

## Open questions for the researcher
Each has a default in DESIGN.md, marked [R]. They are needed before M3, not before M1 or M2.
