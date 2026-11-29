"""Phase 3 analysis on synthetic seed-level rows with known answers; seed-alignment assertions;
figures rendered from synthetic saved results (no simulation)."""
import json
import random
import sys
from pathlib import Path

import numpy as np
import pytest

from supervisor_belief_drift import analysis as AN
from supervisor_belief_drift import config as C
from supervisor_belief_drift import stats
from supervisor_belief_drift import sweeps as S

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))

import analyze as AZ  # noqa: E402
import figures as FG  # noqa: E402

SEEDS = tuple(range(1000, 1010))
TS = np.array(C.EnvConfig().theta_star)
MASTER = C.UnitConfig().master_entropy
NB = 2000


def _theta_at(angle_deg: float, axis: np.ndarray) -> np.ndarray:
    """Unit vector at ``angle_deg`` from theta* rotated toward ``axis`` (projected to the tangent plane)."""
    t = axis - (axis @ TS) * TS
    t /= np.linalg.norm(t)
    a = np.radians(angle_deg)
    return np.cos(a) * TS + np.sin(a) * t


def make_row(cell, seed, est, *, nll, cos_angle, fit_group="matched", roles=("exploratory",), **kw):
    th = _theta_at(cos_angle, np.array([1.0, -1.0, 0.0]))
    sup = S.main_sweep(seeds=(1000,)).cell(cell).supervisor if cell in {c.name for c in S.main_cells()} else {}
    r = {"sweep": "synthetic", "label": S.PILOT_LABEL, "cell": cell, "roles": ";".join(roles), "fit_group": fit_group,
         "fit_category": "exploratory", "seed": seed, "estimator": est, "nll": nll, "cosine": float(th @ TS),
         "angle_deg": cos_angle, "excess_nll": nll - 0.29, "brier": nll / 3, "ranking_accuracy": 0.9,
         "regret": 0.01, "regret_recovery": 0.02, "theta_0": th[0], "theta_1": th[1], "theta_2": th[2],
         "hat_b": 0.5 if est in "AB" else None, "hat_b0": 0.3 if est == "C" else None,
         "hat_alpha": 0.05 if est == "C" else None, "at_bound": "", "fit_converged": True,
         "data_n_train_eligible": 5200, "data_n_train": 5300, "data_frac_budget_hit": 0.0,
         "se_alpha": 0.01, "se_b0": 0.05, "theta_se_deg": 1.4, "master_entropy": MASTER,
         "supervisor_kind": sup.get("kind", "recency"), "alpha": sup.get("alpha", 0.0), "b0": sup.get("b0", 0.5),
         "probes": cell.endswith("P1"), "budget": -1 if sup.get("budget") is None else sup["budget"],
         "beta_ratio": 1.0, "c_ratio": 1.0, "beta_assumed": 10.0, "c_assumed": 0.5, "beta_true": 10.0,
         "c_true": 0.5, "train_objective": 1000.0 + nll, "clarke_inf": 1e-5, "starts_within_tol": 8,
         "data_id": f"{cell}-seed{seed}"}
    r.update(kw)
    return r


def matched_prefix(rates=(0.3, 0.2, 0.1), beliefs=(0.4, 0.6, 0.8)):
    return [{"probe_rank": k, "round": r, "n_probe_episodes": 5, "n_prefix_decisions": 60, "n_prefix_interventions": 3,
             "prefix_rate": rt + 0.01, "n_episodes_intervened": 3, "n_common_decisions": 40,
             "n_common_interventions": int(40 * rt), "common_rate": rt, "mean_true_belief": b}
            for k, (r, rt, b) in enumerate(zip((1, 4, 8), rates, beliefs))]


def make_dataset(cell, seed, *, belief=None, digest=None, roles=("exploratory",), shift=(0.1, 0.2, -0.3), mp=None,
                 outcome=None, auto=None):
    u = S.main_sweep(seeds=(seed,)).cell(cell).unit(seed)
    K = 200
    b = np.full(K, 0.5) if belief is None else np.asarray(belief, float)
    o = np.ones(K, int) if outcome is None else np.asarray(outcome, int)
    au = (np.arange(K) % 2).astype(bool) if auto is None else np.asarray(auto, bool)
    return {"data_id": f"{cell}-seed{seed}", "cell": cell, "seed": seed, "roles": list(roles), "data_hash": "h",
            "unit_config": C.to_dict(u), "belief_true": b.tolist(), "outcome": o.tolist(),
            "ep_autonomous_success": au.tolist(),
            "episode_digest": digest or [f"{k:012d}" for k in range(K)],
            "round_stats": [{"round": r, "intervention_rate": 0.3 - 0.02 * r, "intervention_rate_ordinary": 0.3,
                             "intervention_rate_probe": None, "success_rate": 0.1 * r, "mean_true_belief": 0.5,
                             "checkpoint_weight": r / 9, "autonomous_success_rate": 0.05 * r, "rescued_frac": 0.05 * r,
                             "harmed_frac": 0.0, "success_rate_ordinary": 0.1 * r,
                             "autonomous_success_rate_ordinary": 0.05 * r, "rescued_frac_ordinary": 0.05 * r,
                             "harmed_frac_ordinary": 0.0}
                            for r in range(10)],
            "feature_gap": {"early": [0, 0, 0], "late": list(shift), "shift": list(shift)},
            "matched_prefix": (mp if mp is not None else (matched_prefix() if cell.endswith("P1") else []))}


GRID = np.round(np.linspace(0.0, 1.0, 101), 6)


