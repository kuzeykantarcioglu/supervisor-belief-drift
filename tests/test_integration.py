"""Integration tests: simulate -> fit A..D -> evaluate, leakage, matched logits, CRN and pairing.

Tiny configurations (3 rounds x 8 episodes, 2 shadow states, 4 starts) on pilot seeds only.
"""
from __future__ import annotations

import dataclasses
import json
import os

import numpy as np
import pytest
from scipy.special import expit

from supervisor_belief_drift import config as C
from supervisor_belief_drift import data as D
from supervisor_belief_drift import estimators as E
from supervisor_belief_drift import experiment as X
from supervisor_belief_drift import likelihood as L
from supervisor_belief_drift import model
from supervisor_belief_drift.simulate import simulate

SEED = 1003
TINY_ENV = C.EnvConfig(n_rounds=3, episodes_per_round=8, checkpoint_weights=(0.0, 0.5, 1.0))
TINY_PROTO = C.ProtocolConfig(thirds=((0,), (1,), (2,)), probe_slots=(1, 5), eval_slots=(2, 6), n_eval_states=2)
EST = C.EstimatorConfig(n_starts=4)


def tiny(kind: str = "recency", b0: float = 0.3, alpha: float = 0.3, budget: int | None = None,
         probes: bool = False, seed: int = SEED) -> C.UnitConfig:
    return C.UnitConfig(env=TINY_ENV, supervisor=C.SupervisorConfig(kind=kind, b0=b0, alpha=alpha, budget=budget),
                        protocol=dataclasses.replace(TINY_PROTO, probes=probes), seed=seed)


def fit_json(fit: E.FitResult) -> str:
    """Exact serialisation (float repr round-trips), so string equality == bit identity."""
    return json.dumps(X.json_safe(fit.to_dict()), sort_keys=True)


def strict_loads(s: str):
    def bad(c):
        raise ValueError(f"non-strict JSON constant {c}")
    return json.loads(s, parse_constant=bad)


@pytest.fixture(scope="module")
def sim_budget_probe() -> D.SimResult:
    return simulate(tiny(budget=3, probes=True))


# ----------------------------------------------------------------------------- end to end
def test_end_to_end_run_save_reload(tmp_path):
    res = X.run_unit(tiny(budget=3, probes=True), EST, return_sim=True)
    assert [r["estimator"] for r in res["rows"]] == list("ABCD")
    for r in res["rows"]:
        for k in ("nll", "excess_nll", "brier", "cosine", "angle_deg", "ranking_accuracy", "regret",
                  "train_nll_per_decision", "clarke_inf"):
            assert r[k] is not None and np.isfinite(r[k]), (r["estimator"], k)
        assert -1.0 <= r["cosine"] <= 1.0 and r["n_eval_eligible"] > 0
        assert r["matched"] and r["beta_assumed"] == 10.0 and r["c_assumed"] == 0.5
    sim = res["sim"]
    assert res["data"]["n_train_eligible"] < res["data"]["n_train"]          # budget binds
    assert res["data"]["n_probe_episodes"] == 3 * len(TINY_PROTO.probe_slots)

    sweep = "test/e2e"
    p = X.save_unit(res, sweep, tmp_path)
    saved = strict_loads(p.read_text())
    assert saved["rows"] == res["rows"] and "sim" not in saved and set(saved["fits"]) == set("ABCD")
    back = X.load_raw(sweep, res["unit_id"], tmp_path)
    for part in X.RAW_PARTS:
        a, b = D._flat("", getattr(sim, part)), D._flat("", getattr(back, part))
        assert a.keys() == b.keys()
        for k in a:
            assert np.array_equal(a[k], b[k]) and np.asarray(a[k]).dtype == np.asarray(b[k]).dtype, (part, k)
    man = X.finalize_sweep([res], sweep, tmp_path, command="pytest")
    d = tmp_path / sweep
    assert (d / "rows.csv").read_text().count("\n") == 1 + 4
    assert strict_loads((d / "rows.json").read_text()) == res["rows"]
    m = strict_loads((d / "manifest.json").read_text())
    for k in ("git_rev", "git_dirty", "python", "numpy", "scipy", "platform", "config_hashes",
              "sweep_config_hash", "command", "source_sha256"):
        assert k in m
    assert m == X.json_safe(man) and m["config_hashes"] == [C.config_hash(tiny(budget=3, probes=True))]
    assert (tmp_path / "raw" / sweep / res["unit_id"] / "train.npz").exists()


