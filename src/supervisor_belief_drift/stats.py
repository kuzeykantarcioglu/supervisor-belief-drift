"""Paired seed bootstrap and hypothesis decision rules (SPEC; docs/DESIGN.md §6.1-§6.2).

The unit of resampling is the seed: per-seed paired differences d_s (S of them) are resampled with
replacement. Resample indices come from ``rng.stream(master_entropy, 0, "bootstrap", comparison_id)``
and are SHARED across all endpoints (and cells) of one hypothesis, so endpoint intervals are
computed on the same resamples.

Intervals per endpoint: percentile (PRIMARY, as prespecified), BCa and Student t (sensitivity). A
decision that differs between the three is flagged ``fragile``.

Sign conventions (positive = the hypothesised direction):
  H1: d_nll = NLL_A - NLL_C, d_cos = cos_C - cos_A; pass iff both 95% lower bounds > 0 strictly.
  H2: d_nll = NLL_noprobe - NLL_probe, d_cos = cos_probe - cos_noprobe; estimation only.
  H3: d_nll = NLL_A - NLL_C, d_cos = cos_C - cos_A per cell; pass iff every 90% interval lies
      strictly inside (-0.02, 0.02) for NLL and (-0.05, 0.05) for cosine, in every cell (IUT).
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Mapping

import numpy as np
from scipy.stats import norm, t as student_t

from . import rng

N_BOOT = 10_000
H3_MARGINS = (0.02, 0.05)  # (NLL nats/decision, cosine)


@dataclass(frozen=True)
class BootstrapCI:
    mean: float
    se_boot: float
    level: float
    percentile: tuple[float, float]
    bca: tuple[float, float]
    t: tuple[float, float]
    n: int
    n_boot: int

    def to_dict(self) -> dict:
        return asdict(self)


def bootstrap_indices(master_entropy: int, n_seeds: int, comparison_id: int, n_boot: int = N_BOOT) -> np.ndarray:
    """(n_boot, n_seeds) resample indices, deterministic in (master_entropy, comparison_id)."""
    g = rng.stream(master_entropy, 0, "bootstrap", comparison_id)
    return g.integers(0, n_seeds, size=(n_boot, n_seeds))


def _bca_interval(d: np.ndarray, boot: np.ndarray, level: float) -> tuple[float, float]:
    est = d.mean()
    B = boot.size
    prop = (np.sum(boot < est) + 0.5 * np.sum(boot == est)) / B
    z0 = norm.ppf(np.clip(prop, 1.0 / (2 * B), 1.0 - 1.0 / (2 * B)))
    jack = (d.sum() - d) / (d.size - 1)
    dev = jack.mean() - jack
    den = 6.0 * np.sum(dev ** 2) ** 1.5
    acc = float(np.sum(dev ** 3) / den) if den > 0 else 0.0
    a = (1.0 - level) / 2.0
    zs = norm.ppf([a, 1.0 - a])
    adj = norm.cdf(z0 + (z0 + zs) / (1.0 - acc * (z0 + zs)))
    lo, hi = np.quantile(boot, adj)
    return float(lo), float(hi)


def paired_bootstrap(d: np.ndarray, idx: np.ndarray, level: float = 0.95) -> BootstrapCI:
    """Mean of per-seed paired differences ``d`` with percentile, BCa and t intervals.

    ``idx`` is a (n_boot, S) index array from ``bootstrap_indices``."""
    d = np.asarray(d, dtype=np.float64)
    if d.ndim != 1 or d.size < 2:
        raise ValueError("need a 1-D array of at least two paired seed differences")
    if not np.all(np.isfinite(d)):
        raise ValueError("non-finite paired difference (seeds are never dropped; fix upstream)")
    if idx.ndim != 2 or idx.shape[1] != d.size:
        raise ValueError("resample indices do not match the number of seeds")
    if np.all(d == d[0]):  # degenerate: every interval collapses onto the common value
        pt = (float(d[0]), float(d[0]))
        return BootstrapCI(float(d[0]), 0.0, level, pt, pt, pt, d.size, idx.shape[0])
    est = float(d.mean())
    boot = d[idx].mean(axis=1)
    a = (1.0 - level) / 2.0
    sd = float(d.std(ddof=1))
    perc = tuple(float(v) for v in np.quantile(boot, [a, 1.0 - a]))
    half = float(student_t.ppf(1.0 - a, d.size - 1)) * sd / np.sqrt(d.size)
    return BootstrapCI(est, float(boot.std(ddof=1)), level, perc, _bca_interval(d, boot, level),
                       (est - half, est + half), d.size, idx.shape[0])


def bootstrap_endpoints(endpoints: Mapping[str, np.ndarray], *, master_entropy: int, comparison_id: int,
                        level: float, n_boot: int = N_BOOT) -> dict[str, BootstrapCI]:
    """Paired bootstrap of several endpoints on ONE shared set of resample indices."""
    sizes = {np.asarray(v).size for v in endpoints.values()}
    if len(sizes) != 1:
        raise ValueError("all endpoints must have the same number of paired seeds")
    idx = bootstrap_indices(master_entropy, sizes.pop(), comparison_id, n_boot)
    return {k: paired_bootstrap(np.asarray(v), idx, level) for k, v in endpoints.items()}


def _paired(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    a = np.asarray(a, dtype=np.float64)
    b = np.asarray(b, dtype=np.float64)
    if a.shape != b.shape:
        raise ValueError("paired arrays must be aligned by seed")
    return a - b


def h1_decision(nll_a: np.ndarray, nll_c: np.ndarray, cos_a: np.ndarray, cos_c: np.ndarray, *,
                master_entropy: int, comparison_id: int, n_boot: int = N_BOOT) -> dict:
    """H1: pass iff the 95% percentile lower bounds of NLL_A - NLL_C AND cos_C - cos_A are > 0.
    Arrays are per-seed and aligned by seed. Endpoints are also reported separately."""
    ci = bootstrap_endpoints({"nll": _paired(nll_a, nll_c), "cos": _paired(cos_c, cos_a)},
                             master_entropy=master_entropy, comparison_id=comparison_id, level=0.95,
                             n_boot=n_boot)
    by = {m: {k: getattr(v, m)[0] > 0.0 for k, v in ci.items()} for m in ("percentile", "bca", "t")}
    dec = {m: bool(all(v.values())) for m, v in by.items()}
    return {"hypothesis": "H1", "level": 0.95, "pass": dec["percentile"],
            "endpoint_positive": {k: bool(v) for k, v in by["percentile"].items()},
            "pass_bca": dec["bca"], "pass_t": dec["t"], "fragile": len(set(dec.values())) > 1,
            "intervals": {k: v.to_dict() for k, v in ci.items()}, "comparison_id": comparison_id}


def h3_decision(cells: Mapping[str, Mapping[str, np.ndarray]], *, master_entropy: int, comparison_id: int,
                margins: tuple[float, float] = H3_MARGINS, n_boot: int = N_BOOT) -> dict:
    """H3 equivalence (intersection-union): every cell's 90% intervals of NLL_A - NLL_C and
    cos_C - cos_A lie strictly inside (-margins[0], margins[0]) and (-margins[1], margins[1]).

    ``cells`` maps cell name -> {"nll_a", "nll_c", "cos_a", "cos_c"} per-seed arrays. All cells
    must share the same seeds; one resample index set is used for every cell and endpoint."""
    if not cells:
        raise ValueError("H3 needs at least one cell")
    m_nll, m_cos = margins
    diffs = {}
    for name, c in cells.items():
        diffs[f"{name}/nll"] = _paired(c["nll_a"], c["nll_c"])
        diffs[f"{name}/cos"] = _paired(c["cos_c"], c["cos_a"])
    ci = bootstrap_endpoints(diffs, master_entropy=master_entropy, comparison_id=comparison_id, level=0.90,
                             n_boot=n_boot)

    def inside(key: str, method: str) -> bool:
        lo, hi = getattr(ci[key], method)
        m = m_nll if key.endswith("/nll") else m_cos
        return bool(-m < lo and hi < m)

    within = {m: {k: inside(k, m) for k in ci} for m in ("percentile", "bca", "t")}
    dec = {m: bool(all(v.values())) for m, v in within.items()}
    return {"hypothesis": "H3", "level": 0.90, "margins": {"nll": m_nll, "cos": m_cos},
            "pass": dec["percentile"], "within": within["percentile"], "pass_bca": dec["bca"],
            "pass_t": dec["t"], "fragile": len(set(dec.values())) > 1,
            "intervals": {k: v.to_dict() for k, v in ci.items()}, "comparison_id": comparison_id}


def h2_report(nll_noprobe: np.ndarray, nll_probe: np.ndarray, cos_noprobe: np.ndarray, cos_probe: np.ndarray,
              *, master_entropy: int, comparison_id: int, extra: Mapping[str, np.ndarray] | None = None,
              n_boot: int = N_BOOT) -> dict:
    """H2 estimation (no threshold): paired means and 95% intervals of NLL_noprobe - NLL_probe and
    cos_probe - cos_noprobe, plus any already-differenced ``extra`` endpoints."""
    ends = {"nll": _paired(nll_noprobe, nll_probe), "cos": _paired(cos_probe, cos_noprobe)}
    for k, v in (extra or {}).items():
        if k in ends:
            raise ValueError(f"duplicate endpoint {k}")
        ends[k] = np.asarray(v, dtype=np.float64)
    ci = bootstrap_endpoints(ends, master_entropy=master_entropy, comparison_id=comparison_id, level=0.95,
                             n_boot=n_boot)
    return {"hypothesis": "H2", "level": 0.95, "threshold": None,
            "intervals": {k: v.to_dict() for k, v in ci.items()}, "comparison_id": comparison_id}


__all__ = ["BootstrapCI", "bootstrap_indices", "paired_bootstrap", "bootstrap_endpoints", "h1_decision",
           "h3_decision", "h2_report", "N_BOOT", "H3_MARGINS"]
