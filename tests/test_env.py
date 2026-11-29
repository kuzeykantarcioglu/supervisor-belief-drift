import numpy as np

from supervisor_belief_drift import env, model
from supervisor_belief_drift.config import EnvConfig

CFG = EnvConfig()


def _valid_states(n: int, seed: int = 0) -> np.ndarray:
    """Random valid states: object outside the obstacle, pusher rho behind it (any direction)."""
    g = np.random.default_rng(seed)
    z = np.stack([np.full(n, CFG.obstacle_x), 0.5 + g.uniform(-CFG.obstacle_y_jitter, CFG.obstacle_y_jitter, n)], 1)
    rc = env.contact_radius(CFG)
    # half near the obstacle (grazing contacts), half anywhere in the workspace
    ang = g.uniform(0, 2 * np.pi, n)
    near = z + (rc + g.uniform(0, 0.06, n))[:, None] * np.stack([np.cos(ang), np.sin(ang)], 1)
    far = g.uniform(0.02, 0.98, (n, 2))
    p = np.where((np.arange(n) % 2 == 0)[:, None], near, far)
    p = np.where((env.clearance(p, z, CFG) < 0)[:, None], near, p)
    back = g.uniform(0, 2 * np.pi, n)
    r = p - CFG.rho * np.stack([np.cos(back), np.sin(back)], 1)
    return env.pack_state(p, r, z)


def test_feature_bounds_all_actions():
    s = _valid_states(20000)
    p, r, z = env.unpack_state(s)
    for a in range(env.A):
        _, r1, phi, _, _ = env.step(p, r, z, np.full(len(s), a), np.zeros(len(s), bool), CFG)
        assert np.all(phi >= -1.0) and np.all(phi <= 1.0)
        assert np.all(phi[:, 1:] <= 0.0)                      # safety, cost in [-1, 0]
    psi = env.psi_batch(s[:500], CFG)
    bound = sum(CFG.q_gamma ** h for h in range(CFG.q_horizon))
    assert np.all(np.abs(psi) <= bound + 1e-12)


def test_pusher_offset_invariant_and_contact_projection():
    s = _valid_states(5000, seed=1)
    p, r, z = env.unpack_state(s)
    any_contact = False
    for a in range(env.A - 1):  # moving actions
        p1, r1, _, contact, _ = env.step(p, r, z, np.full(len(s), a), np.zeros(len(s), bool), CFG)
        assert np.allclose(np.linalg.norm(p1 - r1, axis=1), CFG.rho)
        assert np.all(env.clearance(p1, z, CFG) >= -1e-12)     # never inside the obstacle
        assert np.all(env.clearance(p1[contact], z[contact], CFG) < 1e-12)  # contacts end on the boundary
        any_contact |= contact.any()
    assert any_contact


def test_transition_deterministic_and_goal_absorbing():
    s = _valid_states(200, seed=2)
    p, r, z = env.unpack_state(s)
    a = np.arange(200) % env.A
    done = np.zeros(200, bool)
    out1 = env.step(p, r, z, a, done, CFG)
    out2 = env.step(p.copy(), r.copy(), z.copy(), a.copy(), done.copy(), CFG)
    assert all(np.array_equal(x, y) for x, y in zip(out1, out2))
    done = np.ones(200, bool)
    p1, r1, phi, contact, d1 = env.step(p, r, z, a, done, CFG)
    assert np.array_equal(p1, p) and np.array_equal(r1, r) and np.all(phi == 0) and not contact.any() and d1.all()


def test_wait_does_not_move_and_push_progress():
    s = env.sample_initial(np.random.default_rng(0), CFG)[None]
    p, r, z = env.unpack_state(s)
    p1, r1, phi, _, _ = env.step(p, r, z, np.array([env.WAIT]), np.zeros(1, bool), CFG)
    assert np.array_equal(p1, p) and np.array_equal(r1, r) and phi[0, 2] == 0.0
    p1, _, phi, _, _ = env.step(p, r, z, np.array([env.PUSH]), np.zeros(1, bool), CFG)
    assert np.isclose(phi[0, 0], 1.0) and np.isclose(np.linalg.norm(p1 - p), CFG.push_len)


def test_psi_matches_manual_rollout_and_batch():
    s = _valid_states(30, seed=3)
    psi = env.psi_batch(s, CFG)
    assert psi.shape == (30, env.A, 3)
    for i in range(30):
        assert np.array_equal(env.psi_all_actions(s[i], CFG), psi[i])
        for a0 in range(env.A):
            p, r, z = env.unpack_state(s[i:i + 1])
            done, a, acc = env.at_goal(p, CFG), np.array([a0]), np.zeros(3)
            for h in range(CFG.q_horizon):
                p, r, phi, _, done = env.step(p, r, z, a, done, CFG)
                acc += CFG.q_gamma ** h * phi[0]
                a = env.competent_mode(p, z, CFG)
            assert np.allclose(acc, psi[i, a0], atol=1e-14)


def test_q_linear_in_theta():
    psi = env.psi_batch(_valid_states(50, seed=4), CFG)
    t1, t2 = np.array([0.2, -0.5, 0.9]), np.array([1.0, 0.3, -0.1])
    q = lambda th: model.q_values(th, psi)
    assert np.allclose(q(t1), psi @ t1)
    assert np.allclose(q(2.0 * t1 - 3.0 * t2), 2.0 * q(t1) - 3.0 * q(t2))


def test_sample_initial_ranges_and_determinism():
    g1, g2 = np.random.default_rng(5), np.random.default_rng(5)
    s1 = np.array([env.sample_initial(g1, CFG) for _ in range(500)])
    s2 = np.array([env.sample_initial(g2, CFG) for _ in range(500)])
    assert np.array_equal(s1, s2)
    p, r, z = env.unpack_state(s1)
    assert np.all(p[:, 0] == CFG.init_x) and np.all(np.abs(p[:, 1] - 0.5) <= CFG.init_y_jitter)
    assert np.all(z[:, 0] == CFG.obstacle_x) and np.all(np.abs(z[:, 1] - 0.5) <= CFG.obstacle_y_jitter)
    assert np.allclose(np.linalg.norm(p - r, axis=1), CFG.rho)
    assert np.all(env.clearance(p, z, CFG) > 0) and not env.at_goal(p, CFG).any()


def test_blocked_clearance_and_recovery_predicate():
    z = np.array([[0.5, 0.5]])
    on_line = np.array([[0.2, 0.5]])
    off_line = np.array([[0.2, 0.95]])
    assert env.blocked(on_line, z, CFG)[0] and not env.blocked(off_line, z, CFG)[0]
    near = np.array([[0.5, 0.5 + env.contact_radius(CFG) + 0.01]])
    assert np.isclose(env.clearance(near, z, CFG)[0], 0.01)
    assert env.recovery_state(near, z, CFG)[0] and env.recovery_state(on_line, z, CFG)[0]
    assert not env.recovery_state(off_line, z, CFG)[0]


def test_competent_mode_rules():
    z = np.array([[0.5, 0.5]] * 3)
    rc = env.contact_radius(CFG)
    p = np.array([[0.5 - rc - 0.005, 0.5],   # touching -> RECOVER
                  [0.2, 0.52],               # blocked, obstacle right of the goal line -> LEFT45
                  [0.2, 0.95]])              # clear -> PUSH
    assert list(env.competent_mode(p, z, CFG)) == [env.RECOVER, env.LEFT45, env.PUSH]
    assert env.competent_mode(np.array([[0.2, 0.48]]), z[:1], CFG)[0] == env.RIGHT45
