"""Declarative Phase 3 sweeps: cells, fit groups, expansion, hashing, freeze guard, workers and the
provenance checks used by the analysis (docs/DESIGN.md §6, SPEC "Protocol").

A **sweep** (one JSON file under ``configs/``) is a list of *cells*, a list of *fit groups* and an
optional *profile spec*:

* ``CellSpec``: one data-generating condition (supervisor overrides + probe arm) with its analysis
  roles (``ROLES``). A cell x seed is one dataset (``UnitConfig``), simulated ONCE per sweep.
* ``FitSpec``: one estimator job applied to a subset of cells on the SAME datasets: the estimators,
  the assumed/true (beta, c) ratios, ``EstimatorConfig`` overrides (B sigma_gamma, tau smoothing),
  and its reporting category. ``optional`` groups (sensitivity extras) can be skipped at run time.
* ``ProfileSpec``: the H2 likelihood-profile companion (DESIGN §6.2): profile NLL of estimator C
  over a fixed (b0, alpha) grid, theta re-optimised at every grid point from several starts
  (``diagnostics.profile_nll_continuation``: the saved C fit's theta, Fibonacci seeding, neighbour
  continuation), plus the observed-Fisher SEs of that fit, for the H1 cell
  and the six unlimited-budget recency cells in both probe arms. It is a separate, resumable stage
  (``run_sweep.py --stage profiles``) computed from the saved raw datasets and fits.

Expansion turns a sweep into ``DataTask``s (simulate or reload a dataset), ``FitTask``s (fit and
evaluate one fit group on one dataset) and ``ProfileTask``s. The mismatch sweep names
``data_sweep`` = the main sweep's output, so its fits reuse the main sweep's saved raw datasets; if
they are absent the dataset is simulated deterministically (common random numbers keyed by seed,
DESIGN §4.3) and the recorded ``data_hash`` lets the analysis verify that both sweeps fitted
bit-identical data.

The **sweep hash** (``sweep_hash``) is the sha256 of the fully EXPANDED computational plan: every
``UnitConfig`` (including all config.py defaults), every ``EstimatorConfig``, estimator list,
assumed (beta, c), the seeds, output and data locations, the cell roles and the profile spec. It
excludes the free-text fields (``description``, ``label``) and the ``frozen`` flag.
``configs/FROZEN.json`` pins it together with the code (``freeze_code_hash``) and the git commit;
see ``freeze_guard`` and the procedure in ``experiments/run_sweep.py``.

Integrity. Every raw dataset carries ``data_hash`` = ``sim_hash`` of its arrays. It is re-verified
whenever the arrays are loaded (data-phase reuse and skip, every fit, every profile), and a fit or
profile is reused only if it was computed on a dataset with the same hash. A mismatch is refused
(``DataIntegrityError``); delete the dataset directory to regenerate it. Resume keys
(``resume_key``) cover the compute code and the numpy / scipy versions.

Provenance. ``load_verified`` (and ``verify_linked``, ``load_verified_profiles``) are the ONLY way
the analysis and figures read results: they refuse (``ProvenanceError``) unless the run manifest
matches the CURRENT config's expanded-plan hash, the output files are the ones the manifest
recorded (sha256), the rows are exactly the planned (data_id, fit_id, estimator) set, and, for main
seeds, the run passed the freeze guard on a clean tree.

Layout (``root`` = ``<repo>/results``)::

    results/raw/<out>/data/<data_id>/{train,eval_features,eval_labels,trace,truth}.npz, meta.json
    results/raw/<out>/datasets/<data_id>.json   dataset record (belief path, outcomes, digests, ...)
    results/raw/<out>/units/<fit_id>.json       full fit result (experiment.fit_and_evaluate + extras)
    results/raw/<out>/profiles/<prof_id>.{json,npz}   profile summary + full (b0, alpha) NLL grid
    results/<out>/{rows.csv, rows.json, datasets.json, manifest.json}   (compact, committable)
    results/<out>/profiles/{profiles.json, manifest.json}                (compact, committable)

Leakage: estimator inputs are exactly those of ``experiment.fit_estimators`` (A-C: ``sim.train``;
D: + ``truth.belief_train``). Truth is read here only for evaluation extras (belief-path error,
feature-gap shift for the directional-bias projection, episode digests, matched-prefix belief), and
the trace's autonomous counterfactual only for the executed-vs-autonomous round statistics.
"""
from __future__ import annotations

import dataclasses
import hashlib
import json
import os
import shutil
import subprocess
import time
from collections import Counter
from contextlib import contextmanager
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator, Mapping, Sequence

import numpy as np
import scipy

from . import config as C
from . import data as D
from . import diagnostics as dg
from . import experiment as X
from . import model
from .simulate import simulate

SCHEMA_VERSION = 2
CATEGORIES: tuple[str, ...] = ("confirmatory", "prespecified-estimation", "core-post-plan", "exploratory")
# Analysis role -> reporting category (DESIGN §1 items 2, §6).
ROLES: dict[str, str] = {
    "H1_primary": "confirmatory",                 # betabern s=2 m0=0.5, unlimited, no probes (DESIGN §6.1 [R])
    "H3": "confirmatory",                         # recency alpha=0, b0 in {0.2, 0.8}, unlimited, no probes
    "H1_secondary_arm": "prespecified-estimation",  # same supervisor, probe arm: reported, not part of the decision
    "H2": "prespecified-estimation",              # C probe vs no-probe: H1 cell + recency cells (unlimited budget)
    "mismatch": "core-post-plan",                 # TA beta/c grid (DESIGN §6.3)
    "H2_budget": "exploratory",                   # probe-arm pairs under budget 6 / 3 (not named in DESIGN §6.2)
    "H3_margin_calibration": "exploratory",       # same TOST on drifting cells (DESIGN §1, §6.5)
    "robustness": "exploratory",                  # threshold-fatigue / lapse supervisors
    "exploratory": "exploratory",                 # everything else (other recency/budget/b0, s=20, m0 != 0.5)
}
# Which estimators' MATCHED rows a role makes non-exploratory (DESIGN §6.1-6.2, §6.5: "comparisons
# involving B or D" are exploratory; H2 is about C only). Roles not listed never upgrade a row.
ROLE_ESTIMATORS: dict[str, tuple[str, ...]] = {
    "H1_primary": ("A", "C"), "H3": ("A", "C"), "H1_secondary_arm": ("A", "C"), "H2": ("C",),
}
MAIN_ALPHAS: tuple[float, ...] = (0.0, 0.05, 0.30)
MAIN_B0S: tuple[float, ...] = (0.2, 0.8)                       # [R]
MAIN_BUDGETS: tuple[int | None, ...] = (None, 6, 3)             # [R]
ARMS: tuple[bool, ...] = (False, True)
BB_STRENGTHS: tuple[float, ...] = (2.0, 20.0)
BB_M0S: tuple[float, ...] = (0.2, 0.5, 0.8)                     # m0 = 0.5 primary, others exploratory [R]
ROBUST_KINDS: tuple[str, ...] = ("threshold_fatigue", "lapse")
MISMATCH_RATIOS: tuple[float, ...] = (0.5, 1.0, 2.0)
SIGMA_GAMMA_SENS: tuple[float, ...] = (0.3, 3.0)                # [R]
TAU_SENS: tuple[float, ...] = (0.01, 0.05)
MAX_WORKERS = 10
PILOT_SMOKE_SEEDS: tuple[int, ...] = (1000, 1001, 1002)
PILOT_LABEL = "PILOT SMOKE (pilot seeds; not evidence)"
PILOT_OUT_PREFIX = "pilot/"
FROZEN_PATH = X.REPO_ROOT / "configs" / "FROZEN.json"


def _grid(*segments: tuple[float, float, float]) -> tuple[float, ...]:
    """Concatenated inclusive arithmetic segments (start, stop, step), rounded to 1e-6, unique."""
    pts: list[float] = []
    for a, b, s in segments:
        n = int(round((b - a) / s)) + 1
        pts += [round(a + k * s, 6) for k in range(n)]
    return tuple(sorted(set(pts)))


# Profile grids (engineering choice, fixed BEFORE any main-seed data; DESIGN §6.2 names the profile
# but not its grid). alpha is dense near 0 where the H1-cell C fits sit (alpha_hat ~ 0.01 on pilot
# seeds) and reaches 0.6 so the alpha* = 0.3 cells are covered; b0 spans its whole box.
PROFILE_B0_GRID: tuple[float, ...] = _grid((0.0, 1.0, 0.025))                       # 41 points
PROFILE_ALPHA_GRID: tuple[float, ...] = _grid((0.0, 0.05, 0.0025), (0.055, 0.1, 0.005),
                                              (0.11, 0.3, 0.01), (0.32, 0.6, 0.02))  # 66 points
CHI2_1, CHI2_2 = 3.841458820694124, 5.991464547107979   # 95% chi-square quantiles, 1 and 2 dof


class ProvenanceError(RuntimeError):
    """Saved results do not match the configuration (or were not produced under the freeze)."""


class DataIntegrityError(RuntimeError):
    """A saved raw dataset does not hash to the value recorded when it was written."""


# ----------------------------------------------------------------------------- specs
@dataclass(frozen=True)
class CellSpec:
    """One data-generating condition. ``supervisor`` holds SupervisorConfig overrides (for betabern
    and the robustness kinds ``b0`` is the prior mean m0)."""

    name: str
    supervisor: dict
    probes: bool
    roles: tuple[str, ...]

    def unit(self, seed: int, master_entropy: int | None = None) -> C.UnitConfig:
        sup = C.SupervisorConfig(**self.supervisor)
        kw = {} if master_entropy is None else {"master_entropy": int(master_entropy)}
        return C.UnitConfig(supervisor=sup, protocol=C.ProtocolConfig(probes=bool(self.probes)), seed=int(seed), **kw)

    def to_dict(self) -> dict:
        return {"name": self.name, "supervisor": dict(self.supervisor), "probes": bool(self.probes),
                "roles": list(self.roles)}


@dataclass(frozen=True)
class FitSpec:
    """One fit group: ``estimators`` at assumed (beta, c) = ratios x the generator's configured values,
    with ``est_overrides`` applied to the default ``EstimatorConfig``, on ``cells`` (names)."""

    name: str
    estimators: tuple[str, ...]
    cells: tuple[str, ...]
    category: str
    beta_ratio: float = 1.0
    c_ratio: float = 1.0
    est_overrides: dict = field(default_factory=dict)
    optional: bool = False
    description: str = ""

    def est_cfg(self) -> C.EstimatorConfig:
        return C.EstimatorConfig(**self.est_overrides)

    def assumed(self, unit: C.UnitConfig) -> tuple[float, float] | None:
        """None (= matched: the configured generator values, experiment.resolve_assumed) at ratios 1."""
        if self.beta_ratio == 1.0 and self.c_ratio == 1.0:
            return None
        s = unit.supervisor
        return (float(self.beta_ratio * s.beta), float(self.c_ratio * s.c))

    def to_dict(self) -> dict:
        return {"name": self.name, "estimators": list(self.estimators), "cells": list(self.cells),
                "category": self.category, "beta_ratio": self.beta_ratio, "c_ratio": self.c_ratio,
                "est_overrides": dict(self.est_overrides), "optional": self.optional,
                "description": self.description}