def test_run_unit_deterministic_and_assumed_resolution():
    u = tiny(alpha=0.05)
    a, b = X.run_unit(u, EST, ("A", "C")), X.run_unit(u, EST, ("A", "C"))
    assert a["rows"] == b["rows"] and a["fits"] == b["fits"] and a["unit_id"] == b["unit_id"]
    m = X.run_unit(u, EST, ("A",), assumed=(5.0, 1.0))
    r = m["rows"][0]
    assert (r["beta_assumed"], r["c_assumed"], r["beta_ratio"], r["c_ratio"], r["matched"]) == (5.0, 1.0, 0.5, 2.0, False)
    assert m["unit_id"] != a["unit_id"]
    assert X.resolve_assumed(u, (10.0, 0.5)) == (10.0, 0.5, True)


def test_main_seeds_refused():
    with pytest.raises(PermissionError):
        X.run_unit(tiny(seed=0), EST, ("A",))


# ----------------------------------------------------------------------------- leakage
def _perturbed(sim: D.SimResult, *, belief: bool) -> D.SimResult:
    g = np.random.default_rng(7)
    tr, tu = sim.trace, sim.truth
    trace = D.Trace(state=g.standard_normal(tr.state.shape), a_robot=g.integers(0, 6, tr.a_robot.shape),
                    a_exec=g.integers(0, 6, tr.a_exec.shape), post_intervention=~tr.post_intervention,
                    matched_prefix=~tr.matched_prefix, ep_reached=~tr.ep_reached, ep_contact=~tr.ep_contact,
                    ep_n_interventions=tr.ep_n_interventions + 5, ep_budget_hit=~tr.ep_budget_hit,
                    ep_autonomous_reached=~tr.ep_autonomous_reached, ep_autonomous_contact=~tr.ep_autonomous_contact,
                    ep_autonomous_success=~tr.ep_autonomous_success,
                    eval_state=g.standard_normal(tr.eval_state.shape))
    truth = dataclasses.replace(
        tu, theta_star=-tu.theta_star[::-1], beta=1.0, c=3.0, p_train=g.random(tu.p_train.shape),
        p_eval=g.random(tu.p_eval.shape), cost_train=tu.cost_train + 1, cost_eval=tu.cost_eval + 1,
        lapse_train=~tu.lapse_train, lapse_eval=~tu.lapse_eval, supervisor_kind="lapse",
        belief_train=(1.0 - tu.belief_train) if belief else tu.belief_train)
    labels = D.EvalLabels(I=(1 - sim.eval_labels.I).astype(np.int8))
    return dataclasses.replace(sim, trace=trace, truth=truth, eval_labels=labels)


def test_fits_invariant_to_trace_truth_and_labels(sim_budget_probe):
    sim = sim_budget_probe
    base, _ = X.fit_estimators(sim, EST, "ABCD", 10.0, 0.5)
    same, _ = X.fit_estimators(_perturbed(sim, belief=False), EST, "ABCD", 10.0, 0.5)
    for est in "ABCD":                         # D too: belief_train untouched
        assert fit_json(base[est]) == fit_json(same[est]), est
    moved, _ = X.fit_estimators(_perturbed(sim, belief=True), EST, "ABCD", 10.0, 0.5)
    for est in "ABC":
        assert fit_json(base[est]) == fit_json(moved[est]), est
    assert fit_json(base["D"]) != fit_json(moved["D"])     # D depends on truth only via belief_train
    assert not np.array_equal(base["D"].theta, moved["D"].theta)


