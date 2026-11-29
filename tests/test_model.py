import numpy as np

from supervisor_belief_drift import model


def test_delta_matches_definition_and_nonnegative():
    rng = np.random.default_rng(0)
    n, A = 50, 6
    psi = rng.normal(size=(n, A, 3))
    pn = rng.dirichlet(np.ones(A), size=n)
    pc = rng.dirichlet(np.ones(A), size=n)
    th = np.array([2.0, 2.0, 1.0]) / 3
    b = rng.uniform(size=n)
    q = psi @ th
    pib = b[:, None] * pc + (1 - b[:, None]) * pn
    want = q.max(1) - (pib * q).sum(1)
    got = model.delta(th, psi, np.einsum("na,nad->nd", pn, psi), np.einsum("na,nad->nd", pc, psi), b)
    assert np.allclose(got, want)
    assert np.all(got >= -1e-12)


def test_belief_paths_are_causal():
    o = np.array([1, 0, 1, 1, 0, 0, 1], dtype=np.int8)
    for path in (lambda x: model.recency_path(0.3, 0.2, x), lambda x: model.betabern_path(0.5, 2.0, x)):
        base = path(o)
        for k in range(len(o)):
            flipped = o.copy()
            flipped[k:] = 1 - flipped[k:]
            assert np.array_equal(path(flipped)[: k + 1], base[: k + 1])
    assert np.allclose(model.betabern_path(0.5, 2.0, np.array([1, 1, 0])), [0.5, 2 / 3, 3 / 4])
    assert np.allclose(model.recency_path(0.2, 0.0, o), 0.2)
