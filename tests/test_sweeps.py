"""Phase 3 sweep definitions, hashing, freeze guard, atomic raw IO and the resumable workers.
Only pilot seeds are ever simulated here."""
import dataclasses
import json
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import pytest

from supervisor_belief_drift import diagnostics as dg
from supervisor_belief_drift import analysis as AN
from supervisor_belief_drift import config as C
from supervisor_belief_drift import data as D
from supervisor_belief_drift import sweeps as S

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))

import _synthetic  # noqa: E402
import analyze as AZ  # noqa: E402
import figures as FG  # noqa: E402
import run_sweep as RS  # noqa: E402

REPO = Path(__file__).resolve().parents[1]


# ----------------------------------------------------------------------------- expansion and roles
def test_main_sweep_expansion_counts():
    sw = S.main_sweep()
    assert len(sw.cells) == 36 + 12 + 4
    kinds = Counter(c.supervisor["kind"] for c in sw.cells)
    assert kinds == {"recency": 36, "betabern": 12, "threshold_fatigue": 2, "lapse": 2}
    datas, fits = S.expand(sw)
    assert len(datas) == 52 * 20 and {d.unit.seed for d in datas} == set(C.MAIN_SEEDS)
    by = Counter(t.fit_name for t in fits)
    assert by["matched"] == 52 * 20
    for g in ("sens_sigma_gamma_0.3", "sens_sigma_gamma_3", "sens_tau_0.01", "sens_tau_0.05"):
        assert by[g] == 4 * 20
    assert len(fits) == 1040 + 320
    _, req = S.expand(sw, include_optional=False)
    assert len(req) == 1040 and {t.fit_name for t in req} == {"matched"}
    # every dataset is distinct and every fit id unique
    assert len({d.data_id for d in datas}) == len(datas)
    assert len({t.fit_id for t in fits}) == len(fits)
    # recency grid and budgets
    rec = [c for c in sw.cells if c.supervisor["kind"] == "recency"]
    assert {(c.supervisor["alpha"], c.supervisor["b0"], c.supervisor["budget"], c.probes) for c in rec} == {
        (a, b, bud, p) for a in (0.0, 0.05, 0.3) for b in (0.2, 0.8) for bud in (None, 6, 3) for p in (False, True)}
    bb = [c for c in sw.cells if c.supervisor["kind"] == "betabern"]
    assert {(c.supervisor["strength"], c.supervisor["b0"], c.probes) for c in bb} == {
        (s, m, p) for s in (2.0, 20.0) for m in (0.2, 0.5, 0.8) for p in (False, True)}
    assert all(c.supervisor["budget"] is None for c in bb)
    rob = [c for c in sw.cells if c.supervisor["kind"] in ("threshold_fatigue", "lapse")]
    assert all(c.supervisor["strength"] == 2.0 and c.supervisor["b0"] == 0.5 for c in rob)


def test_role_tags():
    sw = S.main_sweep()
    with_role = lambda r: sorted(c.name for c in sw.cells if r in c.roles)  # noqa: E731
    assert with_role("H1_primary") == ["betabern-s2-m00.5-Binf-P0"]
    assert with_role("H1_secondary_arm") == ["betabern-s2-m00.5-Binf-P1"]
    assert with_role("H3") == ["recency-a0-b00.2-Binf-P0", "recency-a0-b00.8-Binf-P0"]
    assert with_role("mismatch") == sorted(S.MISMATCH_CELLS)
    assert len(with_role("H2")) == 12 + 2           # recency (unlimited budget) both arms + H1 cell both arms
    assert len(with_role("H2_budget")) == 24
    assert len(with_role("robustness")) == 4
    h1 = sw.cell(S.H1_PRIMARY)
    assert h1.supervisor == {"kind": "betabern", "b0": 0.5, "strength": 2.0, "budget": None} and not h1.probes
    u = h1.unit(1000)
    assert u.supervisor.beta == 10.0 and u.supervisor.c == 0.5 and u.protocol.probes is False
    assert all(r in S.ROLES for c in sw.cells for r in c.roles)
    assert S.role_category(h1.roles) == "confirmatory"
    assert S.role_category(sw.cell(S.H1_SECONDARY).roles) == "prespecified-estimation"
    assert S.role_category(("mismatch", "exploratory")) == "core-post-plan"
    assert S.role_category(("exploratory",)) == "exploratory"


def test_mismatch_sweep_uses_main_datasets():
    mm, main = S.mismatch_sweep(), S.main_sweep()
    datas, fits = S.expand(mm)
    assert len(datas) == 3 * 20 and len(fits) == 3 * 9 * 20
    assert all(t.estimators == ("A", "B", "C", "D") for t in fits)
    assert mm.data_sweep == main.out
    main_ids = {d.data_id for d in S.expand(main)[0]}
    assert {d.data_id for d in datas} <= main_ids          # same UnitConfigs -> same datasets
    f = next(f for f in mm.fits if f.name == "mismatch_b2_c0.5")
    assert f.assumed(main.cell(S.H1_PRIMARY).unit(0)) == (20.0, 0.25)
    assert next(f for f in mm.fits if f.name == "mismatch_b1_c1").assumed(main.cell(S.H1_PRIMARY).unit(0)) is None
    assert {(f.beta_ratio, f.c_ratio) for f in mm.fits} == {(a, b) for a in (0.5, 1, 2) for b in (0.5, 1, 2)}
    assert {f.category for f in mm.fits} == {"core-post-plan"}