@dataclass(frozen=True)
class ProfileSpec:
    """H2 likelihood-profile companion: ``estimator``'s fit from fit group ``fit_group`` on ``cells``
    is profiled over ``b0_grid`` x ``alpha_grid`` (theta re-optimised; DESIGN §6.2)."""

    cells: tuple[str, ...]
    b0_grid: tuple[float, ...] = PROFILE_B0_GRID
    alpha_grid: tuple[float, ...] = PROFILE_ALPHA_GRID
    fit_group: str = "matched"
    estimator: str = "C"
    category: str = "prespecified-estimation"
    description: str = ""

    def to_dict(self) -> dict:
        return {"cells": list(self.cells), "b0_grid": list(self.b0_grid), "alpha_grid": list(self.alpha_grid),
                "fit_group": self.fit_group, "estimator": self.estimator, "category": self.category,
                "description": self.description}

    def plan(self) -> dict:
        """Hashed content (free text excluded)."""
        d = self.to_dict()
        d.pop("description")
        return d


@dataclass(frozen=True)
class Sweep:
    name: str
    out: str                      # results/<out>/ (and results/raw/<out>/)
    seeds: tuple[int, ...]
    cells: tuple[CellSpec, ...]
    fits: tuple[FitSpec, ...]
    data_sweep: str | None = None  # where to look for saved raw datasets first (None = own ``out``)
    frozen: bool = False
    label: str = ""
    description: str = ""
    profiles: ProfileSpec | None = None

    def cell(self, name: str) -> CellSpec:
        for c in self.cells:
            if c.name == name:
                return c
        raise KeyError(name)

    def fit(self, name: str) -> FitSpec:
        for f in self.fits:
            if f.name == name:
                return f
        raise KeyError(name)

    @property
    def data_source(self) -> str:
        return self.data_sweep or self.out

    def to_dict(self) -> dict:
        return {"schema_version": SCHEMA_VERSION, "name": self.name, "description": self.description,
                "label": self.label, "frozen": self.frozen, "out": self.out, "data_sweep": self.data_sweep,
                "seeds": list(self.seeds), "cells": [c.to_dict() for c in self.cells],
                "fits": [f.to_dict() for f in self.fits],
                "profiles": self.profiles.to_dict() if self.profiles else None}


def sweep_from_dict(d: Mapping) -> Sweep:
    if d.get("schema_version") != SCHEMA_VERSION:
        raise ValueError(f"unsupported sweep schema_version {d.get('schema_version')!r} (expected {SCHEMA_VERSION}; "
                         "regenerate with run_sweep.py --write-configs)")
    cells = tuple(CellSpec(c["name"], dict(c["supervisor"]), bool(c["probes"]), tuple(c["roles"])) for c in d["cells"])
    fits = tuple(FitSpec(name=f["name"], estimators=tuple(f["estimators"]), cells=tuple(f["cells"]),
                         category=f["category"], beta_ratio=float(f["beta_ratio"]), c_ratio=float(f["c_ratio"]),
                         est_overrides=dict(f["est_overrides"]), optional=bool(f["optional"]),
                         description=f.get("description", "")) for f in d["fits"])
    p = d.get("profiles")
    prof = None if p is None else ProfileSpec(
        cells=tuple(p["cells"]), b0_grid=tuple(float(x) for x in p["b0_grid"]),
        alpha_grid=tuple(float(x) for x in p["alpha_grid"]), fit_group=p["fit_group"], estimator=p["estimator"],
        category=p["category"], description=p.get("description", ""))
    sw = Sweep(name=d["name"], out=d["out"], seeds=tuple(int(s) for s in d["seeds"]), cells=cells, fits=fits,
               data_sweep=d.get("data_sweep"), frozen=bool(d.get("frozen", False)), label=d.get("label", ""),
               description=d.get("description", ""), profiles=prof)
    validate_sweep(sw)
    return sw


def load_sweep(path: str | Path) -> Sweep:
    return sweep_from_dict(json.loads(Path(path).read_text()))


def validate_sweep(sw: Sweep) -> None:
    names = [c.name for c in sw.cells]
    if len(set(names)) != len(names):
        raise ValueError("duplicate cell names")
    if len({f.name for f in sw.fits}) != len(sw.fits):
        raise ValueError("duplicate fit-group names")
    if len(set(sw.seeds)) != len(sw.seeds):
        raise ValueError("duplicate seeds")
    for c in sw.cells:
        bad = [r for r in c.roles if r not in ROLES]
        if bad or not c.roles:
            raise ValueError(f"cell {c.name}: unknown or missing roles {bad}")
        C.SupervisorConfig(**c.supervisor)  # validates field names
    for f in sw.fits:
        if f.category not in CATEGORIES:
            raise ValueError(f"fit {f.name}: unknown category {f.category!r}")
        missing = [c for c in f.cells if c not in names]
        if missing:
            raise ValueError(f"fit {f.name}: unknown cells {missing}")
        if not set(f.estimators) <= set(X.ESTIMATORS) or not f.estimators:
            raise ValueError(f"fit {f.name}: bad estimators {f.estimators}")
        f.est_cfg()  # validates override names
    if sw.profiles is not None:
        p = sw.profiles
        try:
            fg = sw.fit(p.fit_group)
        except KeyError:
            raise ValueError(f"profiles: unknown fit group {p.fit_group!r}") from None
        if fg.optional or p.estimator not in fg.estimators or not set(p.cells) <= set(fg.cells):
            raise ValueError("profiles: fit group must be required and cover the profiled estimator and cells")
        if p.estimator != "C" or p.category not in CATEGORIES:
            raise ValueError("profiles: only estimator C (b0, alpha) profiles are defined")
        for g in (p.b0_grid, p.alpha_grid):
            a = np.asarray(g, dtype=np.float64)
            if a.size < 3 or np.any(np.diff(a) <= 0) or a[0] < 0 or a[-1] > 1:
                raise ValueError("profiles: grids must be strictly increasing inside [0, 1] with >= 3 points")
    X.sweep_dir(sw.out)
    if sw.data_sweep:
        X.sweep_dir(sw.data_sweep)
    # every cell's unit configs must be distinct datasets
    hashes = [C.config_hash(c.unit(0)) for c in sw.cells]
    if len(set(hashes)) != len(hashes):
        raise ValueError("two cells define the same dataset")


# ----------------------------------------------------------------------------- builders
def _fmt(x: float) -> str:
    return f"{x:g}"


def recency_cell_name(alpha: float, b0: float, budget: int | None, probes: bool) -> str:
    return f"recency-a{_fmt(alpha)}-b0{_fmt(b0)}-B{'inf' if budget is None else budget}-P{int(probes)}"


def betabern_cell_name(s: float, m0: float, probes: bool) -> str:
    return f"betabern-s{_fmt(s)}-m0{_fmt(m0)}-Binf-P{int(probes)}"


def robust_cell_name(kind: str, probes: bool) -> str:
    return f"{kind}-s2-m00.5-Binf-P{int(probes)}"


H1_PRIMARY = betabern_cell_name(2.0, 0.5, False)
H1_SECONDARY = betabern_cell_name(2.0, 0.5, True)
H3_CELLS = (recency_cell_name(0.0, 0.2, None, False), recency_cell_name(0.0, 0.8, None, False))
MISMATCH_CELLS = (H1_PRIMARY, H1_SECONDARY, H3_CELLS[0])
SENS_CELLS = (H1_PRIMARY, H1_SECONDARY) + H3_CELLS
# H2 likelihood-profile cells: the H1 cell and the six unlimited-budget recency cells, both arms.
PROFILE_CELLS = (H1_PRIMARY, H1_SECONDARY) + tuple(
    recency_cell_name(a, b0, None, p) for a in MAIN_ALPHAS for b0 in MAIN_B0S for p in ARMS)


def main_cells() -> tuple[CellSpec, ...]:
    """The 52 main cells (36 recency + 12 Beta-Bernoulli + 4 robustness) with their roles."""
    cells: list[CellSpec] = []
    for a in MAIN_ALPHAS:
        for b0 in MAIN_B0S:
            for bud in MAIN_BUDGETS:
                for p in ARMS:
                    name = recency_cell_name(a, b0, bud, p)
                    roles: list[str] = []
                    if bud is None:
                        roles.append("H2")
                        if not p and a == 0.0:
                            roles.append("H3")
                        if not p and a > 0.0:
                            roles.append("H3_margin_calibration")
                    else:
                        roles.append("H2_budget")
                    if name in MISMATCH_CELLS:
                        roles.append("mismatch")
                    roles.append("exploratory")
                    cells.append(CellSpec(name, {"kind": "recency", "b0": b0, "alpha": a, "budget": bud}, p,
                                          tuple(roles)))
    for s in BB_STRENGTHS:
        for m0 in BB_M0S:
            for p in ARMS:
                name = betabern_cell_name(s, m0, p)
                roles = []
                if name == H1_PRIMARY:
                    roles += ["H1_primary", "H2"]
                elif name == H1_SECONDARY:
                    roles += ["H1_secondary_arm", "H2"]
                if m0 == 0.5 and not p:
                    roles.append("H3_margin_calibration")
                if name in MISMATCH_CELLS:
                    roles.append("mismatch")
                roles.append("exploratory")
                cells.append(CellSpec(name, {"kind": "betabern", "b0": m0, "strength": s, "budget": None}, p,
                                      tuple(roles)))
    for kind in ROBUST_KINDS:
        for p in ARMS:
            cells.append(CellSpec(robust_cell_name(kind, p), {"kind": kind, "b0": 0.5, "strength": 2.0, "budget": None},
                                  p, ("robustness", "exploratory")))
    return tuple(cells)


def main_fits(cell_names: Sequence[str]) -> tuple[FitSpec, ...]:
    fits = [FitSpec("matched", tuple(X.ESTIMATORS), tuple(cell_names), "exploratory",
                    description="All four estimators at the true (known) beta, c. Row category per cell role "
                                "and estimator (sweeps.row_category).")]
    sens = tuple(c for c in SENS_CELLS if c in cell_names)
    for sg in SIGMA_GAMMA_SENS:
        fits.append(FitSpec(f"sens_sigma_gamma_{_fmt(sg)}", ("B",), sens, "exploratory",
                            est_overrides={"sigma_gamma": sg}, optional=True,
                            description="Estimator B ridge prior sd sensitivity (DESIGN §5.3 [R])."))
    for tau in TAU_SENS:
        fits.append(FitSpec(f"sens_tau_{_fmt(tau)}", ("A", "C"), sens, "exploratory",
                            est_overrides={"tau": tau}, optional=True,
                            description="tau-logsumexp smoothing then hard-max polish (DESIGN §5.3)."))
    return tuple(fits)


def mismatch_fits(cell_names: Sequence[str]) -> tuple[FitSpec, ...]:
    out = []
    for rb in MISMATCH_RATIOS:
        for rc in MISMATCH_RATIOS:
            out.append(FitSpec(f"mismatch_b{_fmt(rb)}_c{_fmt(rc)}", tuple(X.ESTIMATORS), tuple(cell_names),
                               "core-post-plan", beta_ratio=rb, c_ratio=rc,
                               description="Assumed/true (beta, c) ratio; data generated at beta*=10, c*=0.5."))
    return tuple(out)