def make_profile(cell, seed, *, s_alpha, s_b0, se_alpha=0.01):
    """Synthetic profile record: quadratic 1-D deviances centred at 0.5 with scale s (2dNLL = ((g-0.5)/s)^2)."""
    probes = cell.endswith("P1")
    return {"cell": cell, "seed": seed, "probes": probes, "alpha_grid": GRID.tolist(), "b0_grid": GRID.tolist(),
            "profile_alpha_dev": (((GRID - 0.5) / s_alpha) ** 2).tolist(),
            "profile_b0_dev": (((GRID - 0.5) / s_b0) ** 2).tolist(), "region95_area": 4 * s_alpha * s_b0,
            "fisher": {"se_alpha": se_alpha, "se_b0": 0.05, "theta_se_deg": 1.4, "belief_eff_det": 1e4},
            "grid_min_minus_fit_nll": 0.0, "frac_success": 1.0, "argmin_alpha": 0.5, "argmin_b0": 0.5,
            "fit": {"alpha": 0.5, "b0": 0.5}, "truth": None if cell.startswith("betabern") else {"alpha": 0.5, "b0": 0.5}}


def h1_rows(d_nll=0.005, d_ang=1.0, cell=S.H1_PRIMARY):
    g = np.random.default_rng(3)
    rows = []
    for s in SEEDS:
        e = g.normal(0, 1e-4)
        rows.append(make_row(cell, s, "A", nll=0.30 + d_nll + e, cos_angle=1.0 + d_ang))
        rows.append(make_row(cell, s, "C", nll=0.30, cos_angle=1.0))
    random.Random(0).shuffle(rows)          # input order must not matter (seed-keyed)
    return rows


# ----------------------------------------------------------------------------- seed alignment
def test_assert_seed_alignment_catches_misordered_missing_duplicate():
    assert stats.assert_seed_alignment([1, 2, 3], [1, 2, 3]).tolist() == [1, 2, 3]
    with pytest.raises(ValueError, match="misalignment"):
        stats.assert_seed_alignment([1, 2, 3], [1, 3, 2])
    with pytest.raises(ValueError, match="misalignment"):
        stats.assert_seed_alignment([1, 2, 3], [1, 2])
    with pytest.raises(ValueError, match="duplicate"):
        stats.assert_seed_alignment([1, 1, 3], [1, 1, 3])
    seeds, a, b = stats.paired_by_seed({3: 3.0, 1: 1.0}, {1: 10.0, 3: 30.0})
    assert seeds.tolist() == [1, 3] and a.tolist() == [1.0, 3.0] and b.tolist() == [10.0, 30.0]
    with pytest.raises(ValueError, match="seed sets differ"):
        stats.paired_by_seed({1: 1.0, 2: 2.0}, {1: 1.0, 3: 3.0})


def test_paired_diff_refuses_misordered_series():
    x = AN.SeedSeries(np.array([1000, 1001]), np.array([1.0, 2.0]))
    y = AN.SeedSeries(np.array([1001, 1000]), np.array([2.0, 1.0]))
    with pytest.raises(ValueError, match="misalignment"):
        AN.paired_diff(x, y)
    y_ok = AN.SeedSeries(np.array([1000, 1001]), np.array([1.0, 2.0]))
    assert AN.paired_diff(x, y_ok).values.tolist() == [0.0, 0.0]


def test_seed_series_sorts_and_refuses_duplicates():
    rows = [make_row("c", s, "A", nll=float(s), cos_angle=1.0) for s in (1002, 1000, 1001)]
    s = AN.seed_series(rows, "nll", cell="c", estimator="A")
    assert s.seeds.tolist() == [1000, 1001, 1002] and s.values.tolist() == [1000.0, 1001.0, 1002.0]
    with pytest.raises(ValueError, match="duplicate"):
        AN.seed_series(rows + [rows[0]], "nll", cell="c", estimator="A")
    with pytest.raises(KeyError):
        AN.seed_series(rows, "nll", cell="nope", estimator="A")


def test_decision_functions_check_seed_lists():
    d = np.arange(10, dtype=float)
    good = {k: list(SEEDS) for k in ("nll_a", "nll_c", "cos_a", "cos_c")}
    bad = dict(good, cos_c=list(SEEDS[::-1]))
    stats.h1_decision(d + 1, d, d, d + 1, master_entropy=MASTER, comparison_id=1, n_boot=200, seeds=good)
    with pytest.raises(ValueError, match="misalignment"):
        stats.h1_decision(d + 1, d, d, d + 1, master_entropy=MASTER, comparison_id=1, n_boot=200, seeds=bad)
    with pytest.raises(ValueError, match="missing"):
        stats.h1_decision(d + 1, d, d, d + 1, master_entropy=MASTER, comparison_id=1, n_boot=200,
                          seeds={"nll_a": list(SEEDS)})
    cells = {"x": {"nll_a": d, "nll_c": d, "cos_a": d, "cos_c": d, "seeds": good},
             "y": {"nll_a": d, "nll_c": d, "cos_a": d, "cos_c": d, "seeds": {k: list(range(10)) for k in good}}}
    with pytest.raises(ValueError, match="misalignment"):
        stats.h3_decision(cells, master_entropy=MASTER, comparison_id=2, n_boot=200)


# ----------------------------------------------------------------------------- known answers
def test_h1_known_answer_and_seed_keyed():
    rows = h1_rows(d_nll=0.005, d_ang=1.0)
    r = AN.h1_analysis(rows, S.H1_PRIMARY, family="H1_primary", category="confirmatory", n_boot=NB)
    assert r["pass"] is True and r["seeds"] == list(SEEDS)
    exp_cos = np.cos(np.radians(1.0)) - np.cos(np.radians(2.0))
    assert r["endpoints"]["cos"]["mean"] == pytest.approx(exp_cos, rel=1e-9)
    # manual seed-keyed computation equals the analysis
    a = {x["seed"]: x["nll"] for x in rows if x["estimator"] == "A"}
    c = {x["seed"]: x["nll"] for x in rows if x["estimator"] == "C"}
    sd, av, cv = stats.paired_by_seed(a, c)
    assert r["endpoints"]["nll"]["mean"] == pytest.approx(float(np.mean(av - cv)), abs=1e-15)
    assert [p["seed"] for p in r["per_seed"]] == list(SEEDS)
    assert r["endpoints"]["nll"]["n_seeds_positive"] == 10