def test_committed_configs_match_builders_and_are_not_frozen():
    for fname, sw in S.default_configs().items():
        p = REPO / "configs" / fname
        assert p.exists(), fname
        d = json.loads(p.read_text())
        assert d["frozen"] is False
        loaded = S.load_sweep(p)
        assert loaded.to_dict() == sw.to_dict(), fname
        assert d["sweep_hash"] == S.sweep_hash(loaded)
    smoke = S.load_sweep(REPO / "configs" / "sweep_pilot_smoke.json")
    main = S.load_sweep(REPO / "configs" / "sweep_main.json")
    assert smoke.seeds == (1000, 1001, 1002) and set(smoke.seeds) <= set(C.PILOT_SEEDS)
    assert [c.to_dict() for c in smoke.cells] == [c.to_dict() for c in main.cells]
    assert "PILOT" in smoke.label and not main.label
    sm = S.load_sweep(REPO / "configs" / "sweep_pilot_smoke_mismatch.json")
    assert sm.data_sweep == smoke.out and sm.seeds == smoke.seeds


def test_sweep_hash_covers_plan_not_free_text():
    sw = S.main_sweep(seeds=(1000, 1001))
    h = S.sweep_hash(sw)
    assert S.sweep_hash(dataclasses.replace(sw, frozen=True, label="x", description="y")) == h
    assert S.sweep_hash(dataclasses.replace(sw, seeds=(1000, 1002))) != h
    cells = list(sw.cells)
    cells[0] = dataclasses.replace(cells[0], supervisor={**cells[0].supervisor, "beta": 11.0})
    assert S.sweep_hash(dataclasses.replace(sw, cells=tuple(cells))) != h
    fits = list(sw.fits)
    fits[0] = dataclasses.replace(fits[0], est_overrides={"n_starts": 8})
    assert S.sweep_hash(dataclasses.replace(sw, fits=tuple(fits))) != h


def test_validate_sweep_rejects_bad_definitions():
    sw = S.main_sweep(seeds=(1000,))
    d = sw.to_dict()
    d["cells"][0]["roles"] = ["H9"]
    with pytest.raises(ValueError):
        S.sweep_from_dict(d)
    d = sw.to_dict()
    d["fits"][0]["category"] = "confirmatoryish"
    with pytest.raises(ValueError):
        S.sweep_from_dict(d)
    d = sw.to_dict()
    d["cells"][1] = dict(d["cells"][0], name="dup-of-0")
    with pytest.raises(ValueError):
        S.sweep_from_dict(d)


# ----------------------------------------------------------------------------- freeze guard
def _g(repo, *a):
    return subprocess.run(["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@example.invalid", *a],
                          check=True, capture_output=True, text=True).stdout.strip()


@pytest.fixture
def repo(tmp_path):
    """A throwaway git repository (NOT the project repo) with one committed 'code' file."""
    r = tmp_path / "repo"
    (r / "configs").mkdir(parents=True)
    _g(r, "init", "-q")
    (r / "code.py").write_text("x = 1\n")
    _g(r, "add", "-A")
    _g(r, "commit", "-q", "-m", "code")
    return r


def _freeze(repo, *, hashes, code=None, commit="HEAD", do_commit=True, extra=None):
    """Write <tmp repo>/configs/FROZEN.json (code commit = ``commit``) and optionally commit it."""
    rev = _g(repo, "rev-parse", commit) if commit else None
    d = {"sweep_hashes": hashes, "compute_source_sha256": code or S.freeze_code_hash(), **(extra or {})}
    if rev:
        d["git_commit"] = rev
    fp = repo / "configs" / "FROZEN.json"
    fp.write_text(json.dumps(d))
    if do_commit:
        _g(repo, "add", "-A")
        _g(repo, "commit", "-q", "-m", "freeze")
    return fp


def test_freeze_guard_refuses_main_seeds():
    sw = S.main_sweep()
    clean = lambda: []  # noqa: E731
    with pytest.raises(PermissionError, match="--main"):
        S.freeze_guard(sw, main_flag=False, dirty_fn=clean)
    with pytest.raises(PermissionError, match="does not exist"):
        S.freeze_guard(sw, main_flag=True, frozen_path=Path("/nonexistent/FROZEN.json"), dirty_fn=clean)