def main_profiles() -> ProfileSpec:
    return ProfileSpec(cells=PROFILE_CELLS, description=(
        "H2 companion (DESIGN §6.2): profile NLL of C over (b0, alpha), theta re-optimised at each grid "
        "point from the saved matched C fit; observed-Fisher SEs of that fit; H1 cell and the six "
        "unlimited-budget recency cells, with and without probes."))


def main_sweep(seeds: Sequence[int] = C.MAIN_SEEDS, out: str = "main", name: str = "main",
               label: str = "") -> Sweep:
    cells = main_cells()
    return Sweep(name=name, out=out, seeds=tuple(seeds), cells=cells, fits=main_fits([c.name for c in cells]),
                 label=label, profiles=main_profiles(), description=(
                     "Main Phase 3 sweep (DESIGN §6): recency alpha {0,0.05,0.3} x b0 {0.2,0.8} x budget "
                     "{inf,6,3} x probes {0,1}; betabern s {2,20} x m0 {0.2,0.5,0.8} x probes; threshold_fatigue "
                     "and lapse (s=2, m0=0.5) x probes. Matched fits of A-D plus optional B sigma_gamma and "
                     "tau-smoothing sensitivity fits on the H1/H3 cells; H2 likelihood profiles (separate "
                     "stage). Uses the [R] defaults of DESIGN.md."))


def mismatch_sweep(seeds: Sequence[int] = C.MAIN_SEEDS, out: str = "mismatch", data_sweep: str = "main",
                   name: str = "mismatch", label: str = "") -> Sweep:
    by = {c.name: c for c in main_cells()}
    cells = tuple(by[n] for n in MISMATCH_CELLS)
    return Sweep(name=name, out=out, seeds=tuple(seeds), cells=cells, fits=mismatch_fits(MISMATCH_CELLS),
                 data_sweep=data_sweep, label=label, description=(
                     "beta/c mismatch grid (DESIGN §6.3, TA addition, descriptive): assumed/true ratios "
                     "{0.5,1,2}^2 for all four estimators on the H1 cell (both arms) and the H3 b0=0.2 cell, "
                     "fitted on the SAME datasets as the main sweep (data_sweep)."))


def default_configs() -> dict[str, Sweep]:
    """The committed config files (configs/<file>.json) as generated by this module."""
    return {
        "sweep_main.json": main_sweep(),
        "sweep_mismatch.json": mismatch_sweep(),
        "sweep_pilot_smoke.json": main_sweep(PILOT_SMOKE_SEEDS, out="pilot/smoke/main", name="pilot_smoke",
                                             label=PILOT_LABEL),
        "sweep_pilot_smoke_mismatch.json": mismatch_sweep(PILOT_SMOKE_SEEDS, out="pilot/smoke/mismatch",
                                                          data_sweep="pilot/smoke/main", name="pilot_smoke_mismatch",
                                                          label=PILOT_LABEL),
    }


def read_frozen(frozen_path: str | Path = FROZEN_PATH) -> dict | None:
    """Parsed FROZEN.json, or None if it does not exist."""
    fp = Path(frozen_path)
    if not fp.exists():
        return None
    return json.loads(fp.read_text())


def _frozen_hashes(frozen: Mapping | None) -> set[str]:
    if not frozen:
        return set()
    listed = frozen.get("sweep_hashes", {})
    return set(listed.values()) if isinstance(listed, dict) else set(listed)


def write_default_configs(config_dir: str | Path = X.REPO_ROOT / "configs",
                          frozen_path: str | Path = FROZEN_PATH) -> list[Path]:
    """Regenerate configs/*.json from the builders. Refuses (PermissionError, nothing written) if any
    target file is frozen: marked ``"frozen": true``, named in FROZEN.json "config_files", or its
    stored / recomputed sweep hash is listed in FROZEN.json "sweep_hashes"."""
    try:
        frozen = read_frozen(frozen_path)
    except (OSError, json.JSONDecodeError) as e:
        raise PermissionError(f"cannot read {frozen_path}: {e}; refusing to touch configs") from e
    fh = _frozen_hashes(frozen)
    ffiles = {Path(p).name for p in (frozen or {}).get("config_files", [])}
    refused = []
    for fname in default_configs():
        p = Path(config_dir) / fname
        if not p.exists():
            continue
        try:
            old = json.loads(p.read_text())
        except (OSError, json.JSONDecodeError):
            old = {}
        hs = {old.get("sweep_hash")}
        try:
            hs.add(sweep_hash(sweep_from_dict(old)))
        except Exception:  # noqa: BLE001 - old schema: the stored hash is still checked
            pass
        if old.get("frozen") is True or fname in ffiles or (hs & fh):
            refused.append(fname)
    if refused:
        raise PermissionError(f"refusing to overwrite frozen config(s) {refused}; re-freezing is a logged deviation")
    paths = []
    for fname, sw in default_configs().items():
        p = Path(config_dir) / fname
        d = sw.to_dict()
        d["sweep_hash"] = sweep_hash(sw)   # informational; recomputed (never trusted) when loaded
        atomic_write_text(p, json.dumps(d, indent=1) + "\n")
        paths.append(p)
    return paths


# ----------------------------------------------------------------------------- expansion
@dataclass(frozen=True)
class DataTask:
    data_id: str
    cell: str
    unit: C.UnitConfig
    out: str
    data_source: str
    root: str
    allow_main_seeds: bool = False


@dataclass(frozen=True)
class FitTask:
    fit_id: str
    fit_name: str
    data_id: str
    cell: str
    unit: C.UnitConfig
    est_cfg: C.EstimatorConfig
    estimators: tuple[str, ...]
    assumed: tuple[float, float] | None
    out: str
    root: str
    raw_path: str = ""                 # filled after the data phase
    data_hash: str = ""                # filled after the data phase (verified sim_hash of the dataset)
    allow_main_seeds: bool = False


@dataclass(frozen=True)
class ProfileTask:
    prof_id: str
    cell: str
    data_id: str
    fit_id: str
    unit: C.UnitConfig
    est_cfg: C.EstimatorConfig
    estimators: tuple[str, ...]        # of the profiled fit group (for its job hash)
    assumed: tuple[float, float] | None
    estimator: str
    b0_grid: tuple[float, ...]
    alpha_grid: tuple[float, ...]
    out: str
    root: str
    raw_path: str = ""
    data_hash: str = ""
    allow_main_seeds: bool = False


def data_id(cell: str, unit: C.UnitConfig) -> str:
    return f"{cell}-seed{unit.seed}-{C.config_hash(unit)[:10]}"


def job_hash(unit: C.UnitConfig, est_cfg: C.EstimatorConfig, estimators: Sequence[str],
             assumed: tuple[float, float] | None) -> str:
    """Hash of the computational content of a fit (same content as experiment.unit_id's hash)."""
    beta, c, _ = X.resolve_assumed(unit, assumed)
    return X.dict_hash({"unit": C.to_dict(unit), "est_cfg": C.to_dict(est_cfg), "estimators": list(estimators),
                        "beta_assumed": beta, "c_assumed": c})


def expand(sw: Sweep, *, root: Path | None = None, include_optional: bool = True,
           allow_main_seeds: bool = False) -> tuple[list[DataTask], list[FitTask]]:
    """All datasets and fit jobs of a sweep (deterministic order: cells, then seeds; fits by group)."""
    r = str(root or X.DEFAULT_ROOT)
    datas: dict[tuple[str, int], DataTask] = {}
    for cell in sw.cells:
        for s in sw.seeds:
            u = cell.unit(s)
            datas[(cell.name, s)] = DataTask(data_id(cell.name, u), cell.name, u, sw.out, sw.data_source, r,
                                             allow_main_seeds)
    fits: list[FitTask] = []
    for f in sw.fits:
        if f.optional and not include_optional:
            continue
        ec = f.est_cfg()
        for cname in f.cells:
            for s in sw.seeds:
                dt = datas[(cname, s)]
                assumed = f.assumed(dt.unit)
                fid = X.unit_id(dt.unit, ec, f.estimators, assumed)
                fits.append(FitTask(fid, f.name, dt.data_id, cname, dt.unit, ec, tuple(f.estimators), assumed,
                                    sw.out, r, allow_main_seeds=allow_main_seeds))
    ids = [t.fit_id for t in fits]
    if len(set(ids)) != len(ids):
        raise ValueError("two fit jobs of the sweep are computationally identical")
    return list(datas.values()), fits


def expand_profiles(sw: Sweep, *, root: Path | None = None, allow_main_seeds: bool = False) -> list[ProfileTask]:
    """Profile tasks (cells x seeds of the profile spec), each tied to the profiled fit job."""
    if sw.profiles is None:
        return []
    p = sw.profiles
    _, fits = expand(sw, root=root, include_optional=False, allow_main_seeds=allow_main_seeds)
    by = {(t.cell, t.unit.seed): t for t in fits if t.fit_name == p.fit_group}
    gh = X.dict_hash({"b0": list(p.b0_grid), "alpha": list(p.alpha_grid), "estimator": p.estimator})[:8]
    out = []
    for cname in p.cells:
        for s in sw.seeds:
            t = by[(cname, s)]
            out.append(ProfileTask(f"{t.fit_id}-prof{p.estimator}-{gh}", cname, t.data_id, t.fit_id, t.unit,
                                   t.est_cfg, t.estimators, t.assumed, p.estimator, tuple(p.b0_grid),
                                   tuple(p.alpha_grid), sw.out, t.root, allow_main_seeds=allow_main_seeds))
    return out


def sweep_hash(sw: Sweep) -> str:
    """sha256 of the expanded computational plan (module docstring); free text and ``frozen`` excluded."""
    datas, fits = expand(sw, root=Path("/"))
    plan = {
        "schema_version": SCHEMA_VERSION, "name": sw.name, "out": sw.out, "data_sweep": sw.data_sweep,
        "seeds": list(sw.seeds),
        "cells": [{"name": c.name, "roles": list(c.roles), "unit_cell_hash": X.cell_hash(c.unit(0))} for c in sw.cells],
        "datasets": [{"data_id": d.data_id, "unit": C.to_dict(d.unit)} for d in datas],
        "fits": [{"fit_id": t.fit_id, "fit_name": t.fit_name, "data_id": t.data_id,
                  "job_hash": job_hash(t.unit, t.est_cfg, t.estimators, t.assumed),
                  "category": sw.fit(t.fit_name).category,
                  "optional": sw.fit(t.fit_name).optional} for t in fits],
        "profiles": None if sw.profiles is None else {
            "spec": sw.profiles.plan(), "tasks": [t.prof_id for t in expand_profiles(sw, root=Path("/"))]},
    }
    return X.dict_hash(plan)


def profile_plan_hash(sw: Sweep) -> str:
    """Hash of the profile stage's plan (spec + task ids); also covered by ``sweep_hash``."""
    if sw.profiles is None:
        return ""
    return X.dict_hash({"spec": sw.profiles.plan(),
                        "tasks": [(t.prof_id, t.data_id, t.fit_id) for t in expand_profiles(sw, root=Path("/"))]})


