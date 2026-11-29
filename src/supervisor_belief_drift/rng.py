"""Addressable random streams (shared interface; docs/DESIGN.md §4.3).

Every random draw comes from SeedSequence(master_entropy, spawn_key=(seed, component, *sub)).
Streams are keyed by *what* they randomise (episode slot, probe slot, ...), never by the
experimental condition, so paired conditions of one seed share common random numbers.
Estimators and metrics use no randomness except the bootstrap stream.
"""
from __future__ import annotations

import numpy as np

COMPONENT: dict[str, int] = {
    "train_init": 0,      # (episode,)      initial object/obstacle draws, ordinary episodes
    "robot_train": 1,     # (episode,)      robot action uniforms, shape (T,)
    "sup_train": 2,       # (episode,)      supervisor decision uniforms, shape (T,)
    "probe_schedule": 3,  # ()              probe-round draw, one per third
    "probe_init": 4,      # (probe_slot j,) matched probe initial state (same in all probe rounds)
    "robot_probe": 5,     # (probe_slot j,) matched probe robot uniforms (same in all probe rounds)
    "eval_init": 6,       # (eval j,)       shadow held-out initial states
    "robot_eval": 7,      # (eval j,)       shadow held-out robot uniforms
    "label_eval": 8,      # (round r, eval j) shadow held-out label uniforms, shape (T,)
    "sup_latent": 9,      # (episode,)      robustness latents (attention lapses), shape (T,)
    "label_eval_latent": 10,  # (round r, eval j) lapse latents for shadow labels, shape (T,)
    "bootstrap": 50,      # (comparison id,) bootstrap resample indices
    "perm_null": 51,      # (cell, perm k)  go/no-go label-permutation null (diagnostic only)
    "fresh_init": 200,    # (episode,)      theory fresh-state control: new initial states (diagnostic only)
    "fresh_robot": 201,   # (episode,)      theory fresh-state control: new robot uniforms (diagnostic only)
}


def stream(master_entropy: int, seed: int, component: str, *sub: int) -> np.random.Generator:
    """Independent generator for (seed, component, *sub). Deterministic, order-independent."""
    key = (int(seed), COMPONENT[component]) + tuple(int(s) for s in sub)
    return np.random.default_rng(np.random.SeedSequence(master_entropy, spawn_key=key))


def probe_rounds(master_entropy: int, seed: int, thirds: tuple[tuple[int, ...], ...]) -> tuple[int, ...]:
    """One probe round drawn uniformly within each third; depends on the seed only."""
    g = stream(master_entropy, seed, "probe_schedule")
    return tuple(int(g.choice(np.asarray(part))) for part in thirds)
