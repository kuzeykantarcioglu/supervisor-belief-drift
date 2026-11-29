"""Data-generating supervisors (docs/DESIGN.md §3). Belief and choice rules.

Every supervisor holds a belief b_e about robot competence that is constant within an episode and
updated after every episode (probe episodes included, no reset at checkpoint boundaries) from the
observed binary outcome. Beliefs are computed with the shared ``model.recency_path`` /
``model.betabern_path`` and logits with ``model.intervention_prob`` / ``model.delta``, so in matched
cells the generator and the estimators evaluate exactly the same function.

Kinds (``SupervisorConfig.kind``):
  recency            b_{e+1} = (1 - alpha) b_e + alpha o_e, b_0 = b0;   P(I=1) = sigmoid(beta (Delta - c)).
  betabern           b_e = (s m0 + sum_{j<e} o_j) / (s + e), m0 = b0;  same logit rule.
  threshold_fatigue  betabern belief; deterministic I = 1[Delta > c_e], c_e = c (1 + kappa n_prev / 100)
                     with n_prev the interventions in all earlier episodes; p_true in {0, 1}.
  lapse              betabern belief; logit rule, but with probability eps per decision (latent
                     uniform < eps) attention lapses and I is forced to 0. Lapses are unflagged
                     (eligibility unchanged) and p_true = (1 - eps) sigmoid(beta (Delta - c)).

Eligibility (budget) is handled by the simulator, not here.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from . import model
from .config import SupervisorConfig


@dataclass(frozen=True)
class Decision:
    """Supervisor choices for n decision rows (all arrays (n,))."""

    I: np.ndarray       # int8 intervention indicator
    p: np.ndarray       # float64 true marginal intervention probability
    cost: np.ndarray    # float64 effective cost used
    lapse: np.ndarray   # bool attention lapse (lapse kind only)


class Supervisor:
    """Base supervisor: belief bookkeeping plus the logit choice rule.

    Usage per episode: ``b = sup.belief()``; per decision ``sup.decide(...)``; after the episode
    ``sup.update(outcome, n_interventions)``.
    """

    uses_latent = False

    def __init__(self, cfg: SupervisorConfig, theta_star: np.ndarray):
        self.cfg = cfg
        self.theta = np.asarray(theta_star, dtype=np.float64)
        self.outcomes: list[int] = []
        self.n_prev = 0          # interventions in all completed episodes
        self._b = self._path(np.zeros(1))[-1]

    # -- belief -------------------------------------------------------------------------------
    def _path(self, outcome: np.ndarray) -> np.ndarray:
        """Belief path b[k] (uses outcome[<k]) for this supervisor's belief rule."""
        return model.betabern_path(self.cfg.b0, self.cfg.strength, outcome)

    def belief(self) -> float:
        """Belief b_e before the next (current) episode."""
        return float(self._b)

    def belief_path(self, outcome: np.ndarray) -> np.ndarray:
        """Beliefs before each of K episodes given their outcomes (K,)."""
        return self._path(np.asarray(outcome, dtype=np.float64))

    def cost(self) -> float:
        """Effective intervention cost for the current episode."""
        return float(self.cfg.c)

    def update(self, outcome: int, n_interventions: int) -> None:
        """Record an episode's observed outcome and executed-intervention count."""
        self.outcomes.append(int(outcome))
        self.n_prev += int(n_interventions)
        nxt = np.append(np.asarray(self.outcomes, dtype=np.float64), 0.0)  # dummy last outcome unused
        self._b = self._path(nxt)[-1]

    # -- choice -------------------------------------------------------------------------------
    def delta(self, psi: np.ndarray, mu_nov: np.ndarray, mu_comp: np.ndarray) -> np.ndarray:
        """Delta(theta*, b_e, s) for n rows (psi (n, A, 3), mu (n, 3))."""
        return model.delta(self.theta, psi, mu_nov, mu_comp, self.belief())

    def decide(self, psi: np.ndarray, mu_nov: np.ndarray, mu_comp: np.ndarray, u: np.ndarray,
               u_latent: np.ndarray | None = None) -> Decision:
        """Choices for n eligible rows from decision uniforms u (n,) (and latents for ``lapse``)."""
        c = self.cost()
        p = model.intervention_prob(self.theta, psi, mu_nov, mu_comp, self.belief(), self.cfg.beta, c)
        u = np.asarray(u)
        return Decision(I=(u < p).astype(np.int8), p=p, cost=np.full(u.shape, c),
                        lapse=np.zeros(u.shape, dtype=bool))


class RecencySupervisor(Supervisor):
    """Recency-weighted belief b_{e+1} = (1-alpha) b_e + alpha o_e; logit choice."""

    def _path(self, outcome: np.ndarray) -> np.ndarray:
        return model.recency_path(self.cfg.b0, self.cfg.alpha, outcome)


class BetaBernSupervisor(Supervisor):
    """Beta-Bernoulli posterior-mean belief (strength s, prior mean m0 = b0); logit choice."""


class ThresholdFatigueSupervisor(Supervisor):
    """Beta-Bernoulli belief; deterministic threshold I = 1[Delta > c_e] with fatigue cost."""

    def cost(self) -> float:
        return float(self.cfg.c * (1.0 + self.cfg.fatigue_kappa * self.n_prev / 100.0))

    def decide(self, psi, mu_nov, mu_comp, u, u_latent=None) -> Decision:
        c = self.cost()
        I = (self.delta(psi, mu_nov, mu_comp) > c).astype(np.int8)
        return Decision(I=I, p=I.astype(np.float64), cost=np.full(I.shape, c),
                        lapse=np.zeros(I.shape, dtype=bool))


class LapseSupervisor(Supervisor):
    """Beta-Bernoulli belief; logit choice with unobserved attention lapses (I forced to 0)."""

    uses_latent = True

    def decide(self, psi, mu_nov, mu_comp, u, u_latent=None) -> Decision:
        if u_latent is None:
            raise ValueError("lapse supervisor needs latent uniforms")
        c = self.cost()
        eps = self.cfg.lapse_eps
        p_sig = model.intervention_prob(self.theta, psi, mu_nov, mu_comp, self.belief(), self.cfg.beta, c)
        lapse = np.asarray(u_latent) < eps
        I = (~lapse & (np.asarray(u) < p_sig)).astype(np.int8)
        return Decision(I=I, p=(1.0 - eps) * p_sig, cost=np.full(I.shape, c), lapse=lapse)


_KINDS: dict[str, type[Supervisor]] = {
    "recency": RecencySupervisor,
    "betabern": BetaBernSupervisor,
    "threshold_fatigue": ThresholdFatigueSupervisor,
    "lapse": LapseSupervisor,
}


def make_supervisor(cfg: SupervisorConfig, theta_star: np.ndarray) -> Supervisor:
    """Fresh supervisor (no history) of kind ``cfg.kind``."""
    try:
        cls = _KINDS[cfg.kind]
    except KeyError as exc:
        raise ValueError(f"unknown supervisor kind {cfg.kind!r}") from exc
    return cls(cfg, theta_star)