def role_category(roles: Iterable[str]) -> str:
    """Strongest category among roles (confirmatory > prespecified-estimation > core-post-plan > exploratory)."""
    cats = [ROLES[r] for r in roles]
    return min(cats, key=CATEGORIES.index) if cats else "exploratory"


def row_category(roles: Iterable[str], fit: FitSpec, estimator: str) -> str:
    """Reporting category of one seed-level row. Non-matched fit groups carry their group category
    (mismatch -> core-post-plan, sensitivity -> exploratory). A MATCHED row takes the strongest
    category of the cell roles that concern its estimator (``ROLE_ESTIMATORS``): A and C in the
    H1-primary / H3 cells are confirmatory, A and C in the H1 probe arm and C in H2 cells are
    prespecified-estimation; every other matched row (B, D, other roles) is exploratory."""
    if fit.name != "matched":
        return fit.category
    cats = [ROLES[r] for r in roles if estimator in ROLE_ESTIMATORS.get(r, ())]
    return min(cats, key=CATEGORIES.index) if cats else "exploratory"


# ----------------------------------------------------------------------------- code identity
POSTPROCESS_ONLY = ("analysis.py",)   # read saved results only; cannot change data or fits
FREEZE_SCRIPTS: tuple[str, ...] = ("run_sweep.py", "analyze.py", "figures.py")   # experiments/ scripts used
# Paths that may change between the frozen code commit and the run (FROZEN.json is committed after
# the code; the logs, docs, manuscript and committed results do not affect data, fits or analysis).
FREEZE_ALLOWED_AFTER: tuple[str, ...] = ("configs/FROZEN.json", "PROGRESS.md", "README.md", "docs/", "paper/",
                                         "results/")


def compute_source_hash() -> str:
    """sha256 over the package sources that can affect data or fits: every module except the pure
    post-processing ones in POSTPROCESS_ONLY (so editing the analysis does not invalidate saved
    simulations). experiment.source_hash (all modules) is still recorded in manifests."""
    h = hashlib.sha256()
    pkg = Path(__file__).resolve().parent
    for p in sorted(pkg.glob("*.py")):
        if p.name in POSTPROCESS_ONLY:
            continue
        h.update(p.name.encode() + b"\0" + p.read_bytes() + b"\0")
    return h.hexdigest()


def resume_key() -> str:
    """Key under which saved datasets, fits and profiles are reused: compute code + numpy/scipy versions."""
    return X.dict_hash({"compute_source_sha256": compute_source_hash(), "numpy": np.__version__,
                        "scipy": scipy.__version__})


def freeze_code_hash(repo: Path = X.REPO_ROOT) -> str:
    """sha256 pinned by FROZEN.json "compute_source_sha256": ALL package sources (analysis included)
    plus the pipeline scripts experiments/{run_sweep,analyze,figures}.py."""
    h = hashlib.sha256()
    pkg = Path(__file__).resolve().parent
    for p in sorted(pkg.glob("*.py")):
        h.update(b"pkg/" + p.name.encode() + b"\0" + p.read_bytes() + b"\0")
    for n in FREEZE_SCRIPTS:
        p = Path(repo) / "experiments" / n
        h.update(b"experiments/" + n.encode() + b"\0" + (p.read_bytes() if p.exists() else b"<missing>") + b"\0")
    return h.hexdigest()


# ----------------------------------------------------------------------------- freeze guard
def _git(repo: Path, *args: str) -> subprocess.CompletedProcess | None:
    try:
        return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return None


def git_dirty_paths(repo: Path = X.REPO_ROOT) -> list[str] | None:
    """Uncommitted/untracked paths outside results/ (None if git is unavailable)."""
    r = _git(Path(repo), "status", "--porcelain", "--", ".", ":(exclude)results")
    if r is None or r.returncode != 0:
        return None
    return [ln[3:] for ln in r.stdout.decode().splitlines() if ln.strip()]


def _allowed_after_freeze(path: str) -> bool:
    return any(path == a or (a.endswith("/") and path.startswith(a)) for a in FREEZE_ALLOWED_AFTER)


def _check_frozen_file(fp: Path, repo: Path) -> dict:
    """FROZEN.json must be tracked and byte-identical to its HEAD version; returns it parsed."""
    try:
        rel = fp.resolve().relative_to(Path(repo).resolve()).as_posix()
    except ValueError:
        raise PermissionError(f"{fp} is not inside the repository {repo}") from None
    r = _git(repo, "ls-files", "--error-unmatch", "--", rel)
    if r is None or r.returncode != 0:
        raise PermissionError(f"{rel} is not tracked by git (git ls-files --error-unmatch failed); commit it")
    r = _git(repo, "show", f"HEAD:{rel}")
    if r is None or r.returncode != 0:
        raise PermissionError(f"{rel} is not in HEAD; commit it")
    if r.stdout != fp.read_bytes():
        raise PermissionError(f"{rel} differs from its committed HEAD version")
    try:
        return json.loads(r.stdout.decode())
    except json.JSONDecodeError as e:
        raise PermissionError(f"cannot parse {rel}: {e}") from e


def _check_frozen_commit(frozen: Mapping, repo: Path) -> tuple[str, str]:
    """The frozen code commit must be HEAD, or an ancestor of HEAD whose diff to HEAD touches only
    FREEZE_ALLOWED_AFTER paths. Returns (frozen commit, HEAD), both full shas."""
    commit = frozen.get("git_commit")
    if not commit or not isinstance(commit, str):
        raise PermissionError("FROZEN.json has no \"git_commit\" (the commit of the frozen code)")
    r = _git(repo, "rev-parse", "--verify", f"{commit}^{{commit}}")
    if r is None or r.returncode != 0:
        raise PermissionError(f"FROZEN.json git_commit {commit!r} is not a commit of this repository")
    full = r.stdout.decode().strip()
    r = _git(repo, "rev-parse", "HEAD")
    if r is None or r.returncode != 0:
        raise PermissionError("cannot determine HEAD")
    head = r.stdout.decode().strip()
    if full != head:
        r = _git(repo, "merge-base", "--is-ancestor", full, head)
        if r is None or r.returncode != 0:
            raise PermissionError(f"frozen commit {full[:12]} is not an ancestor of HEAD {head[:12]}")
        r = _git(repo, "diff", "--name-only", full, head)
        if r is None or r.returncode != 0:
            raise PermissionError("cannot diff the frozen commit against HEAD")
        bad = [p for p in r.stdout.decode().splitlines() if p and not _allowed_after_freeze(p)]
        if bad:
            raise PermissionError(f"files changed since the frozen commit {full[:12]}: {bad[:10]}")
    return full, head


def freeze_guard(sw: Sweep, *, main_flag: bool, frozen_path: Path = FROZEN_PATH,
                 dirty_fn: Callable[[], list[str] | None] | None = None, repo: Path = X.REPO_ROOT,
                 code_hash_fn: Callable[[], str] = freeze_code_hash) -> dict:
    """Decide whether ``sw`` may run. Returns {"main": bool, "sweep_hash": str, ...} or raises
    PermissionError. Rules (procedure in experiments/run_sweep.py):

    * seeds must be all pilot seeds or all main seeds (no mixing, nothing else);
    * pilot seeds: allowed without --main (--main is refused, to avoid a mislabelled run), and the
      sweep must write and read data only under ``results/pilot/`` (never ``results/main``);
    * main seeds require ALL of: ``--main``; an output outside ``pilot/``; ``frozen_path`` tracked by
      git and byte-identical to its HEAD version; it lists this sweep's hash under "sweep_hashes";
      its "compute_source_sha256" equals ``freeze_code_hash()`` now; its "git_commit" is HEAD or an
      ancestor whose diff to HEAD touches only ``FREEZE_ALLOWED_AFTER`` paths; and the git working
      tree (outside results/) is clean.
    """
    seeds = set(sw.seeds)
    h = sweep_hash(sw)
    is_main = bool(seeds & set(C.MAIN_SEEDS))
    if is_main and not seeds <= set(C.MAIN_SEEDS):
        raise PermissionError("a sweep must not mix main seeds with other seeds")
    if not is_main:
        if not seeds <= set(C.PILOT_SEEDS):
            raise PermissionError(f"seeds {sorted(seeds - set(C.PILOT_SEEDS))} are neither pilot nor main seeds")
        if main_flag:
            raise PermissionError("--main given for a pilot-seed sweep")
        for loc in (sw.out, sw.data_source):
            if not loc.startswith(PILOT_OUT_PREFIX):
                raise PermissionError(f"pilot-seed sweep {sw.name!r} uses results/{loc}; pilot sweeps must stay "
                                      f"under results/{PILOT_OUT_PREFIX}")
        return {"main": False, "sweep_hash": h}
    if not main_flag:
        raise PermissionError(f"sweep {sw.name!r} uses main seeds; refusing without --main "
                              "(and a committed configs/FROZEN.json listing its hash and code)")
    for loc in (sw.out, sw.data_source):
        if loc.startswith(PILOT_OUT_PREFIX):
            raise PermissionError(f"main-seed sweep {sw.name!r} must not use results/{loc}")
    fp = Path(frozen_path)
    if not fp.exists():
        raise PermissionError(f"{fp} does not exist: the configuration has not been frozen")
    repo = Path(repo)
    frozen = _check_frozen_file(fp, repo)
    if h not in _frozen_hashes(frozen):
        raise PermissionError(f"sweep hash {h} of {sw.name!r} is not listed in {fp}; the config or code "
                              "defaults changed after the freeze")
    code = code_hash_fn()
    if frozen.get("compute_source_sha256") != code:
        raise PermissionError(f"code hash {code[:12]} (package + experiments/{{{','.join(FREEZE_SCRIPTS)}}}) does not "
                              f"match FROZEN.json compute_source_sha256 "
                              f"{str(frozen.get('compute_source_sha256'))[:12]}: the code changed after the freeze")
    commit, head = _check_frozen_commit(frozen, repo)
    dirty = (dirty_fn or (lambda: git_dirty_paths(repo)))()
    if dirty is None:
        raise PermissionError("cannot determine git status; main-seed runs need a clean committed tree")
    if dirty:
        raise PermissionError(f"git working tree is not clean (outside results/): {dirty[:10]}")
    return {"main": True, "sweep_hash": h, "frozen_file": str(fp), "frozen": frozen,
            "freeze_code_sha256": code, "frozen_git_commit": commit, "head": head}


# ----------------------------------------------------------------------------- atomic IO
def atomic_write_text(path: str | Path, text: str) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.tmp-{os.getpid()}")
    with open(tmp, "w") as fh:
        fh.write(text)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, path)


def atomic_write_json(obj: Any, path: str | Path, indent: int | None = 1) -> None:
    atomic_write_text(path, json.dumps(X.json_safe(obj), indent=indent, allow_nan=False) + "\n")


def atomic_savez(path: str | Path, **arrays: np.ndarray) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.stem}.tmp-{os.getpid()}.npz")
    np.savez_compressed(tmp, **arrays)
    os.replace(tmp, path)


