"""Unit tests for helper functions of experiments/validate_inference.py and experiments/profiles.py
(no simulation, no main seeds)."""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))

import profiles as PR  # noqa: E402
import validate_inference as VI  # noqa: E402


def test_units_refuse_non_pilot_seeds():
    with pytest.raises(PermissionError):
        VI.recency_unit(0.05, 0.2, False, 0)
    with pytest.raises(PermissionError):
        PR.unit(19, True)
    u = VI.recency_unit(0.05, 0.2, True, 1000, budget=3)
    assert u.supervisor.alpha == 0.05 and u.supervisor.budget == 3 and u.protocol.probes


def test_task_lists_use_pilot_seeds_and_dedupe():
    seeds = (1000, 1001, 1002, 1003)
    rec = VI.recovery_tasks(seeds)
    assert len(rec) == 6 * 2 * 4 and {t[3] for t in rec} == set(seeds)
    ini = VI.init_tasks(seeds)
    assert {t[3] for t in ini} == set(seeds[:VI.N_INIT_SEEDS])
    allt = rec + VI.smoothing_tasks(seeds) + ini + VI.budget_tasks(seeds)
    uniq = list(dict.fromkeys(allt))
    assert len(uniq) == len(set(allt)) < len(allt)


def test_fisher_se_matches_inverse():
    H = np.array([[400.0, 10.0, 0.0, 0.0], [10.0, 900.0, 0.0, 0.0], [0.0, 0.0, 100.0, 30.0], [0.0, 0.0, 30.0, 2500.0]])
    out = VI.fisher_se({"matrix": H.tolist(), "names": ["theta_t1", "theta_t2", "b0", "alpha"]})
    Hi = np.linalg.inv(H)
    assert out["se_alpha"] == pytest.approx(np.sqrt(Hi[3, 3]))
    assert out["se_b0"] == pytest.approx(np.sqrt(Hi[2, 2]))
    assert out["theta_se_deg"] == pytest.approx(np.degrees(np.sqrt(Hi[0, 0] + Hi[1, 1])))
    bad = VI.fisher_se({"matrix": (-H).tolist(), "names": ["theta_t1", "theta_t2", "b0", "alpha"]})
    assert np.isnan(bad["se_alpha"])
    pr = PR.se_from_info(H, ["theta_t1", "theta_t2", "b0", "alpha"])
    assert pr["se_alpha"] == pytest.approx(out["se_alpha"])


def test_grid_summary_quadratic():
    """NLL = (b0-0.4)^2/(2 s_b^2) + (alpha-0.06)^2/(2 s_a^2): 95% profile interval = +/- 1.96 s."""
    sb, sa = 0.1, 0.02
    B, A = np.meshgrid(PR.B0_GRID, PR.ALPHA_GRID, indexing="ij")
    nll = (B - 0.4) ** 2 / (2 * sb ** 2) + (A - 0.06) ** 2 / (2 * sa ** 2)
    g = PR.grid_summary(nll)
    assert g["argmin_b0"] == pytest.approx(0.4) and g["argmin_alpha"] == pytest.approx(0.06)
    da = PR.ALPHA_GRID[1] - PR.ALPHA_GRID[0]
    db = PR.B0_GRID[1] - PR.B0_GRID[0]
    assert abs(g["ci95_alpha"]["hi"] - (0.06 + 1.96 * sa)) <= da
    assert abs(g["ci95_b0"]["lo"] - (0.4 - 1.96 * sb)) <= db
    assert not g["ci95_alpha"]["touches_grid_edge"]
    # ellipse area pi * sb * sa * chi2_2(0.95)
    assert g["region95_area"] == pytest.approx(np.pi * sb * sa * PR.CHI2_2, rel=0.15)


def _row(variant, seed, theta, obj, **kw):
    r = {"alpha_true": 0.05, "b0_true": 0.2, "probes": False, "budget": -1, "seed": seed, "estimator": "C",
         "variant": variant, "theta_0": theta[0], "theta_1": theta[1], "theta_2": theta[2],
         "train_objective_exact": obj, "cosine": 1.0, "nll": 0.3, "fit_converged": True,
         "hat_b": None, "hat_b0": 0.2, "hat_alpha": 0.05}
    r.update(kw)
    return r


def test_compare_pairs_and_change_flag():
    th = np.array([2.0, 2.0, 1.0]) / 3
    th2 = th + np.array([0.0, 0.0, 0.01])
    rows = [_row("hard16", 1000, th, 10.0), _row("hard64", 1000, th, 10.0 - 1e-8),
            _row("hard16", 1001, th, 10.0), _row("hard64", 1001, th2 / np.linalg.norm(th2), 9.0, hat_alpha=0.07)]
    pairs = VI.paired(rows, "hard16", "hard64")
    assert len(pairs) == 2
    cs = {b["seed"]: VI.compare(b, o) for b, o in pairs}
    assert not cs[1000]["changed"] and cs[1001]["changed"]
    assert cs[1001]["obj_change"] == pytest.approx(-1.0) and cs[1001]["d_hat_alpha"] == pytest.approx(0.02)
    st = VI.compare_stats(list(cs.values()))
    assert st["n_variant_lower"] == 1 and st["n_changed"] == 1