def test_freeze_guard_passes_only_with_all_conditions(repo):
    sw = S.main_sweep()
    h = S.sweep_hash(sw)
    fp = _freeze(repo, hashes={"main": h})
    ok = S.freeze_guard(sw, main_flag=True, frozen_path=fp, repo=repo)
    assert ok["main"] is True and ok["sweep_hash"] == h and ok["freeze_code_sha256"] == S.freeze_code_hash()
    # docs / progress log changes after the freeze are allowed
    (repo / "PROGRESS.md").write_text("frozen\n")
    _g(repo, "add", "-A")
    _g(repo, "commit", "-q", "-m", "log")
    assert S.freeze_guard(sw, main_flag=True, frozen_path=fp, repo=repo)["main"] is True
    # a changed config is refused even with FROZEN.json
    with pytest.raises(PermissionError, match="not listed"):
        S.freeze_guard(dataclasses.replace(sw, seeds=sw.seeds[:-1]), main_flag=True, frozen_path=fp, repo=repo)
    # a dirty tree is refused
    (repo / "scratch.txt").write_text("x")
    with pytest.raises(PermissionError, match="not clean"):
        S.freeze_guard(sw, main_flag=True, frozen_path=fp, repo=repo)
    with pytest.raises(PermissionError, match="git status"):
        S.freeze_guard(sw, main_flag=True, frozen_path=fp, repo=repo, dirty_fn=lambda: None)


def test_freeze_guard_refuses_code_change_after_freeze(repo):
    sw = S.main_sweep()
    h = S.sweep_hash(sw)
    # (1) the frozen code hash differs from the code that would run (uncommitted or committed edit)
    fp = _freeze(repo, hashes={"main": h}, code="0" * 64)
    with pytest.raises(PermissionError, match="code hash"):
        S.freeze_guard(sw, main_flag=True, frozen_path=fp, repo=repo, dirty_fn=lambda: [])
    # (2) a code-hash-changing function (an edit to the package after the freeze) is refused
    fp = _freeze(repo, hashes={"main": h})
    with pytest.raises(PermissionError, match="code hash"):
        S.freeze_guard(sw, main_flag=True, frozen_path=fp, repo=repo, code_hash_fn=lambda: "f" * 64)
    # (3) a committed code change after the frozen commit is refused
    (repo / "code.py").write_text("x = 2\n")
    _g(repo, "add", "-A")
    _g(repo, "commit", "-q", "-m", "post-freeze edit")
    with pytest.raises(PermissionError, match="changed since the frozen commit"):
        S.freeze_guard(sw, main_flag=True, frozen_path=fp, repo=repo)


def test_freeze_guard_frozen_file_must_be_committed(repo):
    sw = S.main_sweep()
    h = S.sweep_hash(sw)
    fp = _freeze(repo, hashes={"main": h}, do_commit=False)          # untracked
    with pytest.raises(PermissionError, match="not tracked"):
        S.freeze_guard(sw, main_flag=True, frozen_path=fp, repo=repo, dirty_fn=lambda: [])
    (repo / ".gitignore").write_text("configs/FROZEN.json\n")        # ignored: clean status, still untracked
    _g(repo, "add", ".gitignore")
    _g(repo, "commit", "-q", "-m", "ignore")
    assert S.git_dirty_paths(repo) == []
    with pytest.raises(PermissionError, match="not tracked"):
        S.freeze_guard(sw, main_flag=True, frozen_path=fp, repo=repo)
    (repo / ".gitignore").unlink()
    fp = _freeze(repo, hashes={"main": h})
    fp.write_text(fp.read_text().replace("}", ', "edited": true}'))  # differs from HEAD
    with pytest.raises(PermissionError, match="differs from its committed HEAD"):
        S.freeze_guard(sw, main_flag=True, frozen_path=fp, repo=repo, dirty_fn=lambda: [])
    fp = _freeze(repo, hashes={"main": h}, commit=None)               # no git_commit recorded
    with pytest.raises(PermissionError, match="git_commit"):
        S.freeze_guard(sw, main_flag=True, frozen_path=fp, repo=repo)


def test_freeze_guard_pilot_and_mixed_seeds():
    pilot = S.main_sweep(seeds=(1000, 1001), out="pilot/x")
    assert S.freeze_guard(pilot, main_flag=False, dirty_fn=lambda: ["dirty"])["main"] is False
    with pytest.raises(PermissionError, match="pilot"):
        S.freeze_guard(pilot, main_flag=True)
    with pytest.raises(PermissionError, match="mix"):
        S.freeze_guard(S.main_sweep(seeds=(0, 1000)), main_flag=True)
    with pytest.raises(PermissionError, match="neither"):
        S.freeze_guard(S.main_sweep(seeds=(5000,), out="pilot/x"), main_flag=False)


def test_pilot_sweeps_cannot_write_to_main_results():
    for sw in (S.main_sweep(seeds=(1000,)),                                   # out = "main"
               S.mismatch_sweep(seeds=(1000,), out="pilot/mm"),              # data_sweep = "main"
               S.main_sweep(seeds=(1000,), out="other")):
        with pytest.raises(PermissionError, match="pilot sweeps must stay under"):
            S.freeze_guard(sw, main_flag=False)
    with pytest.raises(PermissionError, match="must not use results/pilot"):
        S.freeze_guard(S.main_sweep(out="pilot/m"), main_flag=True)