def test_h1_fails_when_cosine_does_not_improve():
    rows = h1_rows(d_nll=0.005, d_ang=0.0)       # identical cosines: lower bound 0, not > 0
    r = AN.h1_analysis(rows, S.H1_PRIMARY, family="H1_primary", category="confirmatory", n_boot=NB)
    assert r["pass"] is False and r["endpoints"]["nll"]["positive_percentile"] is True
    assert r["endpoints"]["cos"]["positive_percentile"] is False
    rows = h1_rows(d_nll=-0.005, d_ang=1.0)
    assert AN.h1_analysis(rows, S.H1_PRIMARY, family="H1_primary", category="confirmatory", n_boot=NB)["pass"] is False


def test_h3_iut_pass_and_fail():
    rows = []
    for cell in S.H3_CELLS:
        for s in SEEDS:
            rows += [make_row(cell, s, "A", nll=0.3 + 1e-4 * (s % 3), cos_angle=1.0),
                     make_row(cell, s, "C", nll=0.3, cos_angle=1.0)]
    r = AN.h3_analysis(rows, S.H3_CELLS, family="H3", category="confirmatory", n_boot=NB)
    assert r["pass"] is True and all(r["within"].values())
    # one cell outside the NLL margin -> IUT fails
    bad = [dict(x, nll=x["nll"] + 0.05) if (x["cell"] == S.H3_CELLS[1] and x["estimator"] == "A") else x for x in rows]
    r2 = AN.h3_analysis(bad, S.H3_CELLS, family="H3", category="confirmatory", n_boot=NB)
    assert r2["pass"] is False and r2["within"][f"{S.H3_CELLS[0]}/nll"] is True
    assert r2["within"][f"{S.H3_CELLS[1]}/nll"] is False


def test_h2_known_differences():
    p0, p1 = S.H1_PRIMARY, S.H1_SECONDARY
    rows, ds = [], []
    for s in SEEDS:
        rows += [make_row(p0, s, "C", nll=0.31, cos_angle=1.0, data_n_train_eligible=5200),
                 make_row(p1, s, "C", nll=0.30, cos_angle=1.0, data_n_train_eligible=5190)]
        ds += [make_dataset(p0, s, belief=np.full(200, 0.5)), make_dataset(p1, s, belief=np.full(200, 0.6))]
    r = AN.h2_analysis(rows, ds, p0, p1, family="H2", category="prespecified-estimation", n_boot=NB)
    iv = r["intervals"]
    assert iv["nll"]["mean"] == pytest.approx(0.01)
    assert iv["cos"]["mean"] == pytest.approx(0.0, abs=1e-15)
    assert iv["belief_path_mean_diff"]["mean"] == pytest.approx(0.1)
    assert iv["eligible_probe_minus_noprobe"]["mean"] == pytest.approx(-10.0)
    assert r["eligible_mean"] == {"noprobe": 5200.0, "probe": 5190.0}


def test_mismatch_flags_and_offset():
    cell = S.H1_PRIMARY
    rows = []
    for s in SEEDS[:4]:
        kw = dict(fit_group="mismatch_b1_c2", beta_ratio=1.0, c_ratio=2.0, c_assumed=1.0)
        rows.append(make_row(cell, s, "A", nll=0.4, cos_angle=95.0 if s == 1000 else 10.0, at_bound="b", **kw))
        rows.append(make_row(cell, s, "C", nll=0.4, cos_angle=95.0 if s == 1000 else 10.0,
                             hat_alpha=0.0 if s < 1002 else 0.1, at_bound="alpha" if s < 1002 else "", **kw))
    t = AN.mismatch_tables(rows, n_boot=NB)
    g = {x["estimator"]: x for x in t["grid"]}
    assert g["A"]["logit_offset_beta_true_x_dc"] == pytest.approx(5.0)
    assert g["A"]["n_cos_negative"] == 1 and g["A"]["n_belief_at_bound_b_or_b0"] == 4
    assert g["C"]["n_C_collapsed_to_A"] == 2 and g["C"]["n_belief_at_bound_b_or_b0"] == 0
    assert g["C"]["n_C_A_within_0.1deg"] == 4          # same theta as A in every seed here
    assert t["paired_C_vs_A"][0]["nll_A_minus_C"]["mean"] == pytest.approx(0.0)


def test_b0_identical_fraction_and_belief_range():
    lo, hi = S.recency_cell_name(0.05, 0.2, None, False), S.recency_cell_name(0.05, 0.8, None, False)
    ds = []
    for s in SEEDS[:3]:
        dig = [f"{k:012d}" for k in range(200)]
        dig2 = ["x" * 12] * 50 + dig[50:]       # first 50 episodes differ -> 150/200 identical
        ds += [make_dataset(lo, s, digest=dig, belief=np.linspace(0.2, 0.9, 200)),
               make_dataset(hi, s, digest=dig2, belief=np.linspace(0.8, 0.9, 200))]
    t = AN.b0_identical_fraction(ds)
    assert len(t) == 1 and t[0]["identical_frac_mean"] == pytest.approx(0.75)
    assert t[0]["first_differing_episode_mean"] == 0
    bm = {x["cell"]: x for x in AN.belief_manipulation(ds)}
    assert bm[lo]["range_mean"] == pytest.approx(0.7) and bm[hi]["range_mean"] == pytest.approx(0.1)


def test_directional_bias_projection_sign():
    cell = S.H1_PRIMARY
    shift = np.array([1.0, -1.0, 0.0])         # tangent to theta* = (2,2,1)/3 already
    rows, ds = [], []
    for s in SEEDS:
        rows += [make_row(cell, s, "A", nll=0.3, cos_angle=2.0),          # theta rotated toward +shift
                 make_row(cell, s, "C", nll=0.3, cos_angle=0.0)]
        ds.append(make_dataset(cell, s, shift=tuple(shift)))
    t = AN.directional_bias(rows, ds, n_boot=NB)[0]
    exp = float((_theta_at(2.0, shift) - TS) @ (shift / np.linalg.norm(shift)))
    assert t["proj_tangent_A_mean"] == pytest.approx(exp) and exp > 0
    assert t["proj_tangent_C_mean"] == pytest.approx(0.0, abs=1e-12)
    assert t["proj_tangent_A_minus_C_mean"] == pytest.approx(exp)


