# Learning from Human Interventions under Changing Supervisor Beliefs

A controlled simulation and theoretical study of whether evolving supervisor expectations bias inverse reward learning from human interventions.

A decline in interventions may reflect improved robot competence, increased supervisor confidence, or both. We compare stationary and dynamic intervention models and use matched frozen-policy probes to separate these effects under controlled assumptions.

## Research questions
- H1: Does modeling belief drift improve intervention prediction and reward recovery under misspecified supervisor dynamics?
- H2: Do frozen-policy probes improve recovery at a fixed data budget?
- H3: Is the dynamic model practically equivalent to the stationary model when beliefs are constant?

## Status
The configs and code were frozen on 2026-11-29 (`configs/FROZEN.json`). The main experiments ran
on seeds 0-19 and their results are in `results/main/` and `results/mismatch/`, with the analysis in
`results/main/analysis/report.md`. An independent audit is in `docs/AUDIT.md`. In summary:
- H1 (confirmatory) passes, with a small effect: 0.006 nats per decision and 0.75° of reward angle.
- H3 (confirmatory) passes, but the prespecified margins barely discriminate.
- H2 (probes) is null on every estimation endpoint.
- β/c misspecification is the dominant failure mode.

`paper/OUTLINE.md` organises the manuscript around these findings. The theory in
`docs/IDENTIFIABILITY.md` is an AI-drafted, adversarially reviewed draft that the researcher has not
yet verified. The core study uses synthetic supervision, not physical-robot or human-subject data.
See `PROGRESS.md` for the current state and `docs/DESIGN.md` for the design.

## Development
See [the experimental specification](docs/SPEC.md) and [agent instructions](AGENTS.md). Use Python 3.11+, NumPy, SciPy, Matplotlib and pytest as initial dependencies. Tests: `.venv/bin/python -m pytest -q`. Pilot go/no-go: `.venv/bin/python experiments/gonogo.py`.
The full list of tested commands is in `PROGRESS.md` (Reproduce).

Stanford CS329H individual course research project. All reported results must be reproducible; no claims of real-world validation are made.
