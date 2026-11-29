# Learning from Human Interventions under Changing Supervisor Beliefs

A controlled simulation and theoretical study of whether evolving supervisor expectations bias inverse reward learning from human interventions.

A decline in interventions may reflect improved robot competence, increased supervisor confidence, or both. We compare stationary and dynamic intervention models and use matched frozen-policy probes to separate these effects under controlled assumptions.

## Research questions
- H1: Does modeling belief drift improve intervention prediction and reward recovery under misspecified supervisor dynamics?
- H2: Do frozen-policy probes improve recovery at a fixed data budget?
- H3: Is the dynamic model practically equivalent to the stationary model when beliefs are constant?

## Status
Implementation in progress. No experimental or theoretical results are claimed yet. The core study uses synthetic supervision, not physical-robot or human-subject data.

## Development
See [the experimental specification](docs/SPEC.md) and [agent instructions](AGENTS.md). Use Python 3.11+, NumPy, SciPy, Matplotlib and pytest as initial dependencies. Setup and experiment commands will be documented after they have been implemented and tested.

Stanford CS329H individual course research project. All reported results must be reproducible; no claims of real-world validation are made.
