"""Planar object-pushing environment (docs/DESIGN.md §3). Deterministic, vectorised, NumPy only.

State (one decision): object centre p, pusher (robot) r and obstacle centre z, each in R^2,
packed as a (6,) vector ``[p_x, p_y, r_x, r_y, z_x, z_y]`` (batched: (B, 6)). The goal g is fixed.
Derived observables: goal distance, obstacle clearance and the blocked-line flag.

Actions (A = 6), with u_g = (g - p)/|g - p| and L = ``EnvConfig.push_len``:
  0 PUSH     u_g,                 length L
  1 LEFT45   u_g rotated +45 deg, length L
  2 RIGHT45  u_g rotated -45 deg, length L
  3 NUDGE    u_g,                 length L/2
  4 RECOVER  (p - z)/|p - z|,     length L   (back away from the obstacle)
  5 WAIT     no motion

Transition: the pusher travels in free space to the contact point p - rho u, then the object
moves by length * u. If the object would penetrate the obstacle (|p' - z| < r_obs + r_obj) it is
projected radially onto the contact boundary and a contact is logged. The object is clipped to the
workspace [0,1]^2 and the pusher ends at p' - rho u (so |r - p| = rho is invariant after any
motion; it also holds for the initial state). The goal (|p - g| < r_goal) is absorbing: once
reached, the state is frozen and every later feature is 0.

Per-step features phi(s, a) in [-1, 1]^3 (higher is better for all three), with R_C = r_obs + r_obj:
  progress  = clip((d_g(p) - d_g(p')) / L, -1, 1)
  safety    = -clip(1 - (|p' - z| - R_C) / safety_margin, 0, 1)                 in [-1, 0]
  cost      = -(travel + length) / (L + 2 rho)                                   in [-1, 0]
Bounds: travel = rho |u_prev - u| <= 2 rho and length <= L, so cost is in [-1, 0]. For progress,
|d_g(p) - d_g(p')| <= |p' - p| <= L except that the radial obstacle projection can lengthen a
grazing push by at most a factor sqrt(1 + L^2 / (4 R_C^2)) (about 1.2% here); the clip makes the
[-1, 1] bound exact and only binds in those rare grazing contacts (and at 1 + O(1e-16) round-off).

psi(s, a) = sum_{h < H} gamma^h phi(s_h, a_h) with a_0 = a and a_h (h >= 1) the deterministic
competent-heuristic mode (``competent_mode``). The continuation does not depend on theta, so
Q_theta(s, a) = theta . psi(s, a) is linear in theta.
"""
from __future__ import annotations

import numpy as np

from .config import EnvConfig

A = 6
ACTION_NAMES = ("PUSH", "LEFT45", "RIGHT45", "NUDGE", "RECOVER", "WAIT")
PUSH, LEFT45, RIGHT45, NUDGE, RECOVER, WAIT = range(A)

# Structural constants of the action set and workspace (not tunable parameters, hence not config).
DETOUR_ANGLE = np.pi / 4      # LEFT45 / RIGHT45 rotation
NUDGE_FRACTION = 0.5          # NUDGE length as a fraction of L
WORKSPACE_MID_Y = 0.5         # centre line of [0,1]^2: object/obstacle y = 0.5 + U(-jitter, jitter)
_TINY = 1e-12

_C45, _S45 = np.cos(DETOUR_ANGLE), np.sin(DETOUR_ANGLE)


# ----------------------------------------------------------------------------- state helpers
def pack_state(p: np.ndarray, r: np.ndarray, z: np.ndarray) -> np.ndarray:
    """Concatenate (..., 2) object, pusher, obstacle positions into a (..., 6) state."""
    return np.concatenate([p, r, z], axis=-1)