@pytest.mark.parametrize("probes", [False, True])
@pytest.mark.parametrize("kind", ["recency", "betabern", "threshold_fatigue", "lapse"])
def test_fits_invariant_to_shadow_label_draws(monkeypatch, kind, probes):
    """DESIGN §0 condition 1: the held-out shadow labels (their label_eval / label_eval_latent
    uniforms swapped for constants, or every label forced to 1) leave the fitted parameters of A-D
    bit-identical, for every supervisor kind and both probe arms."""
    from supervisor_belief_drift import simulate as S
    from supervisor_belief_drift.supervisors import Decision

    u = tiny(kind=kind, probes=probes)
    base_sim = simulate(u)
    base, _ = X.fit_estimators(base_sim, EST, "ABCD", 10.0, 0.5)
    real = S._uniforms
    monkeypatch.setattr(S, "_uniforms", lambda unit, comp, *sub: (
        np.zeros_like(real(unit, comp, *sub)) if comp == "label_eval" else
        np.ones_like(real(unit, comp, *sub)) if comp == "label_eval_latent" else real(unit, comp, *sub)))
    swapped = simulate(u)
    monkeypatch.setattr(S, "_shadow_labels", lambda unit, sup, sh, mu, r, j: Decision(
        I=np.ones(sh.n, np.int8), p=np.ones(sh.n), cost=np.full(sh.n, sup.cost()), lapse=np.zeros(sh.n, bool)))
    forced = simulate(u)
    assert np.all(forced.eval_labels.I == 1) and not np.all(base_sim.eval_labels.I == 1)
    for sim in (swapped, forced):
        fits, _ = X.fit_estimators(sim, EST, "ABCD", 10.0, 0.5)
        for est in "ABCD":
            assert fit_json(base[est]) == fit_json(fits[est]), (kind, probes, est)


def test_estimators_receive_training_data_only(monkeypatch):
    calls: list[tuple[str, tuple]] = []

    def spy(name, fn):
        def wrapped(*args, **kw):
            assert not kw
            calls.append((name, args))
            return fn(*args)
        return wrapped

    monkeypatch.setattr(E, "FITTERS", {k: spy(k, f) for k, f in E.FITTERS.items()})
    monkeypatch.setattr(E, "fit_oracle", spy("D", E.fit_oracle))
    res = X.run_unit(tiny(budget=3, probes=True), EST, return_sim=True)
    sim = res["sim"]
    assert [n for n, _ in calls] == list("ABCD")
    forbidden = (D.Trace, D.Truth, D.EvalLabels, D.EvalFeatures, D.SimResult)
    trace_arrays = [np.asarray(v) for v in D._flat("", sim.trace).values()]
    for name, args in calls:
        assert type(args[0]) is D.TrainingData and args[0] is sim.train
        assert not any(isinstance(a, forbidden) for a in args)
        extra = args[1:-1] if name != "D" else args[2:-1]
        assert all(type(v) is float for v in extra) and extra == (10.0, 0.5)
        assert type(args[-1]) is C.EstimatorConfig
        if name == "D":
            assert args[1] is sim.truth.belief_train
        for v in D._flat("", args[0]).values():   # nothing in TrainingData aliases a Trace array
            assert not any(np.shares_memory(np.asarray(v), t) for t in trace_arrays)
    names = {f.name for f in dataclasses.fields(D.TrainingData)} | {f.name for f in dataclasses.fields(D.DecisionFeatures)}
    assert names.isdisjoint({f.name for f in dataclasses.fields(D.Trace)})
    assert names.isdisjoint({"a_exec", "a_robot", "state", "theta_star", "p_train", "belief_train"})


