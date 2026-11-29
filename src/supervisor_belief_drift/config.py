"""Explicit, frozen configuration dataclasses (shared interface; see docs/DESIGN.md §4).

Values here are the *candidate* frozen configuration chosen in Phase 0 from generator-only
diagnostics on pilot seeds (docs/DESIGN.md §3). They are not final until the freeze
recorded in PROGRESS.md; changing any default after the freeze is a logged deviation.

All configs serialise to canonical JSON (sorted keys) and hash with sha256 so every saved
result can be traced to an exact configuration.
"""
from __future__ import annotations

import dataclasses
import hashlib
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Literal

import numpy as np

SupervisorKind = Literal["recency", "betabern", "threshold_fatigue", "lapse"]


def _unit(v: tuple[float, ...]) -> tuple[float, ...]:
    a = np.asarray(v, dtype=float)
    return tuple(float(x) for x in a / np.linalg.norm(a))


@dataclass(frozen=True)
class EnvConfig:
    """Planar pushing task, reward features, reference policies and checkpoint schedule."""

    # geometry (workspace [0,1]^2)
    goal: tuple[float, float] = (0.85, 0.50)
    r_goal: float = 0.05            # success radius
    r_obs: float = 0.10             # obstacle radius
    r_obj: float = 0.03             # object radius (contact distance r_obs + r_obj)
    rho: float = 0.05               # pusher contact offset
    push_len: float = 0.04          # L
    safety_margin: float = 0.08     # M, soft collision feature margin
    obstacle_x: float = 0.5
    obstacle_y_jitter: float = 0.08  # obstacle y = 0.5 + U(-j, j) per episode
    init_x: float = 0.15
    init_y_jitter: float = 0.20      # object y = 0.5 + U(-j, j) per episode
    plan_margin: float = 0.02        # competent heuristic: line blocked within r_c + this
    recover_clear: float = 0.015     # competent heuristic: RECOVER when clearance < this
    # episode / Q
    horizon_T: int = 30              # max decision steps per episode
    q_horizon: int = 5               # H: steps in psi(s,a)
    q_gamma: float = 0.9             # discount inside psi
    # reward
    theta_star: tuple[float, float, float] = field(default_factory=lambda: _unit((2.0, 2.0, 1.0)))
    # reference policies
    competent_p_pref: float = 0.75
    novice_probs: tuple[float, ...] = (0.40, 0.10, 0.10, 0.10, 0.05, 0.25)
    # checkpoint schedule: pi_k = w_k pi_comp + (1 - w_k) pi_nov
    n_rounds: int = 10
    episodes_per_round: int = 20
    checkpoint_weights: tuple[float, ...] = tuple(k / 9 for k in range(10))


@dataclass(frozen=True)
class SupervisorConfig:
    """Data-generating supervisor. beta/c here are the TRUE generator values."""

    kind: SupervisorKind = "recency"
    b0: float = 0.5                  # recency: initial belief; betabern: prior mean m0
    alpha: float = 0.0               # recency rate
    strength: float = 2.0            # betabern prior strength s (also belief part of robustness kinds)
    beta: float = 10.0
    c: float = 0.5
    budget: int | None = None        # per-episode intervention cap; None = unlimited
    fatigue_kappa: float = 0.5       # threshold_fatigue: c_e = c * (1 + kappa * n_prev_interventions / 100)
    lapse_eps: float = 0.1           # lapse: per-decision probability attention lapses (I forced 0, unobserved)


@dataclass(frozen=True)
class ProtocolConfig:
    """Probe schedule and held-out (shadow) evaluation design."""

    probes: bool = False
    thirds: tuple[tuple[int, ...], ...] = ((0, 1, 2), (3, 4, 5, 6), (7, 8, 9))
    probe_slots: tuple[int, ...] = (1, 5, 9, 13, 17)   # within-round episode positions replaced
    probe_weight: float = 0.5                          # fixed probe policy = mixture weight 0.5
    n_eval_states: int = 5                             # J shadow initial states per seed
    eval_slots: tuple[int, ...] = (2, 6, 10, 14, 18)   # shadow episode j attaches before episode 20r+slot


@dataclass(frozen=True)
class EstimatorConfig:
    n_starts: int = 16
    belief_prior_mean: float = 0.5   # weak N(mean, sd^2) prior on b, b0, alpha
    belief_prior_sd: float = 1.0
    sigma_gamma: float = 1.0         # estimator B ridge prior sd on round intercepts (logit units)
    anchor_rho: float = 1.0          # penalty rho (|u|^2 - 1)^2 on free reward vector u
    maxiter: int = 500
    tau: float = 0.0                 # 0 = hard max; >0 = tau*logsumexp(q/tau) smoothing (sensitivity only)


@dataclass(frozen=True)
class UnitConfig:
    """One simulated dataset: environment x supervisor x protocol x seed."""

    env: EnvConfig = field(default_factory=EnvConfig)
    supervisor: SupervisorConfig = field(default_factory=SupervisorConfig)
    protocol: ProtocolConfig = field(default_factory=ProtocolConfig)
    seed: int = 0
    master_entropy: int = 20261128


PILOT_SEEDS = tuple(range(1000, 1010))  # design / go-no-go only; disjoint from main seeds
MAIN_SEEDS = tuple(range(20))


def to_dict(cfg: Any) -> dict:
    return dataclasses.asdict(cfg)


def canonical_json(cfg: Any) -> str:
    return json.dumps(to_dict(cfg), sort_keys=True, separators=(",", ":"))


def config_hash(cfg: Any) -> str:
    return hashlib.sha256(canonical_json(cfg).encode()).hexdigest()


def _tuplify(x: Any) -> Any:
    return tuple(_tuplify(v) for v in x) if isinstance(x, list) else x


def _build(cls: type, d: dict) -> Any:
    kwargs = {}
    for f in dataclasses.fields(cls):
        if f.name not in d:
            continue
        v = d[f.name]
        sub = {"env": EnvConfig, "supervisor": SupervisorConfig, "protocol": ProtocolConfig}
        kwargs[f.name] = _build(sub[f.name], v) if (cls is UnitConfig and f.name in sub) else _tuplify(v)
    return cls(**kwargs)


def unit_from_dict(d: dict) -> UnitConfig:
    return _build(UnitConfig, d)


def save_json(cfg: Any, path: Path) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(to_dict(cfg), sort_keys=True, indent=2) + "\n")