def unpack_state(state: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Split a (..., 6) state into object p, pusher r, obstacle z, each (..., 2)."""
    state = np.asarray(state, dtype=np.float64)
    return state[..., 0:2], state[..., 2:4], state[..., 4:6]


def contact_radius(cfg: EnvConfig) -> float:
    """Centre distance at which object and obstacle touch, R_C = r_obs + r_obj."""
    return cfg.r_obs + cfg.r_obj


def _norm(v: np.ndarray) -> np.ndarray:
    """Euclidean norm over the last axis (same arithmetic as np.linalg.norm, less overhead)."""
    return np.sqrt(np.add.reduce(v * v, axis=-1))


def _unit(v: np.ndarray) -> np.ndarray:
    return v / np.maximum(_norm(v), _TINY)[..., None]


def _rot(v: np.ndarray, c: float, s: float) -> np.ndarray:
    return np.stack([c * v[..., 0] - s * v[..., 1], s * v[..., 0] + c * v[..., 1]], axis=-1)


def goal_distance(p: np.ndarray, cfg: EnvConfig) -> np.ndarray:
    """(B,) Euclidean distance from object centre to the goal."""
    return _norm(np.asarray(cfg.goal) - p)


def clearance(p: np.ndarray, z: np.ndarray, cfg: EnvConfig) -> np.ndarray:
    """(B,) gap between object and obstacle surfaces, |p - z| - R_C (0 at contact)."""
    return _norm(p - z) - contact_radius(cfg)


def blocked(p: np.ndarray, z: np.ndarray, cfg: EnvConfig) -> np.ndarray:
    """(B,) bool: the straight segment p -> goal passes within R_C + plan_margin of z."""
    seg = np.asarray(cfg.goal) - p
    t = np.sum((z - p) * seg, axis=-1) / np.maximum(np.sum(seg * seg, axis=-1), _TINY)
    closest = p + np.clip(t, 0.0, 1.0)[..., None] * seg
    return _norm(z - closest) < contact_radius(cfg) + cfg.plan_margin


def recovery_state(p: np.ndarray, z: np.ndarray, cfg: EnvConfig) -> np.ndarray:
    """(B,) bool theta-independent predicate: clearance < safety_margin OR goal line blocked."""
    return (clearance(p, z, cfg) < cfg.safety_margin) | blocked(p, z, cfg)


def competent_mode(p: np.ndarray, z: np.ndarray, cfg: EnvConfig) -> np.ndarray:
    """(B,) deterministic competent-heuristic action (also the psi continuation).

    RECOVER if clearance < recover_clear; else a 45 deg detour away from the obstacle side if the
    goal line is blocked; else PUSH.
    """
    seg = np.asarray(cfg.goal) - p
    w = z - p
    cross = seg[..., 0] * w[..., 1] - seg[..., 1] * w[..., 0]   # > 0: obstacle left of goal line
    detour = np.where(cross > 0, RIGHT45, LEFT45)
    a = np.where(blocked(p, z, cfg), detour, PUSH)
    return np.where(clearance(p, z, cfg) < cfg.recover_clear, RECOVER, a).astype(np.int64)


# ----------------------------------------------------------------------------- dynamics
def action_vectors(p: np.ndarray, z: np.ndarray, a: np.ndarray, cfg: EnvConfig
                   ) -> tuple[np.ndarray, np.ndarray]:
    """Unit push direction (B, 2) and push length (B,) for each (state, action) row."""
    a = np.asarray(a)
    ug = _unit(np.asarray(cfg.goal) - p)
    dirs = np.stack([ug, _rot(ug, _C45, _S45), _rot(ug, _C45, -_S45), ug, _unit(p - z),
                     np.zeros_like(ug)], axis=-2)                       # (B, A, 2)
    u = np.take_along_axis(dirs, a[..., None, None], axis=-2)[..., 0, :]
    lengths = np.array([1.0, 1.0, 1.0, NUDGE_FRACTION, 1.0, 0.0]) * cfg.push_len
    return u, lengths[a]


def step(p: np.ndarray, r: np.ndarray, z: np.ndarray, a: np.ndarray, done: np.ndarray,
         cfg: EnvConfig) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Deterministic vectorised transition.

    Args: p, r, z (B, 2); a (B,) int actions; done (B,) bool goal already reached.
    Returns: p' (B, 2), r' (B, 2), phi (B, 3), contact (B,) bool, done' (B,) bool.
    """
    u, length = action_vectors(p, z, a, cfg)
    moving = length > 0
    travel = np.where(moving, _norm(p - cfg.rho * u - r), 0.0)
    p_new = p + length[..., None] * u
    dz = p_new - z
    dzn = _norm(dz)
    r_c = contact_radius(cfg)
    hit = dzn < r_c
    p_new = np.where(hit[..., None], z + r_c * dz / np.maximum(dzn, _TINY)[..., None], p_new)
    p_new = np.clip(p_new, 0.0, 1.0)
    r_new = np.where(moving[..., None], p_new - cfg.rho * u, r)
    d0 = goal_distance(p, cfg)
    d1 = goal_distance(p_new, cfg)
    f_prog = np.clip((d0 - d1) / cfg.push_len, -1.0, 1.0)
    f_safe = -np.clip(1.0 - clearance(p_new, z, cfg) / cfg.safety_margin, 0.0, 1.0)
    f_cost = -(travel + length) / (cfg.push_len + 2.0 * cfg.rho)
    phi = np.where(done[..., None], 0.0, np.stack([f_prog, f_safe, f_cost], axis=-1))
    p_new = np.where(done[..., None], p, p_new)
    r_new = np.where(done[..., None], r, r_new)
    contact = hit & ~done
    done_new = done | (d1 < cfg.r_goal)
    return p_new, r_new, phi, contact, done_new


def at_goal(p: np.ndarray, cfg: EnvConfig) -> np.ndarray:
    """(B,) bool goal reached (object centre within r_goal)."""
    return goal_distance(p, cfg) < cfg.r_goal


# ----------------------------------------------------------------------------- psi
def psi_batch(states: np.ndarray, cfg: EnvConfig) -> np.ndarray:
    """psi(s, a) for every action at B states: (B, 6) -> (B, A, 3).

    Rolls each (state, first action) pair for ``q_horizon`` steps, continuing with the competent
    mode, and sums discounted features.
    """
    states = np.asarray(states, dtype=np.float64)
    B = states.shape[0]
    p, r, z = unpack_state(np.repeat(states, A, axis=0))
    a = np.tile(np.arange(A), B)
    done = at_goal(p, cfg)
    psi = np.zeros((B * A, 3))
    disc = 1.0
    for h in range(cfg.q_horizon):
        p, r, phi, _, done = step(p, r, z, a, done, cfg)
        psi += disc * phi
        disc *= cfg.q_gamma
        if h + 1 < cfg.q_horizon:
            a = competent_mode(p, z, cfg)
    return psi.reshape(B, A, 3)


def psi_all_actions(state: np.ndarray, cfg: EnvConfig) -> np.ndarray:
    """psi(s, a) for all A actions at one (6,) state -> (A, 3)."""
    return psi_batch(np.asarray(state, dtype=np.float64)[None], cfg)[0]


# ----------------------------------------------------------------------------- initial states
def sample_initial(gen: np.random.Generator, cfg: EnvConfig) -> np.ndarray:
    """Initial (6,) state. Draw order is fixed: object y offset, then obstacle y offset.

    Object at (init_x, 0.5 + U(+-init_y_jitter)); obstacle at (obstacle_x, 0.5 + U(+-obstacle_y_jitter));
    pusher rho behind the object on the goal line.
    """
    py = WORKSPACE_MID_Y + gen.uniform(-cfg.init_y_jitter, cfg.init_y_jitter)
    zy = WORKSPACE_MID_Y + gen.uniform(-cfg.obstacle_y_jitter, cfg.obstacle_y_jitter)
    p = np.array([cfg.init_x, py])
    z = np.array([cfg.obstacle_x, zy])
    r = p - cfg.rho * _unit(np.asarray(cfg.goal) - p)
    return pack_state(p, r, z)
