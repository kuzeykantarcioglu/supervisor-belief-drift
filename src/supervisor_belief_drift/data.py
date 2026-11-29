"""Data contract between simulator, estimators and metrics (shared interface; docs/DESIGN.md §4.2).

Separation rule (AGENTS.md):
  * ``TrainingData``  -- learner-visible training arrays. The ONLY input to estimators A, B, C.
  * ``EvalFeatures``  -- learner-visible held-out features (no labels). Input to prediction.
  * ``EvalLabels``    -- held-out labels. Read only by metric code.
  * ``Trace``         -- observable simulator bookkeeping (states, executed actions). Never an
                         estimator input: executed actions after an intervention reveal
                         argmax Q_theta* and would leak reward information.
  * ``Truth``         -- generator latents (theta*, true beliefs, true probabilities, ...).
                         Used for evaluation; oracle D receives ``belief_train`` only.

Conventions
  * N training decisions, M held-out decisions, K training episodes, A actions, 3 features.
  * Episodes are indexed chronologically 0..K-1 (probe episodes included in place).
    Belief b_k is the supervisor belief *before* episode k; it is constant within an episode.
  * ``eligible == False`` marks forced non-interventions (budget exhausted). Those rows carry
    I = 0, are not choices, and are excluded from every likelihood and metric.
  * Q_theta(s, a) = theta . psi[n, a]; mu_nov = sum_a pi_nov psi, mu_comp likewise.
"""
from __future__ import annotations

from dataclasses import dataclass, fields
from pathlib import Path

import numpy as np


@dataclass(frozen=True)
class DecisionFeatures:
    """Learner-visible per-decision features (training or held-out)."""

    psi: np.ndarray          # (n, A, 3) float64 short-horizon discounted feature sums
    action_mask: np.ndarray  # (n, A) bool, available actions (all True in the base task)
    pi_nov: np.ndarray       # (n, A) float64 novice reference policy
    pi_comp: np.ndarray      # (n, A) float64 competent reference policy
    mu_nov: np.ndarray       # (n, 3) float64 sum_a pi_nov psi
    mu_comp: np.ndarray      # (n, 3) float64 sum_a pi_comp psi
    episode: np.ndarray      # (n,) int64 training-episode index whose prior belief applies
    round: np.ndarray        # (n,) int64 checkpoint round 0..R-1
    t: np.ndarray            # (n,) int64 step within the (shadow) episode
    eligible: np.ndarray     # (n,) bool
    is_probe: np.ndarray     # (n,) bool frozen-policy probe decision (held-out shadow rows: always True)

    @property
    def n(self) -> int:
        return int(self.psi.shape[0])


@dataclass(frozen=True)
class TrainingData:
    features: DecisionFeatures
    I: np.ndarray            # (N,) int8 intervention indicator
    outcome: np.ndarray      # (K,) int8 observed episode success (what the supervisor saw)
    ep_round: np.ndarray     # (K,) int64
    ep_is_probe: np.ndarray  # (K,) bool
    n_rounds: int

    @property
    def n_episodes(self) -> int:
        return int(self.outcome.shape[0])


@dataclass(frozen=True)
class EvalFeatures:
    """Held-out shadow-episode features; ``features.episode`` is the attachment episode index."""

    features: DecisionFeatures
    shadow_id: np.ndarray       # (M,) int64 shadow initial-state index j
    recovery_state: np.ndarray  # (M,) bool theta-independent simulator predicate (DESIGN §5.2)


@dataclass(frozen=True)
class EvalLabels:
    I: np.ndarray  # (M,) int8 held-out labels -- metrics only


@dataclass(frozen=True)
class Trace:
    """Observable bookkeeping, never passed to estimators."""

    state: np.ndarray              # (N, 6) object p, robot r, obstacle z before the decision
    a_robot: np.ndarray            # (N,) robot's sampled action
    a_exec: np.ndarray             # (N,) executed action (= argmax Q_theta* if intervened)
    post_intervention: np.ndarray  # (N,) bool an earlier step of this episode was intervened
    matched_prefix: np.ndarray     # (N,) bool probe step up to and including the first intervention step (state still matched)
    ep_reached: np.ndarray         # (K,) bool goal reached
    ep_contact: np.ndarray         # (K,) bool obstacle contact occurred
    ep_n_interventions: np.ndarray  # (K,) int64
    ep_budget_hit: np.ndarray      # (K,) bool
    # Autonomous counterfactual (evaluation only; DESIGN §0 condition 3): the robot-only rollout of
    # episode k from the same initial state with the same robot uniforms and weight, no supervisor.
    ep_autonomous_reached: np.ndarray  # (K,) bool
    ep_autonomous_contact: np.ndarray  # (K,) bool
    ep_autonomous_success: np.ndarray  # (K,) bool reached and no contact (cf. TrainingData.outcome = executed)
    eval_state: np.ndarray         # (M, 6)