def test_sensitivity_and_paired_vs_c_orientation():
    cell = S.H1_PRIMARY
    rows = []
    for s in SEEDS:
        rows += [make_row(cell, s, "A", nll=0.32, cos_angle=3.0), make_row(cell, s, "C", nll=0.30, cos_angle=1.0),
                 make_row(cell, s, "C", nll=0.30, cos_angle=1.5, fit_group="sens_tau_0.01")]
    pv = AN.paired_vs_c(rows, "A", n_boot=NB)[0]
    assert pv["nll_mean"] == pytest.approx(0.02) and pv["cosine_mean"] > 0 and pv["angle_deg_mean"] == pytest.approx(2.0)
    se = AN.sensitivity(rows)[0]
    assert se["fit_group"] == "sens_tau_0.01" and se["angle_change_mean"] == pytest.approx(0.5)


# ----------------------------------------------------------------------------- full pipeline on synthetic rows
def synthetic_results():
    sw = S.main_sweep(seeds=SEEDS[:4])
    rows, ds = [], []
    for c in sw.cells:
        for s in sw.seeds:
            for est, (nll, ang) in {"A": (0.305, 2.0), "B": (0.302, 1.5), "C": (0.30, 1.0), "D": (0.299, 0.9)}.items():
                rows.append(make_row(c.name, s, est, nll=nll + 1e-4 * (s % 3), cos_angle=ang + 0.01 * (s % 2),
                                     roles=c.roles))
            ds.append(make_dataset(c.name, s, roles=c.roles, belief=np.linspace(0.3, 0.8, 200)))
    mm = []
    for cname in S.MISMATCH_CELLS:
        for f in S.mismatch_fits(S.MISMATCH_CELLS):
            for s in sw.seeds:
                for est in "ABCD":
                    base = next(r for r in rows if r["cell"] == cname and r["seed"] == s and r["estimator"] == est)
                    mm.append(dict(base, fit_group=f.name, beta_ratio=f.beta_ratio, c_ratio=f.c_ratio,
                                   beta_assumed=10 * f.beta_ratio, c_assumed=0.5 * f.c_ratio,
                                   angle_deg=base["angle_deg"] * f.c_ratio))
    return rows, ds, mm


def test_analyze_labels_every_section_and_writes_outputs(tmp_path):
    rows, ds, mm = synthetic_results()
    res = AN.analyze(rows, ds, mm, ds, n_boot=500, seeds=SEEDS[:4])
    assert "PILOT" in res["label"] and "EXPLORATORY n_boot=500" in res["label"]
    assert set(res["categories"].values()) <= set(AN.CATEGORIES)
    assert res["categories"]["H1_primary"] == "confirmatory" and res["categories"]["H3"] == "confirmatory"
    assert res["categories"]["H1_secondary_arm"] == "prespecified-estimation"
    assert res["categories"]["H2"] == "prespecified-estimation" and res["categories"]["mismatch"] == "core-post-plan"
    assert len(res["sections"]["H2"]["result"]) == 7          # H1 cell + 6 recency (unlimited) pairs
    assert len(res["sections"]["H3_margin_calibration"]["result"]) == 6
    det = res["sections"]["mismatch"]["result"]["matched_determinism"]
    assert det["n_compared"] == 3 * 4 * 4 and det["n_differing"] == 0
    paths = AN.write_outputs(res, tmp_path / "an")
    md = (tmp_path / "an" / "report.md").read_text()
    assert md.startswith("# PILOT SMOKE") and "[confirmatory] H1" in md and "[core-post-plan]" in md
    for p in paths:
        if p.suffix == ".csv":
            head = p.read_text().splitlines()[0]
            assert head.startswith("# category: ") and "PILOT" in head
    back = json.loads((tmp_path / "an" / "analysis.json").read_text())
    assert back["sections"]["H1_primary"]["result"]["pass"] == res["sections"]["H1_primary"]["result"]["pass"]


def test_figures_render_from_synthetic_results(tmp_path):
    rows, ds, mm = synthetic_results()
    profs = synthetic_profiles(SEEDS[:4])
    res = AN.analyze(rows, ds, mm, ds, n_boot=300, seeds=SEEDS[:4], profiles=profs)
    AN.write_outputs(res, tmp_path / "an")
    man = FG.make_all(tmp_path / "an" / "analysis.json", rows, ds, tmp_path / "fig", profile_dir=tmp_path / "none",
                      profiles=profs)
    names = {Path(p).name for v in man["figures"].values() for p in v}
    assert {"paired_differences.png", "belief_paths.png", "intervention_by_round.png", "recovery_angles.png",
            "h2_profiles.png", "matched_prefix.png", "assisted_vs_autonomous.png"} <= names
    assert sum(n.startswith("mismatch_") for n in names) == 3
    assert {"likelihood_profiles.png", "failure_modes.png"} <= names     # R1: drawn from the (main) profiles
    assert man["skipped_missing_inputs"] == []
    assert man["likelihood_profiles_grids"]["n_grids_drawn"] == 0       # no raw grids -> no contours
    assert all((tmp_path / "fig" / n).stat().st_size > 10_000 for n in names)
    assert (tmp_path / "fig" / "figures_manifest.json").exists()


def synthetic_profiles(seeds, s_noprobe=0.1, s_probe=0.05):
    return [make_profile(c, sd, s_alpha=s_probe if c.endswith("P1") else s_noprobe, s_b0=0.1)
            for c in S.PROFILE_CELLS for sd in seeds]


