"""Scripted reference policies, checkpoint mixtures and the frozen probe policy (docs/DESIGN.md §3).

None of these depends on theta*: the "known" reference policies cannot leak the reward.

  pi_comp(a|s)  = competent_p_pref on the competent mode, the rest spread uniformly over the
                  other A - 1 actions
  pi_nov(a|s)   = EnvConfig.novice_probs (state independent)
  pi_k          = w_k pi_comp + (1 - w_k) pi_nov, w_k = EnvConfig.checkpoint_weights[k]
  probe policy  = the same mixture with w = ProtocolConfig.probe_weight

Robot actions are sampled from a pre-drawn uniform u by inverse CDF (``sample_action``), so every
episode consumes exactly one uniform per step whatever the policy; random streams stay aligned
across conditions.
"""
from __future__ import annotations

import numpy as np

from .config import EnvConfig, ProtocolConfig
from .env import A, competent_mode  # competent_mode lives in env (it is also the psi continuation)

__all__ = ["competent_mode", "pi_competent", "pi_novice", "mixture", "checkpoint_weight",
           "checkpoint_policy", "probe_policy", "reference_policies", "sample_action"]


def pi_competent(p: np.ndarray, z: np.ndarray, cfg: EnvConfig) -> np.ndarray:
    """(B, A) competent reference policy at object positions p and obstacles z (B, 2)."""
    mode = competent_mode(p, z, cfg)
    pi = np.full((mode.shape[0], A), (1.0 - cfg.competent_p_pref) / (A - 1))
    pi[np.arange(mode.shape[0]), mode] = cfg.competent_p_pref
    return pi


def pi_novice(n: int, cfg: EnvConfig) -> np.ndarray:
    """(n, A) state-independent novice policy: goal-greedy, obstacle-blind, hesitant."""
    probs = np.asarray(cfg.novice_probs, dtype=np.float64)
    if probs.shape != (A,):
        raise ValueError(f"novice_probs must have {A} entries")
    return np.tile(probs, (n, 1))


def reference_policies(p: np.ndarray, z: np.ndarray, cfg: EnvConfig) -> tuple[np.ndarray, np.ndarray]:
    """(pi_nov, pi_comp), each (B, A)."""
    return pi_novice(p.shape[0], cfg), pi_competent(p, z, cfg)


def mixture(w: float, pi_comp: np.ndarray, pi_nov: np.ndarray) -> np.ndarray:
    """w pi_comp + (1 - w) pi_nov."""
    return w * pi_comp + (1.0 - w) * pi_nov


def checkpoint_weight(k: int, cfg: EnvConfig) -> float:
    """Competence weight w_k of checkpoint (round) k."""
    return float(cfg.checkpoint_weights[k])


def checkpoint_policy(k: int, p: np.ndarray, z: np.ndarray, cfg: EnvConfig) -> np.ndarray:
    """(B, A) robot policy at checkpoint k."""
    pi_nov, pi_comp = reference_policies(p, z, cfg)
    return mixture(checkpoint_weight(k, cfg), pi_comp, pi_nov)


def probe_policy(p: np.ndarray, z: np.ndarray, cfg: EnvConfig, protocol: ProtocolConfig) -> np.ndarray:
    """(B, A) frozen probe policy (mixture weight protocol.probe_weight)."""
    pi_nov, pi_comp = reference_policies(p, z, cfg)
    return mixture(protocol.probe_weight, pi_comp, pi_nov)


def sample_action(pi: np.ndarray, u: np.ndarray) -> np.ndarray:
    """Inverse-CDF sample: smallest a with u < cumsum(pi)[a]; u in [0, 1), shapes (B, A), (B,)."""
    cdf = np.cumsum(pi, axis=-1)
    a = np.sum(cdf <= np.asarray(u)[..., None], axis=-1)
    return np.minimum(a, pi.shape[-1] - 1).astype(np.int64)   # guards cdf[-1] < 1 round-off
