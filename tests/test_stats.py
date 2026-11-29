import numpy as np
import pytest

from supervisor_belief_drift import stats
from supervisor_belief_drift.config import UnitConfig

MASTER = UnitConfig().master_entropy


def test_bootstrap_is_deterministic_and_keyed_by_comparison():
    a = stats.bootstrap_indices(MASTER, 20, 1, n_boot=500)
    assert a.shape == (500, 20) and a.min() >= 0 and a.max() < 20
    assert np.array_equal(a, stats.bootstrap_indices(MASTER, 20, 1, n_boot=500))
    assert not np.array_equal(a, stats.bootstrap_indices(MASTER, 20, 2, n_boot=500))
    d = np.random.default_rng(0).normal(size=20)
    r1, r2 = stats.paired_bootstrap(d, a), stats.paired_bootstrap(d, a)
    assert r1 == r2 and r1.mean == pytest.approx(d.mean())


def test_endpoints_share_resample_indices():
    g = np.random.default_rng(1)
    d1, d2 = g.normal(size=20), g.normal(size=20)
    res = stats.bootstrap_endpoints({"x": d1, "y": d2}, master_entropy=MASTER, comparison_id=7, level=0.95,
                                    n_boot=1000)
    idx = stats.bootstrap_indices(MASTER, 20, 7, n_boot=1000)
    assert res["x"] == stats.paired_bootstrap(d1, idx, 0.95)
    assert res["y"] == stats.paired_bootstrap(d2, idx, 0.95)
    with pytest.raises(ValueError):
        stats.bootstrap_endpoints({"x": d1, "y": d2[:-1]}, master_entropy=MASTER, comparison_id=7, level=0.95)


def test_coverage_sanity_on_known_mean():
    g = np.random.default_rng(2)
    reps, mu = 300, 0.3
    hit = {"percentile": 0, "bca": 0, "t": 0}
    for r in range(reps):
        d = g.normal(mu, 1.0, size=20)
        ci = stats.paired_bootstrap(d, stats.bootstrap_indices(MASTER, 20, 1000 + r, n_boot=2000), 0.95)
        for k in hit:
            lo, hi = getattr(ci, k)
            hit[k] += lo < mu < hi
    cov = {k: v / reps for k, v in hit.items()}
    # nominal 0.95; the percentile interval is known to undercover slightly at n = 20
    assert 0.88 <= cov["percentile"] <= 0.99, cov
    assert 0.88 <= cov["bca"] <= 0.99, cov
    assert 0.90 <= cov["t"] <= 0.99, cov


def test_degenerate_and_invalid_inputs():
    idx = stats.bootstrap_indices(MASTER, 5, 3, n_boot=100)
    ci = stats.paired_bootstrap(np.full(5, 0.25), idx)
    assert ci.percentile == ci.bca == ci.t == (0.25, 0.25)
    with pytest.raises(ValueError):
        stats.paired_bootstrap(np.array([0.1, np.nan, 0.2, 0.3, 0.4]), idx)
    with pytest.raises(ValueError):
        stats.paired_bootstrap(np.zeros(4), idx)


def _h1(dn, dc):
    nll_c = np.full(dn.size, 0.6)
    cos_a = np.full(dc.size, 0.99)
    return stats.h1_decision(nll_c + dn, nll_c, cos_a, cos_a + dc, master_entropy=MASTER, comparison_id=1,
                             n_boot=2000)


def test_h1_decision_logic():
    g = np.random.default_rng(3)
    pos = 0.01 + 0.002 * g.normal(size=20)
    res = _h1(pos, 0.001 + 0.0002 * g.normal(size=20))
    assert res["pass"] and res["endpoint_positive"] == {"nll": True, "cos": True}
    assert res["intervals"]["nll"]["mean"] == pytest.approx(pos.mean())
    # NLL gain alone does not pass
    res = _h1(pos, 0.0007 * g.normal(size=20))
    assert not res["pass"] and res["endpoint_positive"]["nll"]
    # strictness: a lower bound of exactly 0 fails
    res = _h1(pos, np.zeros(20))
    assert res["intervals"]["cos"]["percentile"][0] == 0.0 and not res["pass"]
    # sign convention: A better than C fails
    assert not _h1(-pos, np.full(20, 0.001))["pass"]


def _cell(dn, dc):
    base = np.full(dn.size, 0.5)
    return {"nll_a": base + dn, "nll_c": base, "cos_a": base, "cos_c": base + dc}


def test_h3_decision_logic():
    g = np.random.default_rng(4)
    small = lambda s: s * g.normal(size=20)
    ok = {"b0=0.2": _cell(small(0.003), small(0.004)), "b0=0.8": _cell(small(0.003), small(0.004))}
    res = stats.h3_decision(ok, master_entropy=MASTER, comparison_id=3, n_boot=2000)
    assert res["pass"] and all(res["within"].values()) and res["level"] == 0.90
    # conjunction over cells: one cell's cosine interval outside the margin fails H3
    bad = dict(ok, **{"b0=0.8": _cell(small(0.003), 0.06 + small(0.004))})
    res = stats.h3_decision(bad, master_entropy=MASTER, comparison_id=3, n_boot=2000)
    assert not res["pass"] and not res["within"]["b0=0.8/cos"] and res["within"]["b0=0.2/cos"]
    # strictly inside: an interval touching the margin fails
    edge = {"c": _cell(np.full(20, 0.02), np.zeros(20))}
    assert not stats.h3_decision(edge, master_entropy=MASTER, comparison_id=3, n_boot=500)["pass"]
    # negative side is checked too
    neg = {"c": _cell(-0.03 + small(0.002), np.zeros(20))}
    assert not stats.h3_decision(neg, master_entropy=MASTER, comparison_id=3, n_boot=500)["pass"]


def test_h2_report_signs_and_no_threshold():
    g = np.random.default_rng(5)
    nll_np = 0.6 + 0.01 * g.normal(size=20)
    cos_np = 0.99 + 0.001 * g.normal(size=20)
    res = stats.h2_report(nll_np, nll_np - 0.004, cos_np, cos_np + 0.002, master_entropy=MASTER,
                          comparison_id=2, extra={"excess_nll": np.full(20, 0.001)}, n_boot=1000)
    assert res["threshold"] is None and "pass" not in res
    assert res["intervals"]["nll"]["mean"] == pytest.approx(0.004)
    assert res["intervals"]["cos"]["mean"] == pytest.approx(0.002)
    assert res["intervals"]["excess_nll"]["percentile"] == (0.001, 0.001)