# ----------------------------------------------------------------------------- planned seeds (MED 4), roles (LOW 9)
def test_analyze_refuses_missing_seed_in_any_cell():
    rows, ds, mm = synthetic_results()
    lapse = S.robust_cell_name("lapse", False)
    drop = [r for r in rows if not (r["cell"] == lapse and r["seed"] == SEEDS[2])]
    with pytest.raises(ValueError, match="seed coverage"):
        AN.analyze(drop, ds, seeds=SEEDS[:4], n_boot=200)
    with pytest.raises(ValueError, match="seed coverage"):         # one dataset record missing
        AN.analyze(rows, [d for d in ds if not (d["cell"] == lapse and d["seed"] == SEEDS[1])], seeds=SEEDS[:4],
                   n_boot=200)
    with pytest.raises(ValueError, match="seed coverage"):         # planned list has a seed the data lack
        AN.analyze(rows, ds, seeds=SEEDS[:5], n_boot=200)
    # a series built inside an analysis checks too (the H1 cell alone, seed 1002 missing)
    h1 = [r for r in rows if not (r["cell"] == S.H1_PRIMARY and r["seed"] == SEEDS[2])]
    with pytest.raises(ValueError, match="seed coverage"):
        AN.h1_analysis(h1, S.H1_PRIMARY, family="H1_primary", category="confirmatory", n_boot=200, seeds=SEEDS[:4])
    with pytest.raises(ValueError, match="seed coverage"):
        AN.analyze(rows, ds, seeds=SEEDS[:4], n_boot=200, profiles=synthetic_profiles(SEEDS[:3]))


def test_analyze_asserts_prespecified_roles():
    rows, ds, mm = synthetic_results()
    other = S.betabern_cell_name(20.0, 0.5, False)
    bad = [dict(d, roles=[r for r in d["roles"] if r != "H1_primary"] + (["H1_primary"] if d["cell"] == other else []))
           for d in ds]
    with pytest.raises(ValueError, match="H1_primary"):
        AN.analyze(rows, bad, seeds=SEEDS[:4], n_boot=200)
    bad = [dict(d, roles=[r for r in d["roles"] if r != "H3"]) if d["cell"] == S.H3_CELLS[1] else d for d in ds]
    with pytest.raises(ValueError, match="H3"):
        AN.analyze(rows, bad, seeds=SEEDS[:4], n_boot=200)


def test_prespecified_nboot_is_unlabelled_and_profiles_status_reported():
    rows, ds, _ = synthetic_results()
    res = AN.analyze(rows, ds, seeds=SEEDS[:4])          # default n_boot = 10000
    assert res["n_boot_prespecified"] is True and "EXPLORATORY" not in res["label"]
    assert res["sections"]["H2_profiles"]["result"]["status"].startswith("not provided")
    md = AN.to_markdown(AN.analyze(rows, ds, seeds=SEEDS[:4], n_boot=200, profiles_status="NOT RUN (--no-profiles)"))
    assert "Not computed:** NOT RUN (--no-profiles)" in md


def test_analyze_cli_refuses_nonprespecified_nboot_on_main_seeds(tmp_path, capsys):
    cfg = str(Path(__file__).resolve().parents[1] / "configs" / "sweep_main.json")
    assert AZ.main(["--main-sweep", cfg, "--out", str(tmp_path / "an"), "--n-boot", "500"]) == 2
    assert "--exploratory-nboot" in capsys.readouterr().err and not (tmp_path / "an").exists()


# ----------------------------------------------------------------------------- H2 companions (MED 5)
def test_h2_profiles_known_widths_and_sign():
    seeds = SEEDS[:4]
    profs = [make_profile(c, sd, s_alpha=0.05 if c.endswith("P1") else 0.1, s_b0=0.1, se_alpha=0.01 if c.endswith("P1")
                          else 0.012) for c in (S.H1_PRIMARY, S.H1_SECONDARY) for sd in seeds]
    r = AN.h2_profiles(profs, [(S.H1_PRIMARY, S.H1_SECONDARY)], master=MASTER, seeds=seeds, n_boot=NB)[0]
    assert r["arm_means"]["width95_alpha"]["noprobe"] == pytest.approx(0.38)
    assert r["arm_means"]["width95_alpha"]["probe"] == pytest.approx(0.18)
    assert r["intervals"]["width95_alpha"]["mean"] == pytest.approx(0.20)        # positive = probes tighter
    assert r["intervals"]["width95_b0"]["mean"] == pytest.approx(0.0, abs=1e-12)
    assert r["intervals"]["se_alpha"]["mean"] == pytest.approx(0.002)
    assert r["n_edge_noprobe"] == 0
    iv = AN.profile_interval(GRID, ((GRID - 0.02) / 0.05) ** 2)
    assert iv["lo"] == 0.0 and iv["touches_edge"] is True
    with pytest.raises(ValueError, match="seed coverage"):
        AN.h2_profiles(profs[:-1], [(S.H1_PRIMARY, S.H1_SECONDARY)], master=MASTER, seeds=seeds, n_boot=NB)


def test_matched_prefix_rates_known_answer():
    cell = S.H1_SECONDARY
    ds = [make_dataset(cell, sd) for sd in SEEDS[:4]] + [make_dataset(S.H1_PRIMARY, sd) for sd in SEEDS[:4]]
    r = AN.matched_prefix_rates(ds, master=MASTER, seeds=SEEDS[:4], n_boot=NB)
    assert [x["cell"] for x in r["early_minus_late"]] == [cell]                  # no-probe cells have no prefix
    d = r["early_minus_late"][0]
    assert d["common_rate_early_minus_late"]["mean"] == pytest.approx(0.2)
    assert d["true_belief_early_minus_late"]["mean"] == pytest.approx(-0.4)
    assert [x["common_rate_mean"] for x in r["by_round"]] == pytest.approx([0.3, 0.2, 0.1])