# ----------------------------------------------------------------------------- matched logits
@pytest.mark.parametrize("alpha", [0.0, 0.3])
def test_generator_logit_equals_estimator_logit_at_truth(alpha):
    b0 = 0.3
    sim = simulate(tiny(b0=b0, alpha=alpha, budget=3, probes=True))
    tr, tu = sim.train, sim.truth
    assert np.array_equal(tu.belief_train, model.recency_path(b0, alpha, tr.outcome))
    P = L.prepare(tr)
    el = tr.features.eligible
    th = np.asarray(tu.theta_star)
    cfg = C.EstimatorConfig()
    z_c = L.train_logits(np.r_[th, b0, alpha], P, L.spec_from_config("C", 10.0, 0.5, cfg))
    z_d = L.train_logits(th.copy(), P, L.spec_from_config("D", 10.0, 0.5, cfg, belief_true=tu.belief_train))
    assert np.array_equal(expit(z_c), tu.p_train[el]) and np.array_equal(z_c, z_d)
    assert np.all(tu.p_train[~el] == 0)
    fit_c = E.FitResult("C", th, {"b0": b0, "alpha": alpha}, 0.0, 0.0, 10.0, 0.5)
    fit_d = E.FitResult("D", th, {}, 0.0, 0.0, 10.0, 0.5)
    pe_c = expit(E.predict_logit(fit_c, sim.eval_features, tr))
    pe_d = expit(E.predict_logit(fit_d, sim.eval_features, tr, belief_true=tu.belief_train))
    assert np.array_equal(pe_c, tu.p_eval) and np.array_equal(pe_d, tu.p_eval)
    if alpha == 0.0:   # stationary model A is correctly specified at b = b0
        z_a = L.train_logits(np.r_[th, b0], P, L.spec_from_config("A", 10.0, 0.5, cfg))
        assert np.array_equal(z_a, z_c)
        fit_a = E.FitResult("A", th, {"b": b0}, 0.0, 0.0, 10.0, 0.5)
        assert np.array_equal(expit(E.predict_logit(fit_a, sim.eval_features, tr)), tu.p_eval)


# ----------------------------------------------------------------------------- CRN and pairing
def _episode_rows(sim: D.SimResult, e: int) -> dict[str, np.ndarray]:
    m = sim.train.features.episode == e
    f = sim.train.features
    return {"state": sim.trace.state[m], "a_robot": sim.trace.a_robot[m], "a_exec": sim.trace.a_exec[m],
            "I": sim.train.I[m], "psi": f.psi[m], "eligible": f.eligible[m], "p": sim.truth.p_train[m]}


def test_common_random_numbers_across_probe_arms():
    # alpha = 0: beliefs cannot depend on outcomes, so every ordinary episode must coincide exactly.
    off, on = simulate(tiny(alpha=0.0, budget=3)), simulate(tiny(alpha=0.0, budget=3, probes=True))
    probe_ep = np.flatnonzero(on.train.ep_is_probe)
    assert probe_ep.size == 3 * len(TINY_PROTO.probe_slots) and not off.train.ep_is_probe.any()
    for e in range(on.train.n_episodes):
        if e in probe_ep:
            continue
        a, b = _episode_rows(off, e), _episode_rows(on, e)
        for k in a:
            assert np.array_equal(a[k], b[k]), (e, k)
        assert off.train.outcome[e] == on.train.outcome[e]
    # probe slot j starts from the same matched state in every probe round
    first = {e: on.trace.state[np.flatnonzero(on.train.features.episode == e)[0]] for e in probe_ep}
    epr = TINY_ENV.episodes_per_round
    for j, pos in enumerate(TINY_PROTO.probe_slots):
        starts = [first[e] for e in probe_ep if e % epr == pos]
        assert len(starts) == 3 and all(np.array_equal(starts[0], s) for s in starts)
    # alpha > 0: arms coincide up to the first probe episode, and initial states always coincide
    off, on = simulate(tiny(alpha=0.3, budget=3)), simulate(tiny(alpha=0.3, budget=3, probes=True))
    probe_ep = np.flatnonzero(on.train.ep_is_probe)
    for e in range(int(probe_ep[0])):
        a, b = _episode_rows(off, e), _episode_rows(on, e)
        assert all(np.array_equal(a[k], b[k]) for k in a), e
    for e in set(range(on.train.n_episodes)) - set(probe_ep.tolist()):
        i0 = np.flatnonzero(off.train.features.episode == e)[0]
        i1 = np.flatnonzero(on.train.features.episode == e)[0]
        assert np.array_equal(off.trace.state[i0], on.trace.state[i1]), e