def read_json(path: str | Path) -> Any:
    return json.loads(Path(path).read_text())


def file_sha256(path: str | Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


@contextmanager
def staged_dir(final: str | Path, marker: str) -> Iterator[Path]:
    """Write a whole output directory into a temp sibling, then swap it in (no stale files survive a
    rerun). An existing ``final`` is replaced only if it holds ``marker`` (i.e. it is a previous
    output of the same kind) and contains nothing but files and a ``tables`` subdirectory; anything
    else is refused so a mistyped --out can never delete unrelated results."""
    final = Path(final)
    if final.exists():
        kids = list(final.iterdir())
        if kids and not (final / marker).exists():
            raise PermissionError(f"{final} exists and is not a previous output (no {marker}); refusing to replace it")
        bad = [k.name for k in kids if k.is_dir() and k.name != "tables"]
        if bad:
            raise PermissionError(f"{final} contains unexpected subdirectories {bad}; refusing to replace it")
    final.parent.mkdir(parents=True, exist_ok=True)
    tmp = final.with_name(f".{final.name}.tmp-{os.getpid()}")
    if tmp.exists():
        shutil.rmtree(tmp)
    tmp.mkdir()
    try:
        yield tmp
    except BaseException:
        shutil.rmtree(tmp, ignore_errors=True)
        raise
    old = final.with_name(f".{final.name}.old-{os.getpid()}")
    if final.exists():
        os.replace(final, old)
    os.replace(tmp, final)
    if old.exists():
        shutil.rmtree(old)


# ----------------------------------------------------------------------------- datasets
def _arrays(obj: Any, prefix: str = "") -> list[tuple[str, np.ndarray]]:
    out = []
    for fl in dataclasses.fields(obj):
        v = getattr(obj, fl.name)
        if dataclasses.is_dataclass(v):
            out += _arrays(v, f"{prefix}{fl.name}.")
        else:
            out.append((f"{prefix}{fl.name}", np.asarray(v)))
    return out


def sim_hash(sim: D.SimResult) -> str:
    """sha256 over every array of the SimResult (name, dtype, shape, bytes). Equal before/after npz."""
    h = hashlib.sha256()
    for part in X.RAW_PARTS:
        for name, a in _arrays(getattr(sim, part), f"{part}."):
            a = np.ascontiguousarray(a)
            h.update(f"{name}|{a.dtype.str}|{a.shape}|".encode())
            h.update(a.tobytes())
    return h.hexdigest()


def raw_data_dir(out: str, did: str, root: str | Path) -> Path:
    X.sweep_dir(out, Path(root))
    return Path(root) / "raw" / out / "data" / did


def dataset_record_path(out: str, did: str, root: str | Path) -> Path:
    return Path(root) / "raw" / out / "datasets" / f"{did}.json"


def unit_path(out: str, fid: str, root: str | Path) -> Path:
    return Path(root) / "raw" / out / "units" / f"{fid}.json"


def profile_paths(out: str, pid: str, root: str | Path) -> tuple[Path, Path]:
    d = Path(root) / "raw" / out / "profiles"
    return d / f"{pid}.json", d / f"{pid}.npz"


def save_raw_atomic(sim: D.SimResult, d: Path, meta: dict) -> None:
    """Write the five npz parts + meta.json into a temp dir, then rename it into place."""
    d = Path(d)
    d.parent.mkdir(parents=True, exist_ok=True)
    tmp = d.with_name(f".{d.name}.tmp-{os.getpid()}")
    if tmp.exists():
        shutil.rmtree(tmp)
    tmp.mkdir()
    for part in X.RAW_PARTS:
        D.save_npz(getattr(sim, part), tmp / f"{part}.npz")
    (tmp / "meta.json").write_text(json.dumps(X.json_safe(meta), indent=1) + "\n")
    if d.exists():
        shutil.rmtree(d)
    os.replace(tmp, d)


def raw_meta_ok(d: Path, unit: C.UnitConfig, key: str) -> dict | None:
    """meta.json of a complete raw dataset matching this unit config and resume key, else None."""
    mp = Path(d) / "meta.json"
    if not mp.exists():
        return None
    try:
        meta = read_json(mp)
    except (OSError, json.JSONDecodeError):
        return None
    if meta.get("unit_config_hash") != C.config_hash(unit) or meta.get("resume_key") != key:
        return None
    return meta


def load_raw_dir(d: Path) -> D.SimResult:
    return D.SimResult(**{part: D.load_npz(X._RAW_CLASSES[part], Path(d) / f"{part}.npz") for part in X.RAW_PARTS})


def load_verified_raw(d: Path, expected_hash: str) -> D.SimResult:
    """Load raw arrays and refuse (DataIntegrityError) unless they hash to ``expected_hash``."""
    sim = load_raw_dir(d)
    h = sim_hash(sim)
    if not expected_hash or h != expected_hash:
        raise DataIntegrityError(f"raw dataset {d} hashes to {h[:12]} but {str(expected_hash)[:12] or '(none)'} was "
                                 "recorded when it was written; refusing to use it (delete the directory to "
                                 "regenerate it, then rerun)")
    return sim


def feature_gap_shift(sim: D.SimResult, thirds: Sequence[Sequence[int]]) -> dict:
    """Evaluation-only quantity for the directional-bias projection (DESIGN §6.5).

    g_n = psi_n[a*_n] - (b_n mu_comp,n + (1 - b_n) mu_nov,n) with a*_n = argmax_a theta*.psi_n[a] and b_n
    the TRUE belief, so Delta(theta, b_n, s_n) at the true argmax = theta . g_n. Means over eligible
    training decisions in the first third of rounds (early) and the last third (late)."""
    f = sim.train.features
    el = np.asarray(f.eligible, dtype=bool)
    ts = np.asarray(sim.truth.theta_star, dtype=np.float64)
    a = model.greedy_action(ts, f.psi, f.action_mask)
    b = np.asarray(sim.truth.belief_train, dtype=np.float64)[f.episode]
    g = f.psi[np.arange(f.n), a] - (b[:, None] * f.mu_comp + (1.0 - b[:, None]) * f.mu_nov)
    early = el & np.isin(f.round, np.asarray(thirds[0]))
    late = el & np.isin(f.round, np.asarray(thirds[-1]))
    ge, gl = g[early].mean(axis=0), g[late].mean(axis=0)
    return {"early": ge.tolist(), "late": gl.tolist(), "shift": (gl - ge).tolist(),
            "n_early": int(early.sum()), "n_late": int(late.sum())}


def episode_digests(sim: D.SimResult) -> list[str]:
    """Short digest per training episode of (states, executed actions, I, eligibility, outcome): equal
    digests across two conditions of a seed mean the episode was identical."""
    f, tr, trc = sim.train.features, sim.train, sim.trace
    ep = np.asarray(f.episode)
    bounds = np.searchsorted(ep, np.arange(tr.n_episodes + 1))
    out = []
    for k in range(tr.n_episodes):
        lo, hi = bounds[k], bounds[k + 1]
        h = hashlib.sha1()
        for arr in (trc.state[lo:hi], trc.a_exec[lo:hi], tr.I[lo:hi], f.eligible[lo:hi]):
            h.update(np.ascontiguousarray(arr).tobytes())
        h.update(bytes([int(tr.outcome[k])]))
        out.append(h.hexdigest()[:12])
    return out


def round_stats(sim: D.SimResult, checkpoint_weights: Sequence[float] | None = None) -> list[dict]:
    """Per checkpoint round: decision counts, eligible intervention rate (all / ordinary / probe
    episodes), success rate and mean true belief.

    Executed vs autonomous success (DESIGN §0 condition 3; evaluation only): ``success_rate`` is the
    EXECUTED outcome the supervisor saw (human assistance included); ``autonomous_success_rate`` is
    the robot-only counterfactual of the same episodes (``trace.ep_autonomous_success``);
    ``rescued_frac`` = P(executed = 1 and autonomous = 0), ``harmed_frac`` = P(executed = 0 and
    autonomous = 1). ``*_ordinary`` restrict to non-probe episodes, which run the round's checkpoint
    policy with weight ``checkpoint_weight`` = w_k (probe episodes run the fixed probe weight)."""
    f, tr = sim.train.features, sim.train
    el = np.asarray(f.eligible, dtype=bool)
    I = np.asarray(tr.I, dtype=np.float64)
    b = np.asarray(sim.truth.belief_train, dtype=np.float64)
    o = np.asarray(tr.outcome, dtype=bool)
    au = np.asarray(sim.trace.ep_autonomous_success, dtype=bool)
    ordinary = ~np.asarray(tr.ep_is_probe, dtype=bool)
    out = []
    for r in range(tr.n_rounds):
        m = f.round == r
        mo, mp = m & ~f.is_probe, m & f.is_probe
        er = np.asarray(tr.ep_round) == r
        eo = er & ordinary

        def rate(mask):
            mm = mask & el
            return float(I[mm].mean()) if mm.any() else float("nan")

        def frac(v, mask):
            return float(np.mean(v[mask])) if mask.any() else float("nan")

        out.append({"round": r, "n_decisions": int(m.sum()), "n_eligible": int((m & el).sum()),
                    "intervention_rate": rate(m), "intervention_rate_ordinary": rate(mo),
                    "intervention_rate_probe": rate(mp), "success_rate": float(np.mean(tr.outcome[er])),
                    "mean_true_belief": float(np.mean(b[er])),
                    "checkpoint_weight": None if checkpoint_weights is None else float(checkpoint_weights[r]),
                    "n_episodes": int(er.sum()), "n_ordinary_episodes": int(eo.sum()),
                    "autonomous_success_rate": frac(au, er), "rescued_frac": frac(o & ~au, er),
                    "harmed_frac": frac(~o & au, er), "success_rate_ordinary": frac(o, eo),
                    "autonomous_success_rate_ordinary": frac(au, eo), "rescued_frac_ordinary": frac(o & ~au, eo),
                    "harmed_frac_ordinary": frac(~o & au, eo)})
    return out


def matched_prefix_stats(sim: D.SimResult) -> list[dict]:
    """Model-free H2 companion (DESIGN §6.2): intervention rates on the matched probe prefix, by
    probe round (rank 0, 1, 2 = the probe rounds in time order). Empty without probes.

    Probe slot j uses the same initial state and robot uniforms in every probe round, so its
    trajectory is identical across rounds up to and including its first intervention
    (``trace.matched_prefix``). Per round:
      * prefix_rate: interventions / eligible decisions over that round's own matched prefix (a
        discrete hazard: the prefix ends at the first intervention);
      * common_rate: the same over the COMMON prefix, i.e. steps t < m_j = min over probe rounds of
        slot j's prefix length, where the states are identical in every probe round, so differences
        between rounds reflect the supervisor only (belief and supervisor noise);
      * mean_true_belief over the round's probe episodes (evaluation-only context)."""
    f, tr, trc = sim.train.features, sim.train, sim.trace
    ep_probe = np.asarray(tr.ep_is_probe, dtype=bool)
    if not ep_probe.any():
        return []
    el = np.asarray(f.eligible, dtype=bool)
    I = np.asarray(tr.I, dtype=np.int64)
    mp = np.asarray(trc.matched_prefix, dtype=bool)
    ep = np.asarray(f.episode, dtype=np.int64)
    t = np.asarray(f.t, dtype=np.int64)
    b = np.asarray(sim.truth.belief_train, dtype=np.float64)
    ep_round = np.asarray(tr.ep_round, dtype=np.int64)
    probe_eps = np.flatnonzero(ep_probe)
    rounds = sorted({int(r) for r in ep_round[probe_eps]})
    slot: dict[int, int] = {}
    for r in rounds:
        for j, e in enumerate(sorted(int(e) for e in probe_eps[ep_round[probe_eps] == r])):
            slot[e] = j
    plen = {e: int(np.sum(mp & (ep == e))) for e in slot}
    n_slots = max(slot.values()) + 1
    common = {j: min(plen[e] for e, jj in slot.items() if jj == j) for j in range(n_slots)}
    m_of_dec = np.full(ep.shape, -1, dtype=np.int64)
    for e, j in slot.items():
        m_of_dec[ep == e] = common[j]
    out = []
    for k, r in enumerate(rounds):
        eps_r = [e for e in slot if ep_round[e] == r]
        in_r = np.isin(ep, eps_r)
        pre = mp & el & in_r
        com = pre & (t < m_of_dec)
        n_int_ep = sum(bool(np.any(I[mp & (ep == e)] == 1)) for e in eps_r)
        out.append({"probe_rank": k, "round": r, "n_probe_episodes": len(eps_r),
                    "n_prefix_decisions": int(pre.sum()), "n_prefix_interventions": int(I[pre].sum()),
                    "prefix_rate": float(I[pre].mean()) if pre.any() else float("nan"),
                    "n_episodes_intervened": int(n_int_ep),
                    "n_common_decisions": int(com.sum()), "n_common_interventions": int(I[com].sum()),
                    "common_rate": float(I[com].mean()) if com.any() else float("nan"),
                    "mean_true_belief": float(np.mean(b[eps_r]))})
    return out


def dataset_record(task: DataTask, sim: D.SimResult, dhash: str, source: str, secs: float) -> dict:
    tr = sim.train
    return {
        "data_id": task.data_id, "cell": task.cell, "seed": int(task.unit.seed),
        "master_entropy": int(task.unit.master_entropy), "config_hash": C.config_hash(task.unit),
        "cell_hash": X.cell_hash(task.unit), "data_hash": dhash, "data_source": source,
        "unit_config": C.to_dict(task.unit), "summary": X.data_summary(sim),
        "belief_true": np.asarray(sim.truth.belief_train, dtype=np.float64).tolist(),
        "outcome": np.asarray(tr.outcome, dtype=int).tolist(),
        "ep_is_probe": np.asarray(tr.ep_is_probe, dtype=bool).tolist(),
        "ep_round": np.asarray(tr.ep_round, dtype=int).tolist(),
        "ep_n_interventions": np.asarray(sim.trace.ep_n_interventions, dtype=int).tolist(),
        "ep_budget_hit": np.asarray(sim.trace.ep_budget_hit, dtype=bool).tolist(),
        "ep_autonomous_success": np.asarray(sim.trace.ep_autonomous_success, dtype=bool).tolist(),
        "episode_digest": episode_digests(sim),
        "round_stats": round_stats(sim, task.unit.env.checkpoint_weights),
        "matched_prefix": matched_prefix_stats(sim),
        "feature_gap": feature_gap_shift(sim, task.unit.protocol.thirds),
        "data_seconds": secs,
    }


def obtain_dataset(task: DataTask, key: str) -> tuple[D.SimResult, Path, str, str]:
    """(sim, raw dir, data_hash, how) for a dataset: reuse valid raw data from ``data_source``, else
    from the sweep's own raw dir, else simulate and save under the own raw dir. Reused arrays are
    re-hashed and refused (DataIntegrityError) if they differ from their meta.json."""
    cands = [raw_data_dir(task.data_source, task.data_id, task.root)]
    own = raw_data_dir(task.out, task.data_id, task.root)
    if own not in cands:
        cands.append(own)
    for d in cands:
        meta = raw_meta_ok(d, task.unit, key)
        if meta is None:
            continue
        sim = load_verified_raw(d, meta.get("data_hash", ""))
        return sim, d, meta["data_hash"], f"loaded:{d.relative_to(Path(task.root))}"
    if task.unit.seed in C.MAIN_SEEDS and not task.allow_main_seeds:
        raise PermissionError(f"seed {task.unit.seed} is a main seed (freeze guard not passed)")
    sim = simulate(task.unit)
    h = sim_hash(sim)
    meta = {"data_id": task.data_id, "unit_config_hash": C.config_hash(task.unit), "resume_key": key,
            "compute_source_sha256": compute_source_hash(), "numpy": np.__version__, "scipy": scipy.__version__,
            "data_hash": h, "created_utc": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    save_raw_atomic(sim, own, meta)
    return sim, own, h, "simulated"


def run_data_task(task: DataTask) -> dict:
    """Worker: make sure the dataset exists (raw) and its record is written. Returns the record.
    The skip path re-hashes the raw arrays (refused on mismatch)."""
    key = resume_key()
    rp = dataset_record_path(task.out, task.data_id, task.root)
    if rp.exists():
        try:
            rec = read_json(rp)
        except (OSError, json.JSONDecodeError):
            rec = None
        if rec is not None and rec.get("config_hash") == C.config_hash(task.unit) and rec.get("resume_key") == key:
            d = Path(task.root) / rec["raw_dir"]
            meta = raw_meta_ok(d, task.unit, key)
            if meta is not None and meta.get("data_hash") == rec.get("data_hash"):
                load_verified_raw(d, rec["data_hash"])
                rec["skipped"] = True
                return rec
    t0 = time.perf_counter()
    sim, d, h, how = obtain_dataset(task, key)
    rec = dataset_record(task, sim, h, how, time.perf_counter() - t0)
    rec["raw_dir"] = str(d.relative_to(Path(task.root)))
    rec["resume_key"] = key
    atomic_write_json(rec, rp)
    rec["skipped"] = False
    return rec


# ----------------------------------------------------------------------------- fits
def fisher_se(fisher: dict) -> dict:
    """Standard errors from the observed information of the unpenalised NLL (frozen argmax piece),
    as in experiments/validate_inference.py: theta SE in degrees (tangent block) and b, b0, alpha."""
    H = np.asarray(fisher["matrix"], dtype=np.float64)
    names = list(fisher["names"])
    out = {"fisher_min_eig": float("nan"), "theta_se_deg": float("nan"), "se_b": float("nan"),
           "se_b0": float("nan"), "se_alpha": float("nan")}
    if H.size == 0 or not np.all(np.isfinite(H)):
        return out
    ev = np.linalg.eigvalsh(H)
    out["fisher_min_eig"] = float(ev[0])
    if ev[0] > 0:
        Hi = np.linalg.inv(H)
        out["theta_se_deg"] = float(np.degrees(np.sqrt(Hi[0, 0] + Hi[1, 1])))
        for k in ("b", "b0", "alpha"):
            if k in names:
                i = names.index(k)
                out[f"se_{k}"] = float(np.sqrt(Hi[i, i]))
    return out


def fit_extras(est: str, fit: dict, sim: D.SimResult) -> dict:
    """Evaluation-only per-fit extras: Fisher SEs, fitted-vs-true belief-path RMSE over eligible
    decisions, and the alpha_hat == 0 ('C collapsed to A') flag."""
    p = fit["params"]
    bt = np.asarray(sim.truth.belief_train, dtype=np.float64)
    out = np.asarray(sim.train.outcome, dtype=np.float64)
    if est in ("A", "B"):
        path = np.full(bt.shape, float(p["b"]))
    elif est == "C":
        path = model.recency_path(float(p["b0"]), float(p["alpha"]), out)
    else:
        path = bt
    f = sim.train.features
    ep = np.asarray(f.episode)[np.asarray(f.eligible, dtype=bool)]
    ex = {"belief_path_rmse_dec": float(np.sqrt(np.mean((path[ep] - bt[ep]) ** 2))) if ep.size else float("nan"),
          "alpha_hat_zero": bool(est == "C" and float(p["alpha"]) <= 1e-8),
          **fisher_se(fit["diagnostics"]["fisher"])}
    return ex


def _raw_for(task: FitTask | ProfileTask, key: str) -> tuple[D.SimResult, dict]:
    """Verified raw dataset of a fit/profile task: meta must match the unit and resume key, the hash
    must be the one the data phase verified, and the arrays must re-hash to it."""
    d = Path(task.root) / task.raw_path
    meta = raw_meta_ok(d, task.unit, key)
    if meta is None:
        raise DataIntegrityError(f"raw dataset {d} missing or stale (unit config / resume key) for {task.data_id}")
    if task.data_hash and meta.get("data_hash") != task.data_hash:
        raise DataIntegrityError(f"raw dataset {d} changed since the data phase ({str(meta.get('data_hash'))[:12]} "
                                 f"vs {task.data_hash[:12]})")
    return load_verified_raw(d, meta.get("data_hash", "")), meta


def run_fit_task(task: FitTask) -> dict:
    """Worker: fit one fit group on one saved dataset; skip if the unit file exists with the same
    job hash, resume key and dataset hash. Raw arrays are re-hashed before fitting (refused on
    mismatch). Returns a small status dict (rows are collected from disk later)."""
    key = resume_key()
    jh = job_hash(task.unit, task.est_cfg, task.estimators, task.assumed)
    up = unit_path(task.out, task.fit_id, task.root)
    if up.exists() and task.data_hash:
        try:
            prev = read_json(up)
        except (OSError, json.JSONDecodeError):
            prev = None
        if (prev is not None and prev.get("job_hash") == jh and prev.get("resume_key") == key
                and prev.get("data_hash") == task.data_hash):
            return {"fit_id": task.fit_id, "skipped": True, "seconds": 0.0}
    t0 = time.perf_counter()
    sim, meta = _raw_for(task, key)
    t_load = time.perf_counter() - t0
    res = X.fit_and_evaluate(task.unit, sim, task.est_cfg, task.estimators, task.assumed,
                             allow_main_seeds=task.allow_main_seeds)
    if res["unit_id"] != task.fit_id:
        raise RuntimeError("fit id mismatch")
    for row in res["rows"]:
        ex = fit_extras(row["estimator"], res["fits"][row["estimator"]], sim)
        row.update(X.json_safe(ex))
        row.update({"data_id": task.data_id, "data_hash": meta["data_hash"],
                    "master_entropy": int(task.unit.master_entropy), "n_starts": task.est_cfg.n_starts,
                    "sigma_gamma": task.est_cfg.sigma_gamma, "tau": task.est_cfg.tau})
    res.update({"job_hash": jh, "resume_key": key, "compute_source_sha256": compute_source_hash(),
                "data_id": task.data_id, "data_hash": meta["data_hash"], "fit_name_at_creation": task.fit_name})
    res["timing"]["load_s"] = t_load
    atomic_write_json(res, up)
    return {"fit_id": task.fit_id, "skipped": False, "seconds": time.perf_counter() - t0}


# ----------------------------------------------------------------------------- profiles
def profile_job_hash(task: ProfileTask) -> str:
    return X.dict_hash({"fit_job_hash": job_hash(task.unit, task.est_cfg, task.estimators, task.assumed),
                        "estimator": task.estimator, "b0_grid": list(task.b0_grid),
                        "alpha_grid": list(task.alpha_grid)})


def _cell_weights(g: np.ndarray) -> np.ndarray:
    """Width of the grid cell around each point (half-cells at the edges) for region areas."""
    mid = np.r_[g[0], 0.5 * (g[1:] + g[:-1]), g[-1]]
    return np.diff(mid)


def profile_optimisation_checks(nll: np.ndarray, success: np.ndarray, b0_grid: np.ndarray, alpha_grid: np.ndarray,
                                fit_nll: float, fit_b0: float, fit_alpha: float, cfg: C.EstimatorConfig) -> dict:
    """Grid-minimum vs fitted-NLL check and per-grid optimiser success (DESIGN §6.6).

    The profile value at a grid point is the NLL minimised over theta with (b0, alpha) fixed, WITHOUT
    the belief prior (constant at a fixed point, so it does not affect theta). The fit minimises
    NLL + prior(b0, alpha) (weak N(0.5, 1) per belief parameter, <= 0.125 nats each) over the
    continuous box. Hence, if the fit is the global optimum, every grid point g satisfies
    NLL_g + prior_g >= NLL_fit + prior_fit, i.e. ``grid_min_minus_fit_nll`` >= ``prior_offset`` =
    prior_fit - prior(grid NLL argmin), which can be negative (down to -0.25 nats). The prior-corrected
    gap ``penalised_gap_at_grid_min`` = grid_min_minus_fit_nll - prior_offset must be >= -1e-6;
    ``penalised_gap_min`` is the same over every grid point. A value below -1e-6 means the grid found
    a lower penalised objective than the selected fit (``grid_below_fit``)."""
    nll = np.asarray(nll, dtype=np.float64)
    pri = dg.belief_prior_value(b0_grid[:, None], alpha_grid[None, :], cfg)
    fit_pri = float(dg.belief_prior_value(fit_b0, fit_alpha, cfg))
    i, j = np.unravel_index(int(np.argmin(nll)), nll.shape)
    pen = nll + pri - (fit_nll + fit_pri)
    k = np.unravel_index(int(np.argmin(pen)), pen.shape)
    gap = float(nll[i, j] - fit_nll)
    off = float(fit_pri - pri[i, j])
    return {"grid_min_minus_fit_nll": gap, "fit_belief_prior": fit_pri, "grid_min_belief_prior": float(pri[i, j]),
            "prior_offset": off, "penalised_gap_at_grid_min": gap - off,
            "penalised_gap_min": float(pen[k]), "penalised_gap_argmin": {"b0": float(b0_grid[k[0]]),
                                                                        "alpha": float(alpha_grid[k[1]])},
            "grid_below_fit": bool(float(pen[k]) < -1e-6),
            "frac_success": float(np.mean(success)), "n_grid_points": int(nll.size)}


def run_profile_task(task: ProfileTask) -> dict:
    """Worker: profile NLL of ``task.estimator`` (C) over the (b0, alpha) grid on one saved dataset,
    theta re-optimised at each point from several starts (``dg.profile_nll_continuation``: the saved
    fit's theta, Fibonacci-start seeding at the check points, then neighbour continuation until no
    untried start is left), plus the fit's observed-Fisher SEs, an independent final nuisance check
    (``dg.profile_nuisance_check`` with ``dg.NUISANCE_FINAL_N_DIRS`` other Fibonacci starts at a
    deterministic subset of the final surface's grid points; reporting only) and the
    grid-vs-fit checks (``profile_optimisation_checks``). Skips when the saved profile has the same job
    hash, resume key and dataset hash. Writes raw/<out>/profiles/<prof_id>.npz (full grid, checked
    points and their improvements) and .json (summary)."""
    if task.unit.seed in C.MAIN_SEEDS and not task.allow_main_seeds:
        raise PermissionError(f"seed {task.unit.seed} is a main seed (freeze guard not passed)")
    key = resume_key()
    pj = profile_job_hash(task)
    jp, npz = profile_paths(task.out, task.prof_id, task.root)
    if jp.exists() and npz.exists() and task.data_hash:
        try:
            prev = read_json(jp)
        except (OSError, json.JSONDecodeError):
            prev = None
        if (prev is not None and prev.get("profile_job_hash") == pj and prev.get("resume_key") == key
                and prev.get("data_hash") == task.data_hash):
            return {"prof_id": task.prof_id, "skipped": True, "seconds": 0.0}
    t0 = time.perf_counter()
    sim, meta = _raw_for(task, key)
    res = read_json(unit_path(task.out, task.fit_id, task.root))
    if (res.get("job_hash") != job_hash(task.unit, task.est_cfg, task.estimators, task.assumed)
            or res.get("data_hash") != meta["data_hash"] or res.get("resume_key") != key):
        raise ProvenanceError(f"fit {task.fit_id} is stale or was fitted on other data; rerun the fit stage")
    fit = res["fits"][task.estimator]
    b0g, ag = np.asarray(task.b0_grid, dtype=np.float64), np.asarray(task.alpha_grid, dtype=np.float64)
    g = dg.profile_nll_continuation(sim.train, float(fit["beta_assumed"]), float(fit["c_assumed"]), task.est_cfg,
                                    b0g, ag, np.asarray(fit["theta"], dtype=np.float64))
    nll = np.asarray(g["nll"], dtype=np.float64)
    dev = 2.0 * (nll - nll.min())
    i, j = np.unravel_index(int(np.argmin(nll)), nll.shape)
    t_grid = time.perf_counter() - t0
    nc = dg.profile_nuisance_check(sim.train, float(fit["beta_assumed"]), float(fit["c_assumed"]), task.est_cfg,
                                   b0g, ag, nll, n_dirs=dg.NUISANCE_FINAL_N_DIRS)
    t_check = time.perf_counter() - t0 - t_grid
    checks = profile_optimisation_checks(nll, np.asarray(g["success"], dtype=bool), b0g, ag, float(fit["nll"]),
                                         float(fit["params"]["b0"]), float(fit["params"]["alpha"]), task.est_cfg)
    checks["nuisance"] = {k: v for k, v in nc.items() if k not in ("points", "improvement")}
    checks["refinement"] = g["refinement"]
    checks["seconds_load_and_grid"], checks["seconds_nuisance_check"] = t_grid, t_check
    w = np.outer(_cell_weights(b0g), _cell_weights(ag))
    fisher = fit["diagnostics"]["fisher"]
    eff = fisher.get("belief_efficient")
    effa = None if eff is None else np.asarray(eff, dtype=np.float64)
    s = task.unit.supervisor
    rec = {
        "prof_id": task.prof_id, "cell": task.cell, "seed": int(task.unit.seed), "data_id": task.data_id,
        "fit_id": task.fit_id, "estimator": task.estimator, "probes": bool(task.unit.protocol.probes),
        "profile_job_hash": pj, "resume_key": key, "data_hash": meta["data_hash"],
        "b0_grid": b0g.tolist(), "alpha_grid": ag.tolist(), "n_eligible": int(g["n_eligible"]),
        "fit": {"theta": fit["theta"], "b0": fit["params"]["b0"], "alpha": fit["params"]["alpha"],
                "nll": float(fit["nll"]), "converged": bool(fit["converged"])},
        "grid_min_nll": float(nll.min()), "grid_min_minus_fit_nll": float(nll.min() - float(fit["nll"])),
        "argmin_b0": float(b0g[i]), "argmin_alpha": float(ag[j]),
        "profile_alpha_dev": dev.min(axis=0).tolist(),     # min over b0 -> function of alpha
        "profile_b0_dev": dev.min(axis=1).tolist(),        # min over alpha -> function of b0
        "region95_n_points": int(np.sum(dev <= CHI2_2)), "region95_area": float(np.sum(w[dev <= CHI2_2])),
        "frac_success": float(np.mean(g["success"])),
        "optimisation_checks": checks,
        "fisher": {**fisher_se(fisher),
                   "belief_eff_eigvals": (np.linalg.eigvalsh(0.5 * (effa + effa.T)).tolist() if effa is not None
                                          else None),
                   "belief_eff_det": float(np.linalg.det(effa)) if effa is not None else None},
        # generator truth, read from the saved unit config (evaluation/plotting only; none for betabern)
        "truth": ({"alpha": float(s.alpha), "b0": float(s.b0)} if s.kind == "recency" else None),
        "supervisor_kind": s.kind,
        "seconds": time.perf_counter() - t0,
    }
    atomic_savez(npz, b0_grid=b0g, alpha_grid=ag, nll=nll, theta=np.asarray(g["theta"]),
                 success=np.asarray(g["success"]), nll_warm_start=np.asarray(g["nll_warm_start"]),
                 nuisance_points=nc["points"],
                 nuisance_improvement=nc["improvement"])
    atomic_write_json(rec, jp)
    return {"prof_id": task.prof_id, "skipped": False, "seconds": rec["seconds"]}


def collect_profiles(tasks: Sequence[ProfileTask], datasets: Mapping[str, str]) -> list[dict]:
    """Profile summaries of the planned tasks; each must be for the planned job and the dataset hash
    ``datasets[data_id]``."""
    out = []
    for t in tasks:
        jp, npz = profile_paths(t.out, t.prof_id, t.root)
        rec = read_json(jp)
        if rec.get("profile_job_hash") != profile_job_hash(t) or rec.get("data_hash") != datasets[t.data_id]:
            raise ProvenanceError(f"profile {t.prof_id} does not match its planned job / dataset")
        out.append(rec)
    return out


# ----------------------------------------------------------------------------- collection
def collect(sw: Sweep, fits: Sequence[FitTask], datas: Sequence[DataTask], root: Path | None = None) -> tuple[list[dict], list[dict]]:
    """(rows, dataset records) for the planned tasks, with sweep metadata (cell, roles, category,
    fit group, label) stamped from the CURRENT sweep definition. Every unit file must carry the job
    hash of its task and the data hash of its dataset record."""
    r = Path(root or X.DEFAULT_ROOT)
    recs = []
    hash_of = {}
    for d in datas:
        rec = read_json(dataset_record_path(d.out, d.data_id, r))
        rec["roles"] = list(sw.cell(d.cell).roles)
        hash_of[d.data_id] = rec["data_hash"]
        recs.append(rec)
    rows = []
    for t in fits:
        res = read_json(unit_path(t.out, t.fit_id, r))
        if res.get("job_hash") != job_hash(t.unit, t.est_cfg, t.estimators, t.assumed) \
                or res.get("data_hash") != hash_of[t.data_id]:
            raise ProvenanceError(f"unit file {t.fit_id} does not match its planned job or dataset hash")
        cell = sw.cell(t.cell)
        fs = sw.fit(t.fit_name)
        for row in res["rows"]:
            rows.append({"sweep": sw.name, "label": sw.label, "cell": t.cell, "roles": ";".join(cell.roles),
                         "fit_group": t.fit_name, "fit_category": row_category(cell.roles, fs, row["estimator"]),
                         **row})
    return rows, recs


# ----------------------------------------------------------------------------- provenance (analysis inputs)
OUTPUT_FILES: tuple[str, ...] = ("rows.json", "datasets.json", "rows.csv")
PROFILE_FILES: tuple[str, ...] = ("profiles.json",)


def _common_manifest_problems(man: Mapping, sw: Sweep, h: str, d: Path, files: Sequence[str],
                              frozen_path: Path) -> list[str]:
    p = []
    if man.get("sweep_hash_expanded_plan") != h:
        p.append(f"manifest sweep hash {str(man.get('sweep_hash_expanded_plan'))[:12]} != expanded-plan hash "
                 f"{h[:12]} of the config (results are stale or from another config)")
    for k, v in (("sweep", sw.name), ("out", sw.out), ("data_sweep", sw.data_sweep)):
        if man.get(k) != v:
            p.append(f"manifest {k} = {man.get(k)!r}, config has {v!r}")
    if list(man.get("seeds") or []) != list(sw.seeds):
        p.append(f"manifest seeds {man.get('seeds')} != config seeds {list(sw.seeds)}")
    rec = man.get("files") or {}
    for fn in files:
        if fn not in rec:
            p.append(f"manifest records no sha256 for {fn}")
        elif not (d / fn).exists():
            p.append(f"{d / fn} is missing")
        elif file_sha256(d / fn) != rec[fn]:
            p.append(f"{d / fn} was modified after the run that wrote the manifest")
    is_main = bool(set(sw.seeds) & set(C.MAIN_SEEDS))
    if is_main:
        if man.get("main_seeds") is not True:
            p.append("main-seed results without main_seeds=true in the manifest")
        if not man.get("frozen_file"):
            p.append("main-seed results without a frozen_file in the manifest")
        if man.get("git_dirty") is not False:
            p.append(f"main-seed results with git_dirty={man.get('git_dirty')!r}")
        try:
            frozen = read_frozen(frozen_path)
        except (OSError, json.JSONDecodeError) as e:
            frozen = None
            p.append(f"cannot read {frozen_path}: {e}")
        if frozen is None:
            p.append(f"{frozen_path} does not exist")
        else:
            if h not in _frozen_hashes(frozen):
                p.append("sweep hash not listed in FROZEN.json")
            if man.get("freeze_code_sha256") != frozen.get("compute_source_sha256"):
                p.append("manifest code hash != FROZEN.json compute_source_sha256")
    elif man.get("main_seeds") is not False:
        p.append("pilot results without main_seeds=false in the manifest")
    return p


def _raise(problems: list[str], what: str) -> None:
    if problems:
        raise ProvenanceError(f"{what}: REFUSING to analyse:\n  - " + "\n  - ".join(problems[:20]))


def _sample(s: Iterable, k: int = 3) -> list:
    return sorted(s, key=str)[:k]


def load_verified(sw: Sweep, root: Path | None = None, *, frozen_path: Path = FROZEN_PATH) -> dict:
    """Read results/<out>/{rows,datasets}.json after verifying them against the CURRENT config.

    Refuses (ProvenanceError) unless: manifest.json exists and its expanded-plan hash, name, out,
    data_sweep and seeds equal the config's; rows.json / datasets.json / rows.csv have the sha256
    the manifest recorded; the (data_id, fit_id, estimator) triples of the rows are exactly the
    planned set (``expand`` with the run's include_optional) with no duplicates and the planned fit
    group; the dataset records are exactly the planned data_ids with the data hashes the rows carry;
    and, for main seeds, the manifest says main_seeds, frozen_file and a clean tree, and FROZEN.json
    lists the hash and the code hash. Returns {"rows", "datasets", "manifest", "files", "sweep_hash"}."""
    d = X.sweep_dir(sw.out, root)
    mp = d / "manifest.json"
    if not mp.exists():
        raise ProvenanceError(f"{mp} is missing: sweep {sw.name!r} has not been run to completion")
    man = read_json(mp)
    h = sweep_hash(sw)
    _raise(_common_manifest_problems(man, sw, h, d, OUTPUT_FILES, Path(frozen_path)), f"results/{sw.out}")
    rows = read_json(d / "rows.json")
    ds = read_json(d / "datasets.json")
    datas, fits = expand(sw, include_optional=bool(man.get("include_optional", True)))
    p: list[str] = []
    expected = {(t.data_id, t.fit_id, e) for t in fits for e in t.estimators}
    got = [(r.get("data_id"), r.get("unit_id"), r.get("estimator")) for r in rows]
    dup = [k for k, n in Counter(got).items() if n > 1]
    if dup:
        p.append(f"{len(dup)} duplicated rows, e.g. {_sample(dup)}")
    gs = set(got)
    if gs != expected:
        p.append(f"rows are not the planned set: {len(expected - gs)} planned rows missing (e.g. "
                 f"{_sample(expected - gs)}), {len(gs - expected)} unplanned rows (e.g. {_sample(gs - expected)})")
    fit_name = {t.fit_id: t.fit_name for t in fits}
    seeds = set(sw.seeds)
    bad_meta = [r.get("unit_id") for r in rows if r.get("unit_id") in fit_name and (
        r.get("fit_group") != fit_name[r["unit_id"]] or r.get("sweep") != sw.name or int(r.get("seed")) not in seeds)]
    if bad_meta:
        p.append(f"{len(bad_meta)} rows with a wrong fit group / sweep / seed, e.g. {_sample(bad_meta)}")
    exp_d = {t.data_id for t in datas}
    got_d = [x.get("data_id") for x in ds]
    if len(set(got_d)) != len(got_d):
        p.append("duplicated dataset records")
    if set(got_d) != exp_d:
        p.append(f"dataset records are not the planned set: missing {_sample(exp_d - set(got_d))}, "
                 f"unplanned {_sample(set(got_d) - exp_d)}")
    dh = {x.get("data_id"): x.get("data_hash") for x in ds}
    bad_h = sorted({r.get("data_id") for r in rows if dh.get(r.get("data_id")) != r.get("data_hash")})
    if bad_h:
        p.append(f"{len(bad_h)} datasets whose rows carry another data_hash, e.g. {bad_h[:3]}")
    _raise(p, f"results/{sw.out}")
    return {"rows": rows, "datasets": ds, "manifest": man, "sweep_hash": h,
            "files": {f"{sw.out}/{fn}": file_sha256(d / fn) for fn in (*OUTPUT_FILES, "manifest.json")}}


def verify_linked(main_sw: Sweep, main_v: Mapping, mm_sw: Sweep, mm_v: Mapping) -> dict:
    """The mismatch sweep must read the main sweep's data (``data_sweep`` = main ``out``), use the same
    seeds, and every shared dataset must carry the same data_hash in both sweeps."""
    p = []
    if mm_sw.data_sweep != main_sw.out:
        p.append(f"mismatch data_sweep {mm_sw.data_sweep!r} != main out {main_sw.out!r}")
    if list(mm_sw.seeds) != list(main_sw.seeds):
        p.append(f"mismatch seeds {list(mm_sw.seeds)} != main seeds {list(main_sw.seeds)}")
    mh = {d["data_id"]: d["data_hash"] for d in main_v["datasets"]}
    shared = [d for d in mm_v["datasets"] if d["data_id"] in mh]
    if len(shared) != len(mm_v["datasets"]):
        p.append(f"{len(mm_v['datasets']) - len(shared)} mismatch datasets are not main datasets")
    bad = [d["data_id"] for d in shared if d["data_hash"] != mh[d["data_id"]]]
    if bad:
        p.append(f"{len(bad)} shared datasets differ in data_hash, e.g. {bad[:3]}")
    _raise(p, "main/mismatch link")
    return {"n_shared": len(shared), "n_hash_mismatch": 0}


def load_verified_profiles(sw: Sweep, main_v: Mapping, root: Path | None = None, *,
                           frozen_path: Path = FROZEN_PATH) -> dict:
    """Read results/<out>/profiles/profiles.json after verifying it (manifest hashes, file sha256,
    exactly the planned profile tasks, data hashes equal to the verified main datasets')."""
    if sw.profiles is None:
        raise ProvenanceError(f"sweep {sw.name!r} defines no profiles")
    d = X.sweep_dir(sw.out, root) / "profiles"
    mp = d / "manifest.json"
    if not mp.exists():
        raise ProvenanceError(f"{mp} is missing: run `run_sweep.py <config> --stage profiles` first "
                              "(or pass --no-profiles to analyse without the H2 profile companion)")
    man = read_json(mp)
    h = sweep_hash(sw)
    p = _common_manifest_problems(man, sw, h, d, PROFILE_FILES, Path(frozen_path))
    if man.get("profile_plan_hash") != profile_plan_hash(sw):
        p.append("profile plan hash differs from the config's")
    _raise(p, f"results/{sw.out}/profiles")
    recs = read_json(d / "profiles.json")
    tasks = expand_profiles(sw)
    exp = {t.prof_id for t in tasks}
    got = [r.get("prof_id") for r in recs]
    if len(set(got)) != len(got) or set(got) != exp:
        p.append(f"profile records are not the planned set ({len(exp - set(got))} missing, "
                 f"{len(set(got) - exp)} unplanned, {len(got) - len(set(got))} duplicated)")
    mh = {x["data_id"]: x["data_hash"] for x in main_v["datasets"]}
    bad = [r.get("prof_id") for r in recs if mh.get(r.get("data_id")) != r.get("data_hash")]
    if bad:
        p.append(f"{len(bad)} profiles computed on data other than the verified main datasets, e.g. {bad[:2]}")
    _raise(p, f"results/{sw.out}/profiles")
    return {"records": recs, "manifest": man,
            "files": {f"{sw.out}/profiles/{fn}": file_sha256(d / fn) for fn in (*PROFILE_FILES, "manifest.json")}}


__all__ = ["CellSpec", "FitSpec", "ProfileSpec", "Sweep", "DataTask", "FitTask", "ProfileTask", "ROLES",
           "ROLE_ESTIMATORS", "CATEGORIES", "load_sweep", "sweep_from_dict", "validate_sweep", "main_sweep",
           "mismatch_sweep", "main_cells", "main_profiles", "default_configs", "write_default_configs", "expand",
           "expand_profiles", "sweep_hash", "profile_plan_hash", "job_hash", "freeze_guard", "git_dirty_paths",
           "freeze_code_hash", "resume_key", "run_data_task", "run_fit_task", "run_profile_task", "collect",
           "collect_profiles", "load_verified", "verify_linked", "load_verified_profiles", "ProvenanceError",
           "DataIntegrityError", "sim_hash", "atomic_write_json", "atomic_write_text", "atomic_savez", "staged_dir",
           "file_sha256", "role_category", "row_category", "matched_prefix_stats", "compute_source_hash",
           "H1_PRIMARY", "H1_SECONDARY", "H3_CELLS", "MISMATCH_CELLS", "SENS_CELLS", "PROFILE_CELLS", "PILOT_LABEL",
           "MAX_WORKERS", "FROZEN_PATH", "CHI2_1", "CHI2_2"]