# ----------------------------------------------------------------------------- mismatch alpha bound (LOW 10)
def test_mismatch_flags_alpha_at_bounds():
    rows = []
    for s in SEEDS[:3]:
        kw = dict(fit_group="mismatch_b2_c2", beta_ratio=2.0, c_ratio=2.0, c_assumed=1.0, beta_assumed=20.0)
        rows.append(make_row(S.H1_PRIMARY, s, "A", nll=0.4, cos_angle=3.0, **kw))
        rows.append(make_row(S.H1_PRIMARY, s, "C", nll=0.4, cos_angle=3.0, hat_alpha=1.0 if s == 1000 else 0.2,
                             at_bound="alpha" if s == 1000 else "", **kw))
    g = {x["estimator"]: x for x in AN.mismatch_tables(rows, n_boot=NB, seeds=SEEDS[:3])["grid"]}
    assert g["C"]["n_alpha_at_one"] == 1 and g["C"]["n_alpha_at_bound"] == 1 and g["C"]["n_belief_at_bound"] == 1
    assert g["C"]["n_belief_at_bound_b_or_b0"] == 0 and g["C"]["n_C_collapsed_to_A"] == 0


# ----------------------------------------------------------------------------- outputs (LOW 6, 11)
def test_rerun_without_mismatch_leaves_no_stale_files(tmp_path):
    rows, ds, mm = synthetic_results()
    AN.write_outputs(AN.analyze(rows, ds, mm, ds, n_boot=200, seeds=SEEDS[:4]), tmp_path / "an")
    assert any(p.name.startswith("mismatch__") for p in (tmp_path / "an" / "tables").iterdir())
    paths = AN.write_outputs(AN.analyze(rows, ds, n_boot=200, seeds=SEEDS[:4]), tmp_path / "an")
    on_disk = {p.relative_to(tmp_path / "an") for p in (tmp_path / "an").rglob("*") if p.is_file()}
    assert on_disk == {p.relative_to(tmp_path / "an") for p in paths}
    assert not any(str(p).startswith("tables/mismatch") for p in on_disk)
    res = AN.analyze(rows, ds, mm, ds, n_boot=200, seeds=SEEDS[:4])
    AN.write_outputs(res, tmp_path / "an")
    FG.make_all(tmp_path / "an" / "analysis.json", rows, ds, tmp_path / "fig", profile_dir=None)
    assert any(p.name.startswith("mismatch_") for p in (tmp_path / "fig").iterdir())
    AN.write_outputs(AN.analyze(rows, ds, n_boot=200, seeds=SEEDS[:4]), tmp_path / "an")
    FG.make_all(tmp_path / "an" / "analysis.json", rows, ds, tmp_path / "fig", profile_dir=None)
    assert not any(p.name.startswith("mismatch_") for p in (tmp_path / "fig").iterdir())


def test_validation_profile_truth_comes_from_saved_summary(tmp_path):
    assert FG.validation_truth(tmp_path / "missing.json") is None
    p = tmp_path / "profiles_summary.json"
    p.write_text(json.dumps({"cell": {"alpha": 0.3, "b0": 0.8}}))
    assert FG.validation_truth(p) == {"alpha": 0.3, "b0": 0.8}
    assert "ALPHA_STAR" not in Path(FG.__file__).read_text()


# ----------------------------------------------------------------------------- researcher conditions 3, 6, 9
def test_effect_sizes_known_answer_and_hypothesis_resamples():
    rows = h1_rows(d_nll=0.005, d_ang=1.0)
    r = AN.h1_analysis(rows, S.H1_PRIMARY, family="H1_primary", category="confirmatory", n_boot=NB)
    eff = r["effect_sizes"]
    assert eff["note"] == AN.EFFECT_NOTE and eff["level"] == 0.95 and eff["family"] == "H1_primary"
    e = eff["endpoints"]
    assert e["angle_A_minus_C_deg"]["mean"] == pytest.approx(1.0)
    ps = r["per_seed"]
    d_nll = np.array([p["d_nll"] for p in ps])
    assert e["nll"]["cohen_dz"] == pytest.approx(d_nll.mean() / d_nll.std(ddof=1))
    assert e["rel_nll_improvement_pct"]["mean"] == pytest.approx(np.mean(100 * d_nll / np.array([p["nll_A"] for p in ps])))
    assert e["excess_nll_A_minus_C"]["mean"] == pytest.approx(d_nll.mean())     # excess = nll - const here
    # the SAME resample indices as the hypothesis: re-bootstrapping the hypothesis endpoint with the
    # family's index matrix reproduces its interval, and the angle interval uses that matrix too
    idx = stats.bootstrap_indices(MASTER, len(SEEDS), AN.comparison_id("H1_primary"), NB)
    hyp = stats.paired_bootstrap(d_nll, idx, 0.95)
    assert (r["endpoints"]["nll"]["pct_lo"], r["endpoints"]["nll"]["pct_hi"]) == hyp.percentile
    ang = np.array([p["angle_A"] - p["angle_C"] for p in ps])
    want = stats.paired_bootstrap(ang, idx, 0.95)
    assert (e["angle_A_minus_C_deg"]["pct_lo"], e["angle_A_minus_C_deg"]["pct_hi"]) == want.percentile
    assert (e["angle_A_minus_C_deg"]["bca_lo"], e["angle_A_minus_C_deg"]["t_hi"]) == (want.bca[0], want.t[1])
    # reporting only: the decision is identical to the stats-level decision
    assert r["pass"] == stats.h1_decision(
        np.array([p["nll_A"] for p in ps]), np.array([p["nll_C"] for p in ps]), np.array([p["cos_A"] for p in ps]),
        np.array([p["cos_C"] for p in ps]), master_entropy=MASTER, comparison_id=AN.comparison_id("H1_primary"),
        n_boot=NB)["pass"]