@dataclass(frozen=True)
class Truth:
    """Generator ground truth. Evaluation only (D gets belief_train)."""

    theta_star: np.ndarray     # (3,) unit norm
    beta: float                # true generator beta
    c: float                   # true generator base cost
    belief_train: np.ndarray   # (K,) true belief before each training episode
    p_train: np.ndarray        # (N,) true intervention probability (0 where ineligible)
    p_eval: np.ndarray         # (M,) true intervention probability on held-out decisions
    cost_train: np.ndarray     # (N,) effective cost used by the generator (fatigue varies it)
    cost_eval: np.ndarray      # (M,)
    lapse_train: np.ndarray    # (N,) bool attention lapse (lapse supervisor), else False
    lapse_eval: np.ndarray     # (M,) bool
    probe_rounds: np.ndarray   # (3,) int64, empty if no probes
    supervisor_kind: str


@dataclass(frozen=True)
class SimResult:
    train: TrainingData
    eval_features: EvalFeatures
    eval_labels: EvalLabels
    trace: Trace
    truth: Truth


# ----------------------------------------------------------------------------- helpers
def make_features(psi: np.ndarray, pi_nov: np.ndarray, pi_comp: np.ndarray, *, episode, round, t,
                  eligible, is_probe, action_mask=None) -> DecisionFeatures:
    """Build DecisionFeatures, deriving mu_nov/mu_comp; enforces dtypes."""
    psi = np.ascontiguousarray(psi, dtype=np.float64)
    pi_nov = np.asarray(pi_nov, dtype=np.float64)
    pi_comp = np.asarray(pi_comp, dtype=np.float64)
    if action_mask is None:
        action_mask = np.ones(pi_nov.shape, dtype=bool)
    return DecisionFeatures(
        psi=psi, action_mask=np.asarray(action_mask, dtype=bool), pi_nov=pi_nov, pi_comp=pi_comp,
        mu_nov=np.einsum("na,nad->nd", pi_nov, psi), mu_comp=np.einsum("na,nad->nd", pi_comp, psi),
        episode=np.asarray(episode, dtype=np.int64), round=np.asarray(round, dtype=np.int64),
        t=np.asarray(t, dtype=np.int64), eligible=np.asarray(eligible, dtype=bool),
        is_probe=np.asarray(is_probe, dtype=bool))


def validate_features(f: DecisionFeatures) -> None:
    n, A, d = f.psi.shape
    assert d == 3, "three reward features"
    for name in ("action_mask", "pi_nov", "pi_comp"):
        assert getattr(f, name).shape == (n, A), name
    for name in ("mu_nov", "mu_comp"):
        assert getattr(f, name).shape == (n, 3), name
    for name in ("episode", "round", "t", "eligible", "is_probe"):
        assert getattr(f, name).shape == (n,), name
    assert np.all(np.isfinite(f.psi))
    for pi in (f.pi_nov, f.pi_comp):
        assert np.all(pi >= 0) and np.allclose(pi.sum(1), 1.0)
        assert np.all(pi[~f.action_mask] == 0)
    assert np.allclose(f.mu_nov, np.einsum("na,nad->nd", f.pi_nov, f.psi))
    assert np.allclose(f.mu_comp, np.einsum("na,nad->nd", f.pi_comp, f.psi))


def validate_training(td: TrainingData) -> None:
    f = td.features
    validate_features(f)
    assert td.I.shape == (f.n,) and set(np.unique(td.I)) <= {0, 1}
    assert np.all(td.I[~f.eligible] == 0), "forced non-interventions must carry I = 0"
    K = td.n_episodes
    assert td.ep_round.shape == (K,) and td.ep_is_probe.shape == (K,)
    assert set(np.unique(td.outcome)) <= {0, 1}
    assert np.all(np.diff(f.episode) >= 0), "decisions are chronological"
    assert f.episode.min() >= 0 and f.episode.max() < K
    assert np.array_equal(f.round, td.ep_round[f.episode])
    assert np.array_equal(f.is_probe, td.ep_is_probe[f.episode])


def _flat(prefix: str, obj) -> dict[str, np.ndarray]:
    out = {}
    for fl in fields(obj):
        v = getattr(obj, fl.name)
        if isinstance(v, DecisionFeatures):
            out.update(_flat(f"{prefix}{fl.name}.", v))
        else:
            out[f"{prefix}{fl.name}"] = np.asarray(v)
    return out


def save_npz(obj, path: Path) -> None:
    """Save any of the dataclasses above (one level of DecisionFeatures nesting)."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(path, **_flat("", obj))


def load_npz(cls, path: Path):
    z = np.load(path, allow_pickle=False)
    kw = {}
    for fl in fields(cls):
        if fl.type in ("DecisionFeatures", DecisionFeatures):
            kw[fl.name] = DecisionFeatures(**{g.name: z[f"{fl.name}.{g.name}"] for g in fields(DecisionFeatures)})
        else:
            v = z[fl.name]
            kw[fl.name] = v.item() if v.ndim == 0 else v
    return cls(**kw)