def test_write_configs_refuses_frozen_files(tmp_path):
    cdir = tmp_path / "configs"
    paths = S.write_default_configs(cdir, frozen_path=tmp_path / "none.json")
    assert len(paths) == 4
    before = {p.name: p.read_text() for p in paths}
    main_hash = json.loads((cdir / "sweep_main.json").read_text())["sweep_hash"]
    frozen = tmp_path / "FROZEN.json"
    for rec in ({"sweep_hashes": {"main": main_hash}}, {"sweep_hashes": {}, "config_files": ["configs/sweep_main.json"]}):
        frozen.write_text(json.dumps(rec))
        with pytest.raises(PermissionError, match="frozen config"):
            S.write_default_configs(cdir, frozen_path=frozen)
    d = json.loads((cdir / "sweep_mismatch.json").read_text())
    d["frozen"] = True
    (cdir / "sweep_mismatch.json").write_text(json.dumps(d))
    with pytest.raises(PermissionError, match="sweep_mismatch.json"):
        S.write_default_configs(cdir, frozen_path=tmp_path / "none.json")
    assert {p.name: p.read_text() for p in paths if p.name != "sweep_mismatch.json"} == \
        {k: v for k, v in before.items() if k != "sweep_mismatch.json"}          # nothing was written


def test_run_sweep_cli_refuses_main_config(capsys, monkeypatch, tmp_path):
    # Written before the M3 freeze (it asserted FROZEN.json did not exist). Since reporting revision R1 the
    # package/pipeline code differs from the frozen code hash, so a main-seed run is refused either way.
    if (REPO / "configs" / "FROZEN.json").exists():
        frozen = json.loads((REPO / "configs" / "FROZEN.json").read_text())
        assert frozen["compute_source_sha256"] != S.freeze_code_hash()

    def boom(*a, **k):  # if the guard ever let a main-seed sweep through, fail before any work
        raise AssertionError("main-seed work was started")

    monkeypatch.setattr(RS.X, "parallel_map", boom)
    cfg = str(REPO / "configs" / "sweep_main.json")
    assert RS.main([cfg, "--root", str(tmp_path)]) == 2
    assert RS.main([cfg, "--main", "--root", str(tmp_path)]) == 2
    assert "REFUSED" in capsys.readouterr().err
    assert RS.main([cfg, "--dry-run", "--root", str(tmp_path)]) == 0     # dry run reports, generates nothing
    out = capsys.readouterr().out
    assert S.sweep_hash(S.load_sweep(cfg)) in out and "would REFUSE" in out
    assert not any(tmp_path.iterdir())


def test_expand_never_allows_main_seeds_by_default():
    datas, fits = S.expand(S.main_sweep())
    assert not any(d.allow_main_seeds for d in datas) and not any(t.allow_main_seeds for t in fits)


# ----------------------------------------------------------------------------- IO
def test_atomic_write_leaves_no_temp_files(tmp_path):
    p = tmp_path / "a" / "x.json"
    S.atomic_write_json({"v": [1.0, float("nan")]}, p)
    S.atomic_write_json({"v": 2}, p)
    assert json.loads(p.read_text()) == {"v": 2}
    assert [q.name for q in p.parent.iterdir()] == ["x.json"]


def test_sim_hash_survives_raw_roundtrip(tmp_path):
    sim = _synthetic.make_sim(1000, n_rounds=3, episodes_per_round=4, T=6)
    h = S.sim_hash(sim)
    d = tmp_path / "data" / "x"
    S.save_raw_atomic(sim, d, {"data_hash": h})
    back = S.load_raw_dir(d)
    assert S.sim_hash(back) == h
    assert S.sim_hash(_synthetic.make_sim(1001, n_rounds=3, episodes_per_round=4, T=6)) != h
    assert sorted(p.name for p in d.iterdir()) == sorted([f"{p}.npz" for p in
                                                          ("train", "eval_features", "eval_labels", "trace", "truth")]
                                                         + ["meta.json"])