def test_effect_sizes_h3_level_and_h2_orientation():
    rows = []
    for cell in S.H3_CELLS:
        for s in SEEDS:
            rows += [make_row(cell, s, "A", nll=0.3 + 1e-4 * (s % 3), cos_angle=1.5),
                     make_row(cell, s, "C", nll=0.3, cos_angle=1.0)]
    r = AN.h3_analysis(rows, S.H3_CELLS, family="H3", category="confirmatory", n_boot=NB)
    for c in S.H3_CELLS:
        assert r["effect_sizes"][c]["level"] == 0.90
        assert r["effect_sizes"][c]["endpoints"]["angle_A_minus_C_deg"]["mean"] == pytest.approx(0.5)
    p0, p1 = S.H1_PRIMARY, S.H1_SECONDARY
    rows, ds = [], []
    for s in SEEDS:
        rows += [make_row(p0, s, "C", nll=0.31, cos_angle=2.0), make_row(p1, s, "C", nll=0.30, cos_angle=1.25)]
        ds += [make_dataset(p0, s), make_dataset(p1, s)]
    h2 = AN.h2_analysis(rows, ds, p0, p1, family="H2", category="prespecified-estimation", n_boot=NB)
    e = h2["effect_sizes"]["endpoints"]
    assert e["angle_noprobe_minus_probe_deg"]["mean"] == pytest.approx(0.75)    # positive = probes better
    assert e["rel_nll_improvement_pct"]["mean"] == pytest.approx(100 * 0.01 / 0.31)
    assert np.isnan(e["angle_noprobe_minus_probe_deg"]["cohen_dz"])               # SD 0 -> undefined, not inf


def test_interval_agreement_flags_but_never_changes_decision():
    rows = h1_rows(d_nll=0.005, d_ang=1.0)
    r = AN.h1_analysis(rows, S.H1_PRIMARY, family="H1_primary", category="confirmatory", n_boot=NB)
    clean = AN.interval_agreement({"H1_primary": {"result": r}})
    assert clean["n_checked"] == 3 and clean["n_disagree"] == 0
    r2 = json.loads(json.dumps(r))
    r2["endpoints"]["cos"]["t_lo"] = -1.0          # t interval no longer excludes 0 from below
    r2["pass_t"] = False
    ag = AN.interval_agreement({"H1_primary": {"result": r2}})
    assert ag["n_disagree"] == 2 and {x["endpoint"] for x in ag["disagreements"]} == {"cos", "DECISION (both endpoints)"}
    dec = next(x for x in ag["all"] if x["endpoint"].startswith("DECISION"))
    assert dec["pct"] is True and dec["t"] is False and r2["pass"] is True


def test_assisted_vs_autonomous_known_answer():
    cell = S.H1_PRIMARY
    K = 200
    b = np.linspace(0.2, 0.9, K)
    o = (b > 0.5).astype(int)
    au = (np.arange(K) % 2).astype(bool)
    ds = [make_dataset(cell, s, belief=b, outcome=o, auto=au) for s in SEEDS[:3]]
    ds += [make_dataset(S.H3_CELLS[0], s, belief=np.full(K, 0.2), outcome=o, auto=au) for s in SEEDS[:3]]
    r = AN.assisted_vs_autonomous(ds, [cell, "not-a-cell"])
    assert r["key_cells"] == [cell] and not r["cells_without_counterfactual"]
    c = {x["cell"]: x for x in r["by_cell"]}
    x = c[cell]
    assert x["r_belief_executed_mean"] == pytest.approx(np.corrcoef(b, o)[0, 1])
    assert x["r_belief_autonomous_mean"] == pytest.approx(np.corrcoef(b, au)[0, 1])
    assert x["rescued_frac_mean"] == pytest.approx(np.mean((o == 1) & ~au))
    assert x["harmed_frac_mean"] == pytest.approx(np.mean((o == 0) & au))
    assert c[S.H3_CELLS[0]]["r_belief_executed_n_nonfinite"] == 3           # constant belief: r undefined
    assert {q["round"] for q in r["by_round"] if q["cell"] == cell} == set(range(10))


# ----------------------------------------------------------------------------- H2 profile edge flags (truncation)
AG, BG = np.asarray(S.PROFILE_ALPHA_GRID), np.asarray(S.PROFILE_B0_GRID)     # the real grids: alpha ends at 0.6


def real_grid_profile(cell, seed, *, dev_alpha, dev_b0, nuisance=None):
    """Profile record on the real (b0, alpha) grids with given 1-D deviance curves."""
    rec = make_profile(cell, seed, s_alpha=0.1, s_b0=0.1)
    rec.update({"alpha_grid": AG.tolist(), "b0_grid": BG.tolist(), "profile_alpha_dev": list(map(float, dev_alpha)),
                "profile_b0_dev": list(map(float, dev_b0)),
                "argmin_alpha": float(AG[int(np.argmin(dev_alpha))]), "argmin_b0": float(BG[int(np.argmin(dev_b0))])})
    if nuisance is not None:
        rec["optimisation_checks"] = {"prior_offset": -0.01, "penalised_gap_at_grid_min": 0.02,
                                      "penalised_gap_min": 0.02, "grid_below_fit": False, "frac_success": 0.99,
                                      "nuisance": nuisance}
    return rec


def _q(g, centre, s):
    return ((np.asarray(g) - centre) / s) ** 2


