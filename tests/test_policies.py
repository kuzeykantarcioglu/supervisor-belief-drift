import numpy as np

from supervisor_belief_drift import env, policies
from supervisor_belief_drift.config import EnvConfig, ProtocolConfig

CFG = EnvConfig()
PROTO = ProtocolConfig()


def _pz(n=100, seed=0):
    s = np.array([env.sample_initial(np.random.default_rng([seed, i]), CFG) for i in range(n)])
    p, _, z = env.unpack_state(s)
    return p, z


def test_reference_policies_are_distributions():
    p, z = _pz()
    pi_nov, pi_comp = policies.reference_policies(p, z, CFG)
    for pi in (pi_nov, pi_comp):
        assert pi.shape == (100, env.A) and np.all(pi >= 0) and np.allclose(pi.sum(1), 1)
    assert np.allclose(pi_nov, CFG.novice_probs)
    mode = policies.competent_mode(p, z, CFG)
    assert np.allclose(pi_comp[np.arange(100), mode], CFG.competent_p_pref)
    others = np.ones_like(pi_comp, bool)
    others[np.arange(100), mode] = False
    assert np.allclose(pi_comp[others], (1 - CFG.competent_p_pref) / (env.A - 1))


def test_checkpoint_and_probe_mixtures():
    p, z = _pz(20)
    pi_nov, pi_comp = policies.reference_policies(p, z, CFG)
    for k in range(CFG.n_rounds):
        w = CFG.checkpoint_weights[k]
        assert policies.checkpoint_weight(k, CFG) == w
        assert np.allclose(policies.checkpoint_policy(k, p, z, CFG), w * pi_comp + (1 - w) * pi_nov)
    assert np.allclose(policies.checkpoint_policy(0, p, z, CFG), pi_nov)
    assert np.allclose(policies.checkpoint_policy(CFG.n_rounds - 1, p, z, CFG), pi_comp)
    w = PROTO.probe_weight
    assert np.allclose(policies.probe_policy(p, z, CFG, PROTO), w * pi_comp + (1 - w) * pi_nov)


def test_sample_action_inverse_cdf():
    pi = np.array([[0.1, 0.2, 0.3, 0.0, 0.25, 0.15]])
    cdf = np.cumsum(pi[0])
    u = np.array([0.0, 0.0999, 0.1001, 0.29, 0.3001, 0.59, 0.6001, 0.849, 0.8501, 0.999999])
    a = policies.sample_action(np.repeat(pi, len(u), 0), u)
    assert list(a) == [0, 0, 1, 1, 2, 2, 4, 4, 5, 5]
    assert np.all(a != 3)                                     # zero-probability action never drawn
    assert np.all(u < cdf[a]) and np.all((a == 0) | (u >= cdf[np.maximum(a - 1, 0)]))
    big = policies.sample_action(np.repeat(pi, 200000, 0), np.random.default_rng(0).random(200000))
    assert np.allclose(np.bincount(big, minlength=6) / 200000, pi[0], atol=0.005)
    # round-off guard: cdf[-1] slightly below 1
    assert policies.sample_action(np.full((1, 6), 1 / 6 - 1e-12), np.array([1 - 1e-13]))[0] == 5