def test_workers_end_to_end_and_resume(tmp_path):
    """One real pilot dataset (H3 cell, seed 1000), estimator A only: data phase, fit phase,
    resume (skip) and a second sweep reusing the first sweep's raw data."""
    base = S.main_sweep(seeds=(1000,), out="t/main", name="t_main")
    cell = base.cell(S.H3_CELLS[0])
    sw = dataclasses.replace(base, cells=(cell,), fits=(S.FitSpec("matched", ("A",), (cell.name,), "exploratory"),))
    datas, fits = S.expand(sw, root=tmp_path)
    assert len(datas) == 1 and len(fits) == 1
    rec = S.run_data_task(datas[0])
    assert rec["skipped"] is False and rec["data_source"] == "simulated"
    assert len(rec["belief_true"]) == 200 and len(rec["episode_digest"]) == 200
    assert np.allclose(rec["belief_true"], 0.2)                  # alpha = 0: constant belief
    assert S.run_data_task(datas[0])["skipped"] is True
    ft = dataclasses.replace(fits[0], raw_path=rec["raw_dir"], data_hash=rec["data_hash"])
    st = S.run_fit_task(ft)
    assert st["skipped"] is False
    assert S.run_fit_task(ft)["skipped"] is True
    rows, recs = S.collect(sw, [ft], datas, tmp_path)
    assert len(rows) == 1 and rows[0]["estimator"] == "A" and rows[0]["cell"] == cell.name
    assert rows[0]["fit_category"] == "confirmatory" and rows[0]["data_hash"] == rec["data_hash"]
    assert rows[0]["cosine"] > 0.99
    # a second sweep with data_sweep = first sweep reuses (loads) the saved dataset
    sw2 = dataclasses.replace(sw, name="t_mm", out="t/mm", data_sweep="t/main",
                              fits=(S.FitSpec("mismatch_b2_c1", ("A",), (cell.name,), "core-post-plan", beta_ratio=2.0),))
    d2, f2 = S.expand(sw2, root=tmp_path)
    rec2 = S.run_data_task(d2[0])
    assert rec2["data_source"].startswith("loaded:raw/t/main/") and rec2["data_hash"] == rec["data_hash"]
    f2t = dataclasses.replace(f2[0], raw_path=rec2["raw_dir"], data_hash=rec2["data_hash"])
    S.run_fit_task(f2t)
    rows2, _ = S.collect(sw2, [f2t], d2, tmp_path)
    assert rows2[0]["beta_assumed"] == 20.0 and rows2[0]["c_assumed"] == 0.5 and rows2[0]["beta_ratio"] == 2.0


def test_data_task_refuses_main_seed_without_guard(tmp_path):
    sw = S.main_sweep(seeds=(0,), out="t/m")
    datas, _ = S.expand(sw, root=tmp_path)
    with pytest.raises(PermissionError):
        S.run_data_task(datas[0])
    assert not (tmp_path / "raw" / "t" / "m" / "data").exists()


# ----------------------------------------------------------------------------- categories
def test_row_category_confirmatory_only_for_A_and_C_in_H1_and_H3():
    sw = S.main_sweep(seeds=(1000,))
    matched = sw.fit("matched")
    cat = lambda cell, est: S.row_category(sw.cell(cell).roles, matched, est)  # noqa: E731
    for cell in (S.H1_PRIMARY, *S.H3_CELLS):
        assert [cat(cell, e) for e in "ABCD"] == ["confirmatory", "exploratory", "confirmatory", "exploratory"]
    assert [cat(S.H1_SECONDARY, e) for e in "ABCD"] == ["prespecified-estimation", "exploratory",
                                                        "prespecified-estimation", "exploratory"]
    h2 = S.recency_cell_name(0.05, 0.2, None, True)
    assert [cat(h2, e) for e in "ABCD"] == ["exploratory", "exploratory", "prespecified-estimation", "exploratory"]
    assert cat(S.recency_cell_name(0.3, 0.8, 3, False), "C") == "exploratory"
    assert S.row_category(sw.cell(S.H1_PRIMARY).roles, sw.fit("sens_tau_0.01"), "A") == "exploratory"
    mm = S.mismatch_sweep(seeds=(1000,))
    assert S.row_category(mm.cell(S.H1_PRIMARY).roles, mm.fit("mismatch_b1_c1"), "C") == "core-post-plan"


# ----------------------------------------------------------------------------- matched prefix (H2 companion)
def test_matched_prefix_stats_common_steps_are_identical_states():
    cell = S.main_sweep(seeds=(1000,)).cell(S.recency_cell_name(0.05, 0.2, None, True))
    from supervisor_belief_drift.simulate import simulate
    sim = simulate(cell.unit(1000))
    st = S.matched_prefix_stats(sim)
    assert [x["probe_rank"] for x in st] == [0, 1, 2] and all(x["n_probe_episodes"] == 5 for x in st)
    assert [x["round"] for x in st] == sorted(int(r) for r in sim.truth.probe_rounds)
    f, trc = sim.train.features, sim.trace
    for x in st:
        assert 0 < x["n_common_decisions"] <= x["n_prefix_decisions"]
        assert x["n_prefix_interventions"] == x["n_episodes_intervened"]     # the prefix ends at the 1st intervention
    # the common prefix really is the same states in every probe round (per slot j, step t)
    ep_r = np.asarray(sim.train.ep_round)
    probe = np.flatnonzero(sim.train.ep_is_probe)
    by_round = [sorted(e for e in probe if ep_r[e] == r) for r in sorted(set(ep_r[probe]))]
    for j in range(5):
        eps = [rr[j] for rr in by_round]
        L = min(int(np.sum(trc.matched_prefix & (f.episode == e))) for e in eps)
        states = [trc.state[(f.episode == e)][:L] for e in eps]
        assert all(np.array_equal(states[0], q) for q in states[1:])
    nop = simulate(S.main_sweep(seeds=(1000,)).cell(S.recency_cell_name(0.05, 0.2, None, False)).unit(1000))
    assert S.matched_prefix_stats(nop) == []


# ----------------------------------------------------------------------------- tiny end-to-end sweep (pilot seed)
TINY_CELL = S.H3_CELLS[0]


