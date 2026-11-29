# Shared agent instructions

Read `docs/SPEC.md` in full before writing code. It is the authoritative experimental contract. Read `docs/THEORY.md` before working on identifiability. The researcher must understand, verify, and approve the code, math and findings; respect course AI-use and disclosure rules.

- Start by checking git status, existing files, and available tests. Do not overwrite another agent's work. Work in a separate branch or worktree; use small commits and do not push without explicit approval.
- Start with a CPU-only, standalone simulation. No robot access, real human data, private lab repos, external services or unnecessary ML frameworks.
- Separate simulator ground truth, observed training data, and evaluation truth. Only the belief oracle gets true beliefs as estimator input; never give true reward to a fitted estimator. In matched conditions, known beta and c are allowed. Avoid leakage through initialization, hyperparameter tuning, or hidden fields.
- Implement and validate one phase at a time. Prioritize numerical stability, deterministic seeds, unit tests and honest reporting over sophisticated visuals.
- Freeze settings and evaluation splits before inspecting main results. Log any deviations from the approved plan and distinguish exploratory analyses. Never invent results, citations, proofs, logs, or successful tests. Do not discard seeds for unfavorable results.
- Keep code simple, with explicit configuration, typed/documented interfaces and small testable functions. Provide exact commands and test outputs in handoff notes. Include failed runs and blockers.
- Record assumptions, experiment configuration, git revision, seed, convergence diagnostics and software versions. Produce paper figures from saved results rather than hand-entered data.
- Do not add unapproved dependencies or publish course/private lab material. No claims of completed experiments in README until verified.

First milestone: simulator + static estimator + zero-drift smoke test, with reward cosine > 0.9 as a planned go/no-go criterion (report honestly if it fails). Stop to review before expanding to full sweeps.