def test_paired_seed_eval_features_identical_across_conditions():
    units = [tiny(b0=0.2, alpha=0.0), tiny(b0=0.8, alpha=0.3, budget=2), tiny(kind="betabern", b0=0.5),
             tiny(kind="threshold_fatigue", b0=0.5), tiny(kind="lapse", b0=0.5),
             tiny(kind="betabern", b0=0.5, probes=True)]
    sims = [simulate(u) for u in units]
    ref = sims[0]
    ref_ev = D._flat("", ref.eval_features)
    for s in sims[1:]:
        ev = D._flat("", s.eval_features)
        assert ev.keys() == ref_ev.keys()
        for k in ev:
            assert np.array_equal(ev[k], ref_ev[k]), k
        assert np.array_equal(s.trace.eval_state, ref.trace.eval_state)
    # a different seed gives different shadow states (the pairing is per seed, not global)
    other = simulate(tiny(b0=0.2, alpha=0.0, seed=SEED + 1))
    assert not np.array_equal(other.trace.eval_state[:1], ref.trace.eval_state[:1])


# ----------------------------------------------------------------------------- parallel helper
def test_parallel_pool_matches_serial_and_pins_threads():
    jobs = [X.Job(tiny(alpha=0.05), EST, ("A",)), X.Job(tiny(alpha=0.05, seed=SEED + 1), EST, ("A",))]
    par = X.run_units(jobs, n_workers=2)
    ser = X.run_units(jobs, n_workers=1)
    assert [r["rows"] for r in par] == [r["rows"] for r in ser]
    assert [r["fits"] for r in par] == [r["fits"] for r in ser]
    assert X.parallel_map(os.getenv, list(X.THREAD_ENV), n_workers=2) == ["1"] * len(X.THREAD_ENV)


# ----------------------------------------------------------------------------- go/no-go script design
def test_gonogo_design_matches_design_doc():
    import importlib.util
    from pathlib import Path
    path = Path(__file__).resolve().parents[1] / "experiments" / "gonogo.py"
    spec = importlib.util.spec_from_file_location("gonogo_under_test", path)
    g = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(g)
    assert g.SEEDS == tuple(range(1000, 1010)) and g.B0_CELLS == (0.2, 0.5, 0.8) and g.THRESHOLD == 0.9
    assert (g.BETA_KNOWN, g.C_KNOWN) == (10.0, 0.5) and g.N_PERM == 3 and len(g.PERM_SEEDS) == 3
    for b0 in g.B0_CELLS:
        u = g.cell_unit(b0, 1000)
        s = u.supervisor
        assert (s.kind, s.b0, s.alpha, s.budget, s.beta, s.c) == ("recency", b0, 0.0, None, 10.0, 0.5)
        assert not u.protocol.probes and u.env == C.EnvConfig()
    with pytest.raises(AssertionError):
        g.cell_unit(0.2, 0)                       # main seeds refused
    p0, p1 = g.permutation(g.cell_unit(0.2, 1000), 0, 0, 50), g.permutation(g.cell_unit(0.2, 1000), 0, 1, 50)
    assert sorted(p0) == list(range(50)) and not np.array_equal(p0, p1)
    assert np.array_equal(p0, g.permutation(g.cell_unit(0.2, 1000), 0, 0, 50))
    assert g.PERM_COMPONENT == __import__("supervisor_belief_drift.rng", fromlist=["COMPONENT"]).COMPONENT["perm_null"]