def _tiny_sweep(out="pilot/t/main", **cell_overrides):
    base = S.main_sweep(seeds=(1000,), out=out, name="tiny", label=S.PILOT_LABEL)
    cell = base.cell(TINY_CELL)
    if cell_overrides:
        cell = dataclasses.replace(cell, supervisor={**cell.supervisor, **cell_overrides})
    return dataclasses.replace(
        base, cells=(cell,), fits=(S.FitSpec("matched", ("A", "C"), (cell.name,), "exploratory"),),
        profiles=S.ProfileSpec(cells=(cell.name,), b0_grid=(0.0, 0.2, 0.5), alpha_grid=(0.0, 0.02, 0.1)))


def _write_cfg(path, sw):
    path.write_text(json.dumps({**sw.to_dict(), "sweep_hash": S.sweep_hash(sw)}))
    return path


@pytest.fixture(scope="module")
def tiny(tmp_path_factory):
    """One real pilot dataset (H3 cell, seed 1000), A and C fits, a 3 x 3 profile: run through the CLI."""
    base = tmp_path_factory.mktemp("tiny")
    root = base / "results"
    cfg = _write_cfg(base / "tiny.json", _tiny_sweep())
    assert RS.main([str(cfg), "--root", str(root), "--workers", "1"]) == 0
    assert RS.main([str(cfg), "--root", str(root), "--workers", "1", "--stage", "profiles"]) == 0
    return base


def _copy(tiny, tmp_path):
    shutil.copytree(tiny, tmp_path / "w")
    return tmp_path / "w", tmp_path / "w" / "results", tmp_path / "w" / "tiny.json"


def test_tiny_outputs_verify_and_resume(tiny, tmp_path, capsys):
    base, root, cfg = _copy(tiny, tmp_path)
    sw = S.load_sweep(cfg)
    v = S.load_verified(sw, root)
    assert len(v["rows"]) == 2 and {r["estimator"] for r in v["rows"]} == {"A", "C"}
    assert {r["fit_category"] for r in v["rows"]} == {"confirmatory"}
    man = v["manifest"]
    assert man["main_seeds"] is False and set(man["files"]) == set(S.OUTPUT_FILES)
    assert man["resume_key"] == S.resume_key() and man["freeze_code_sha256"] == S.freeze_code_hash()
    pv = S.load_verified_profiles(sw, v, root)
    rec = pv["records"][0]
    assert len(pv["records"]) == 1 and np.asarray(rec["profile_alpha_dev"]).shape == (3,)
    assert min(rec["profile_alpha_dev"]) == 0.0 and rec["truth"] == {"alpha": 0.0, "b0": 0.2}
    assert rec["grid_min_minus_fit_nll"] > -1e-6 or rec["argmin_alpha"] in (0.0, 0.02, 0.1)
    assert np.isfinite(rec["fisher"]["se_b0"])
    oc = rec["optimisation_checks"]                       # nuisance check + prior-corrected grid-vs-fit gap
    assert 4 <= oc["nuisance"]["n_points"] <= 9 and oc["nuisance"]["n_dirs"] == dg.NUISANCE_FINAL_N_DIRS
    assert oc["n_grid_points"] == 9
    rf = oc["refinement"]                                 # multi-start refinement of the profile
    assert rf["converged"] and rf["n_seed_dirs"] == dg.NUISANCE_N_DIRS and rf["max_change_vs_warm_start"] >= 0.0
    assert np.isfinite(oc["nuisance"]["max_improvement"]) and 0.0 < oc["frac_success"] <= 1.0
    assert oc["penalised_gap_at_grid_min"] == pytest.approx(oc["grid_min_minus_fit_nll"] - oc["prior_offset"])
    assert oc["penalised_gap_min"] > -1e-6 and oc["grid_below_fit"] is False
    assert AN.profile_edge_flags(rec)["status"] in (AN.EDGE_BOUNDARY, AN.EDGE_TRUNCATED, AN.EDGE_INTERIOR)
    # rerun: everything is skipped and the outputs still verify
    capsys.readouterr()
    assert RS.main([str(cfg), "--root", str(root), "--workers", "1"]) == 0
    assert RS.main([str(cfg), "--root", str(root), "--workers", "1", "--stage", "profiles"]) == 0
    out = capsys.readouterr().out
    assert "{'skipped': 1}" in out and out.count("ran 0, skipped 1") == 2      # fit phase and profile phase
    S.load_verified_profiles(sw, S.load_verified(sw, root), root)


def test_stale_results_are_refused(tiny, tmp_path, capsys):
    """HIGH 1: a changed config (here c 0.5 -> 0.7) must not be analysed with the old rows."""
    base, root, cfg = _copy(tiny, tmp_path)
    changed = _tiny_sweep(c=0.7)
    with pytest.raises(S.ProvenanceError, match="stale"):
        S.load_verified(changed, root)
    cfg2 = _write_cfg(base / "changed.json", changed)
    assert AZ.main(["--main-sweep", str(cfg2), "--root", str(root), "--out", str(base / "an")]) == 2
    assert "REFUSED" in capsys.readouterr().err and not (base / "an").exists()
    # profiles of the old plan are refused for the new plan too
    with pytest.raises(S.ProvenanceError):
        S.load_verified_profiles(changed, S.load_verified(S.load_sweep(cfg), root), root)