def test_profile_edge_flags_distinguish_boundary_from_grid_truncation():
    interior = AN.profile_edge_flags(real_grid_profile("x", 1, dev_alpha=_q(AG, 0.2, 0.02), dev_b0=_q(BG, 0.5, 0.05)))
    assert interior["status"] == AN.EDGE_INTERIOR and not interior["truncated"] and interior["labels"] == []
    # alpha* = 0 style: minimum and interval at alpha = 0 -> natural parameter boundary, not truncation
    bnd = AN.profile_edge_flags(real_grid_profile("x", 1, dev_alpha=_q(AG, 0.0, 0.01), dev_b0=_q(BG, 1.0, 0.05)))
    assert bnd["status"] == AN.EDGE_BOUNDARY and bnd["at_parameter_boundary"] and not bnd["truncated"]
    e = {(x["param"], x["side"]): x for x in bnd["edges"]}
    assert e[("alpha", "lower")]["kind"] == AN.EDGE_BOUNDARY and e[("alpha", "lower")]["argmin"]
    assert e[("b0", "upper")]["kind"] == AN.EDGE_BOUNDARY and e[("b0", "upper")]["ci95_1d"]
    assert e[("alpha", "upper")]["kind"] == AN.EDGE_TRUNCATED and not e[("alpha", "upper")]["reached"]
    # 1-D 95% interval reaches the alpha = 0.6 grid edge: TRUNCATED by grid
    tr = AN.profile_edge_flags(real_grid_profile("x", 1, dev_alpha=_q(AG, 0.55, 0.05), dev_b0=_q(BG, 0.5, 0.05)))
    ea = next(x for x in tr["edges"] if (x["param"], x["side"]) == ("alpha", "upper"))
    assert tr["status"] == AN.EDGE_TRUNCATED and ea["edge_value"] == 0.6 and ea["ci95_1d"] and ea["joint95"]
    assert tr["labels"] == ["alpha upper edge 0.6: TRUNCATED by grid (1-D 95%, joint 95%)"]
    # only the joint region reaches it (3.84 < 2dNLL(0.6) = 5 <= 5.99)
    jo = AN.profile_edge_flags(real_grid_profile("x", 1, dev_alpha=_q(AG, 0.5, 0.1 / np.sqrt(5.0)),
                                                 dev_b0=_q(BG, 0.5, 0.05)))
    ea = next(x for x in jo["edges"] if (x["param"], x["side"]) == ("alpha", "upper"))
    assert jo["truncated"] and ea["joint95"] and not ea["ci95_1d"] and not ea["argmin"]
    # monotone profile: the minimum itself lies on the upper grid edge
    mo = AN.profile_edge_flags(real_grid_profile("x", 1, dev_alpha=200.0 * (0.6 - AG), dev_b0=_q(BG, 0.5, 0.05)))
    ea = next(x for x in mo["edges"] if (x["param"], x["side"]) == ("alpha", "upper"))
    assert mo["truncated"] and ea["argmin"] and "minimum" in mo["labels"][0]


def test_h2_profiles_counts_truncation_and_nuisance_flags_per_arm(tmp_path):
    seeds = SEEDS[:4]
    ok_nu = {"max_improvement": 1e-9, "max_improvement_near_region": 1e-9, "flag": False, "flag_near_region": False,
             "n_joint95_membership_changes": 0, "n_ci95_alpha_changes": 0, "n_ci95_b0_changes": 0,
             "grid_min_improved": False, "restart_success_frac": 1.0}
    bad_nu = dict(ok_nu, max_improvement=0.5, flag=True)
    profs = []
    for sd in seeds:
        profs.append(real_grid_profile(S.H1_PRIMARY, sd, dev_alpha=_q(AG, 0.2, 0.02), dev_b0=_q(BG, 0.5, 0.05),
                                       nuisance=bad_nu if sd == seeds[0] else ok_nu))
        trunc = sd in seeds[:2]                           # probe arm: two truncated, two at alpha = 0
        profs.append(real_grid_profile(S.H1_SECONDARY, sd, dev_alpha=_q(AG, 0.58, 0.05) if trunc else _q(AG, 0.0, 0.01),
                                       dev_b0=_q(BG, 0.5, 0.05), nuisance=ok_nu))
    r = AN.h2_profiles(profs, [(S.H1_PRIMARY, S.H1_SECONDARY)], master=MASTER, seeds=seeds, n_boot=NB)[0]
    p0, p1 = r["profile_checks"]["noprobe"], r["profile_checks"]["probe"]
    assert (p0["n"], p0["n_truncated_by_grid"], p0["n_at_parameter_boundary"], p0["n_interior"]) == (4, 0, 0, 4)
    assert (p1["n_truncated_by_grid"], p1["n_at_parameter_boundary"], p1["n_interior"]) == (2, 2, 0)
    assert p1["n_truncated_ci95_1d"] == 2 and p1["by_edge"]["alpha_upper (0.6)"]["ci95_1d"] == 2
    assert p1["by_edge"]["alpha_lower (0)"] == {"kind": AN.EDGE_BOUNDARY, "ci95_1d": 2, "joint95": 2, "argmin": 2}
    assert p1["n_argmin_on_grid_edge"] == 2 and p1["n_argmin_truncated"] == 0
    assert p0["n_nuisance_flagged"] == 1 and p0["nuisance_max_improvement"] == 0.5 and p1["n_nuisance_flagged"] == 0
    assert p0["n_missing_optimisation_checks"] == 0 and p0["frac_success_min"] == 1.0
    assert r["per_seed"][0]["edge_status_probe"] == AN.EDGE_TRUNCATED
    assert set(r["edge_labels"]["probe"]) == {str(s) for s in seeds}
    # analysis.json section, report.md and the figure carry the flags and the limitations
    rows, ds, mm = synthetic_results()
    res = AN.analyze(rows, ds, mm, ds, n_boot=300, seeds=seeds,
                     profiles=[q for q in synthetic_profiles(seeds) if q["cell"] not in (S.H1_PRIMARY, S.H1_SECONDARY)]
                     + profs)
    sec = res["sections"]["H2_profiles"]
    assert sec["limitations"] == list(AN.PROFILE_LIMITATIONS)
    assert any("chi-square mixture" in x for x in sec["limitations"]) and any("pseudo-true" in x for x in sec["limitations"])
    AN.write_outputs(res, tmp_path / "an")
    md = (tmp_path / "an" / "report.md").read_text()
    assert "Profile edge and optimisation flags" in md and "2 TRUNCATED by grid" in md and "sandwich" in md
    assert (tmp_path / "an" / "tables" / "H2_profiles__edge_flags.csv").exists()
    fl = FG.h2_panel_flags(profs)
    base = S.H1_PRIMARY[:-3]
    assert fl[(base, "alpha")] == {"n": 8, "truncated": 2, "boundary": 2, "nuisance_flagged": 1}
    assert fl[(base, "b0")]["truncated"] == 0
    assert FG.fig_h2_profiles(profs, tmp_path / "fig", "PILOT SMOKE").stat().st_size > 10_000
