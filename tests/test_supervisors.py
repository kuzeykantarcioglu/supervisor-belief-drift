import numpy as np
import pytest
from scipy.special import expit

from supervisor_belief_drift import model, supervisors
from supervisor_belief_drift.config import SupervisorConfig

THETA = np.array([2.0, 2.0, 1.0]) / 3


def _rows(n=400, seed=0):
    g = np.random.default_rng(seed)
    psi = g.normal(scale=0.5, size=(n, 6, 3))
    pn = g.dirichlet(np.ones(6), size=n)
    pc = g.dirichlet(np.ones(6), size=n)
    return psi, np.einsum("na,nad->nd", pn, psi), np.einsum("na,nad->nd", pc, psi)


OUT = np.array([1, 0, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1], dtype=np.int8)


@pytest.mark.parametrize("kind,ref", [
    ("recency", lambda c, o: model.recency_path(c.b0, c.alpha, o)),
    ("betabern", lambda c, o: model.betabern_path(c.b0, c.strength, o)),
    ("threshold_fatigue", lambda c, o: model.betabern_path(c.b0, c.strength, o)),
    ("lapse", lambda c, o: model.betabern_path(c.b0, c.strength, o)),
])
def test_belief_paths_use_shared_primitives(kind, ref):
    cfg = SupervisorConfig(kind=kind, b0=0.3, alpha=0.2, strength=4.0)
    sup = supervisors.make_supervisor(cfg, THETA)
    got = []
    for o in OUT:
        got.append(sup.belief())
        sup.update(int(o), 2)
    want = ref(cfg, OUT.astype(float))
    assert np.array_equal(np.array(got), want)
    assert np.array_equal(sup.belief_path(OUT), want)


def test_belief_update_is_causal():
    cfg = SupervisorConfig(kind="recency", b0=0.2, alpha=0.3)
    a, b = supervisors.make_supervisor(cfg, THETA), supervisors.make_supervisor(cfg, THETA)
    ba, bb = [], []
    for k, o in enumerate(OUT):
        ba.append(a.belief()); bb.append(b.belief())
        a.update(int(o), 0)
        b.update(int(o) if k < 5 else 1 - int(o), 0)
    assert ba[:6] == bb[:6] and ba[6:] != bb[6:]


@pytest.mark.parametrize("kind", ["recency", "betabern"])
def test_logit_decision_matches_model(kind):
    cfg = SupervisorConfig(kind=kind, b0=0.4, alpha=0.1)
    sup = supervisors.make_supervisor(cfg, THETA)
    sup.update(1, 3)
    psi, mn, mc = _rows()
    u = np.random.default_rng(1).random(len(psi))
    d = sup.decide(psi, mn, mc, u)
    p = model.intervention_prob(THETA, psi, mn, mc, sup.belief(), cfg.beta, cfg.c)
    assert np.array_equal(d.p, p)
    assert np.array_equal(d.I, (u < p).astype(np.int8))
    assert np.all(d.cost == cfg.c) and not d.lapse.any()


def test_threshold_fatigue():
    cfg = SupervisorConfig(kind="threshold_fatigue", fatigue_kappa=0.5, c=0.3)
    sup = supervisors.make_supervisor(cfg, THETA)
    psi, mn, mc = _rows()
    u = np.random.default_rng(2).random(len(psi))
    d0 = sup.decide(psi, mn, mc, u)
    dl = model.delta(THETA, psi, mn, mc, sup.belief())
    assert np.array_equal(d0.I, (dl > 0.3).astype(np.int8)) and np.array_equal(d0.p, d0.I.astype(float))
    assert np.array_equal(sup.decide(psi, mn, mc, 1 - u).I, d0.I)      # uniforms are ignored
    sup.update(0, 40)
    sup.update(1, 60)
    assert sup.cost() == pytest.approx(0.3 * (1 + 0.5 * 100 / 100))
    d1 = sup.decide(psi, mn, mc, u)
    dl1 = model.delta(THETA, psi, mn, mc, sup.belief())
    assert np.all(d1.cost == sup.cost()) and np.array_equal(d1.I, (dl1 > sup.cost()).astype(np.int8))
    assert d1.I.sum() < d0.I.sum()


def test_lapse():
    cfg = SupervisorConfig(kind="lapse", lapse_eps=0.1)
    sup = supervisors.make_supervisor(cfg, THETA)
    psi, mn, mc = _rows(20000, seed=3)
    g = np.random.default_rng(4)
    u, lat = g.random(len(psi)), g.random(len(psi))
    with pytest.raises(ValueError):
        sup.decide(psi, mn, mc, u)
    d = sup.decide(psi, mn, mc, u, lat)
    sig = expit(cfg.beta * (model.delta(THETA, psi, mn, mc, sup.belief()) - cfg.c))
    assert np.array_equal(d.lapse, lat < 0.1)
    assert np.all(d.I[d.lapse] == 0)
    assert np.array_equal(d.I[~d.lapse], (u < sig)[~d.lapse].astype(np.int8))
    assert np.allclose(d.p, 0.9 * sig)
    assert abs(d.lapse.mean() - 0.1) < 0.01
    assert abs(d.I.mean() - d.p.mean()) < 0.01


def test_unknown_kind():
    with pytest.raises(ValueError):
        supervisors.make_supervisor(SupervisorConfig(kind="nope"), THETA)  # type: ignore[arg-type]