def test_modified_or_incomplete_rows_are_refused(tiny, tmp_path):
    base, root, cfg = _copy(tiny, tmp_path)
    sw = S.load_sweep(cfg)
    d = root / sw.out
    rows = json.loads((d / "rows.json").read_text())
    S.atomic_write_json(rows[:1], d / "rows.json")                     # a row lost after the run
    with pytest.raises(S.ProvenanceError, match="modified after the run"):
        S.load_verified(sw, root)
    man = json.loads((d / "manifest.json").read_text())
    man["files"]["rows.json"] = S.file_sha256(d / "rows.json")       # even if the manifest is "fixed" ...
    S.atomic_write_json(man, d / "manifest.json")
    with pytest.raises(S.ProvenanceError, match="not the planned set"):   # ... the row set is checked
        S.load_verified(sw, root)
    S.atomic_write_json(rows + rows[:1], d / "rows.json")
    man["files"]["rows.json"] = S.file_sha256(d / "rows.json")
    S.atomic_write_json(man, d / "manifest.json")
    with pytest.raises(S.ProvenanceError, match="duplicated rows"):
        S.load_verified(sw, root)
    (d / "manifest.json").unlink()
    with pytest.raises(S.ProvenanceError, match="has not been run"):
        S.load_verified(sw, root)


def test_main_seed_manifest_requirements(tmp_path):
    sw = S.main_sweep(seeds=(0,), out="t/main")
    d = tmp_path / "t" / "main"
    d.mkdir(parents=True)
    for fn in S.OUTPUT_FILES:
        (d / fn).write_text("[]")
    man = {"sweep_hash_expanded_plan": S.sweep_hash(sw), "sweep": sw.name, "out": sw.out, "data_sweep": None,
           "seeds": [0], "files": {fn: S.file_sha256(d / fn) for fn in S.OUTPUT_FILES},
           "main_seeds": False, "frozen_file": None, "git_dirty": True}
    S.atomic_write_json(man, d / "manifest.json")
    with pytest.raises(S.ProvenanceError) as e:
        S.load_verified(sw, tmp_path, frozen_path=tmp_path / "FROZEN.json")
    msg = str(e.value)
    assert "main_seeds=true" in msg and "frozen_file" in msg and "git_dirty" in msg and "does not exist" in msg


def test_mismatch_link_is_verified(tiny, tmp_path):
    base, root, cfg = _copy(tiny, tmp_path)
    sw = S.load_sweep(cfg)
    v = S.load_verified(sw, root)
    mm = dataclasses.replace(sw, name="tiny_mm", out="pilot/t/mm", data_sweep="pilot/t/other", profiles=None)
    mmv = {"datasets": [dict(v["datasets"][0])]}
    with pytest.raises(S.ProvenanceError, match="data_sweep"):
        S.verify_linked(sw, v, mm, mmv)
    mm = dataclasses.replace(mm, data_sweep=sw.out)
    assert S.verify_linked(sw, v, mm, mmv)["n_shared"] == 1
    mmv["datasets"][0]["data_hash"] = "0" * 64
    with pytest.raises(S.ProvenanceError, match="differ in data_hash"):
        S.verify_linked(sw, v, mm, mmv)


def _corrupt_train(raw_dir):
    p = raw_dir / "train.npz"
    tr = D.load_npz(D.TrainingData, p)
    D.save_npz(dataclasses.replace(tr, I=(1 - tr.I).astype(tr.I.dtype)), p)


def test_corrupted_raw_data_is_refused(tiny, tmp_path, capsys):
    """MED 3: flipped intervention labels in train.npz are caught on the data skip path, by every
    new fit and by every new profile; nothing is fitted on the corrupted arrays."""
    base, root, cfg = _copy(tiny, tmp_path)
    sw = S.load_sweep(cfg)
    datas, fits = S.expand(sw, root=root)
    rec = json.loads(S.dataset_record_path(sw.out, datas[0].data_id, root).read_text())
    _corrupt_train(root / rec["raw_dir"])
    with pytest.raises(S.DataIntegrityError, match="refusing"):
        S.run_data_task(datas[0])
    ft = dataclasses.replace(fits[0], fit_id=fits[0].fit_id, raw_path=rec["raw_dir"], data_hash=rec["data_hash"])
    S.unit_path(sw.out, ft.fit_id, root).unlink()                       # force a new fit
    with pytest.raises(S.DataIntegrityError):
        S.run_fit_task(ft)
    assert not S.unit_path(sw.out, ft.fit_id, root).exists()
    assert RS.main([str(cfg), "--root", str(root), "--workers", "1"]) == 2
    assert "REFUSED" in capsys.readouterr().err
    pt = dataclasses.replace(S.expand_profiles(sw, root=root)[0], raw_path=rec["raw_dir"], data_hash=rec["data_hash"])
    S.profile_paths(sw.out, pt.prof_id, root)[0].unlink()
    with pytest.raises(S.DataIntegrityError):
        S.run_profile_task(pt)


def test_fit_not_reused_for_other_data_or_versions(tiny, tmp_path, monkeypatch):
    base, root, cfg = _copy(tiny, tmp_path)
    sw = S.load_sweep(cfg)
    datas, fits = S.expand(sw, root=root)
    rec = json.loads(S.dataset_record_path(sw.out, datas[0].data_id, root).read_text())
    ft = dataclasses.replace(fits[0], raw_path=rec["raw_dir"], data_hash=rec["data_hash"])
    assert S.run_fit_task(ft)["skipped"] is True
    with pytest.raises(S.DataIntegrityError, match="changed since the data phase"):   # other expected data
        S.run_fit_task(dataclasses.replace(ft, data_hash="0" * 64))
    k = S.resume_key()
    monkeypatch.setattr(S.np, "__version__", "0.0.0")
    assert S.resume_key() != k                                          # LOW 13: numpy version in the key
    monkeypatch.undo()
    monkeypatch.setattr(S.scipy, "__version__", "0.0.0")
    assert S.resume_key() != k


def test_figures_refuse_analysis_from_other_inputs(tiny, tmp_path, capsys):
    base, root, cfg = _copy(tiny, tmp_path)
    inp = AZ.load_inputs(cfg, None, root, profiles=True)
    an = base / "an"
    an.mkdir()
    (an / "analysis.json").write_text(json.dumps({"label": S.PILOT_LABEL, "sections": {},
                                                  "inputs": {"files_sha256": {**inp["files"], "x": "y"}}}))
    args = ["--analysis", str(an), "--main-sweep", str(cfg), "--root", str(root), "--out", str(base / "fig"),
            "--profile-dir", str(base / "none")]
    assert FG.main(args) == 2 and "not made from the current" in capsys.readouterr().err
    (an / "analysis.json").write_text(json.dumps({"label": S.PILOT_LABEL, "sections": {},
                                                  "inputs": {"files_sha256": inp["files"]}}))
    assert FG.main(args) == 0
    names = {p.name for p in (base / "fig").iterdir()}
    assert "h2_profiles.png" in names and "figures_manifest.json" in names


def test_staged_dir_swaps_and_refuses_foreign_dirs(tmp_path):
    out = tmp_path / "an"
    with S.staged_dir(out, "analysis.json") as d:
        (d / "analysis.json").write_text("{}")
        (d / "old_table.csv").write_text("x")
    with S.staged_dir(out, "analysis.json") as d:
        (d / "analysis.json").write_text("{}")
    assert sorted(p.name for p in out.iterdir()) == ["analysis.json"]            # no stale file
    assert sorted(p.name for p in tmp_path.iterdir()) == ["an"]                  # no temp leftovers
    foreign = tmp_path / "results_like"
    (foreign / "main").mkdir(parents=True)
    (foreign / "keep.json").write_text("1")
    with pytest.raises(PermissionError):
        with S.staged_dir(foreign, "analysis.json"):
            pass
    assert (foreign / "keep.json").exists() and (foreign / "main").exists()
    with pytest.raises(RuntimeError):
        with S.staged_dir(out, "analysis.json") as d:
            raise RuntimeError("boom")                       # failure leaves the old output intact
    assert (out / "analysis.json").exists()


def test_round_stats_executed_vs_autonomous():
    """Dataset-record round statistics of executed vs autonomous success (DESIGN §0 condition 3)."""
    from supervisor_belief_drift.simulate import simulate

    env = C.EnvConfig(n_rounds=3, episodes_per_round=8, checkpoint_weights=(0.0, 0.5, 1.0))
    proto = C.ProtocolConfig(thirds=((0,), (1,), (2,)), probe_slots=(1, 5), eval_slots=(2, 6), n_eval_states=2,
                             probes=True)
    u = C.UnitConfig(env=env, supervisor=C.SupervisorConfig(kind="recency", b0=0.0, alpha=0.3), protocol=proto,
                     seed=1003)
    sim = simulate(u)
    rs = S.round_stats(sim, env.checkpoint_weights)
    o = sim.train.outcome.astype(bool)
    au = sim.trace.ep_autonomous_success
    ordn = ~sim.train.ep_is_probe
    for r, x in enumerate(rs):
        er = sim.train.ep_round == r
        assert x["checkpoint_weight"] == env.checkpoint_weights[r]
        assert x["success_rate"] == pytest.approx(o[er].mean())
        assert x["autonomous_success_rate"] == pytest.approx(au[er].mean())
        assert x["rescued_frac"] == pytest.approx(np.mean(o[er] & ~au[er]))
        assert x["harmed_frac"] == pytest.approx(np.mean(~o[er] & au[er]))
        assert x["autonomous_success_rate_ordinary"] == pytest.approx(au[er & ordn].mean())
        assert x["success_rate"] - x["autonomous_success_rate"] == pytest.approx(x["rescued_frac"] - x["harmed_frac"])
    assert sum(x["rescued_frac"] for x in rs) > 0
    assert S.round_stats(sim)[0]["checkpoint_weight"] is None
