"""Reporting revision R1 (post-audit; configs/REPORTING_REVISION_R1.json): the R1 sections are added
without changing any frozen section, and experiments/analyze.py refuses a revision that does not
match the original freeze, the experimental code or the recorded reporting code."""
import json
import subprocess
import sys
from pathlib import Path

import pytest

from supervisor_belief_drift import analysis as AN
from supervisor_belief_drift import sweeps as S

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
import analyze as AZ  # noqa: E402
from test_analysis import SEEDS, synthetic_profiles, synthetic_results  # noqa: E402

NB = 300


def _with_labels(rows):
    """Synthetic rows + the oracle NLL and label rate the R1 label-artifact section reads: probe-arm
    labels are 'easier' by 0.002 nats for every estimator AND the oracle (a pure label-set shift)."""
    out = []
    for r in rows:
        shift = 0.002 if str(r["cell"]).endswith("P1") else 0.0
        out.append(dict(r, nll=r["nll"] - shift, nll_true_p=0.29 - shift, excess_nll=r["nll"] - 0.29,
                        mean_label_rate=0.2 + shift))
    return out


def _analyze(rv):
    rows, ds, mm = synthetic_results()
    rows = _with_labels(rows)
    profs = synthetic_profiles(SEEDS[:4])
    return AN.analyze(rows, ds, mm, ds, n_boot=NB, seeds=SEEDS[:4], profiles=profs, reporting_revision=rv)


def test_r1_adds_sections_without_changing_frozen_ones():
    plain, r1 = _analyze(None), _analyze({"revision_id": "R1-test"})
    assert "reporting_revision" not in plain and r1["reporting_revision"]["revision_id"] == "R1-test"
    new = set(r1["sections"]) - set(plain["sections"])
    assert new == {"R1_H3_margin_discrimination", "R1_H2_label_artifact", "R1_interval_agreement_complete",
                   "R1_profile_resolution"}
    for k, v in plain["sections"].items():                      # every frozen section is identical
        assert json.dumps(r1["sections"][k], sort_keys=True, default=str) == json.dumps(v, sort_keys=True, default=str)
    a, b = AN.to_markdown(plain).splitlines(), AN.to_markdown(r1).splitlines()
    it = iter(b)
    assert all(line in it for line in a)                         # frozen report lines appear in order


def test_r1_label_artifact_known_answer_and_caveats_next_to_results():
    r1 = _analyze({"revision_id": "R1-test"})
    arts = r1["sections"]["R1_H2_label_artifact"]["result"]["pairs"]
    h1 = next(a for a in arts if a["cells"][0] == S.H1_PRIMARY)
    it = h1["intervals"]
    assert it["nll_oracle_true_p"]["mean"] == pytest.approx(0.002)        # labels shifted for the oracle too
    assert it["nll_C"]["mean"] == pytest.approx(0.002) and it["nll_A"]["mean"] == pytest.approx(0.002)
    assert it["excess_nll_C"]["mean"] == pytest.approx(0.0, abs=1e-12)    # no estimation gain
    md = AN.to_markdown(r1)
    h3 = md.index("H3 equivalence (IUT over both b0 cells)")
    assert md.index("H3 margin-discrimination caveat") > h3
    assert md.index("H3 margin-discrimination caveat") < md.index("**intervals**", h3)   # before the H3 table
    h2 = md.index("H2: C probe vs no-probe")
    assert h2 < md.index("H2 held-out label artifact") < md.index("**intervals**", h2)
    disc = r1["sections"]["R1_H3_margin_discrimination"]["result"]["summary"][0]
    assert disc["n_cells"] == len({r["cell"] for r in synthetic_results()[0] if r["fit_group"] == "matched"})
    comp = r1["sections"]["R1_interval_agreement_complete"]["result"]
    secs = {b["section"] for b in comp["by_section"]}
    assert {"H1_primary", "H3", "H2", "H2_budget", "mismatch"} <= secs
    assert sum(b["n_checked"] for b in comp["by_section"] if b["in_frozen_table"]) == \
        r1["sections"]["interval_agreement"]["result"]["n_checked"]


def test_r1_profile_resolution_flags_alpha_zero_width():
    profs = synthetic_profiles(SEEDS[:4])
    for p in profs:                                   # make every profile a single-grid-point alpha interval at 0
        p["truth"] = {"alpha": 0.0, "b0": 0.5}
        p["profile_alpha_dev"] = [0.0] + [50.0] * (len(p["alpha_grid"]) - 1)
    res = AN.r1_profile_resolution(profs)
    assert all(x["n_width95_alpha_zero"] == x["n"] and not x["alpha_width_reliable"] for x in res["table"])
    assert "NOT interpretable" in res["note"]


# ----------------------------------------------------------------------------- revision guard
def _git(repo, *a):
    subprocess.run(["git", "-C", str(repo), *a], check=True, capture_output=True)


@pytest.fixture
def repo(tmp_path):
    r = tmp_path / "repo"
    (r / "configs").mkdir(parents=True)
    (r / "configs" / "FROZEN.json").write_text(json.dumps({"compute_source_sha256": "FREEZE", "git_commit": "x"}))
    _git(r, "init", "-q")
    _git(r, "-c", "user.email=t@t", "-c", "user.name=t", "add", ".")
    _git(r, "-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", "freeze")
    rec = {"revision_id": "R1", "original_freeze": {"frozen_file": "configs/FROZEN.json",
                                                   "frozen_file_sha256": AZ._sha256(r / "configs" / "FROZEN.json"),
                                                   "freeze_code_sha256": "FREEZE"},
           "experimental_code": {"compute_source_sha256": "EXP"}, "reporting_code": {"freeze_code_sha256": "REP"}}
    (r / "configs" / "REV.json").write_text(json.dumps(rec))
    _git(r, "-c", "user.email=t@t", "-c", "user.name=t", "add", ".")
    _git(r, "-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", "rev")
    return r


def _verify(repo, out=None, man=None, **kw):
    args = dict(repo=repo, dirty_fn=lambda: [], code_hash_fn=lambda _r: "REP", compute_hash_fn=lambda: "EXP")
    args.update(kw)
    return AZ.verify_reporting_revision(repo / "configs" / "REV.json", out or repo / "results" / "r1",
                                        man or {"compute_source_sha256": "EXP"}, **args)


def test_revision_guard_accepts_matching_record(repo):
    v = _verify(repo)
    assert v["revision_id"] == "R1" and v["verified"]["compute_source_sha256"] == "EXP"


@pytest.mark.parametrize("change, msg", [
    (dict(compute_hash_fn=lambda: "OTHER"), "experimental"),
    (dict(code_hash_fn=lambda _r: "OTHER"), "reporting code hash"),
    (dict(dirty_fn=lambda: ["src/x.py"]), "clean committed tree"),
    (dict(man={"compute_source_sha256": "OLD"}), "main sweep manifest"),
])
def test_revision_guard_refuses_mismatches(repo, change, msg):
    with pytest.raises(PermissionError, match=msg):
        _verify(repo, **change)


def test_revision_guard_refuses_modified_freeze_and_uncommitted_record(repo):
    (repo / "configs" / "REV.json").write_text("{}")
    with pytest.raises(PermissionError, match="differs from its committed HEAD"):
        _verify(repo)
    _git(repo, "checkout", "--", "configs/REV.json")
    (repo / "configs" / "FROZEN.json").write_text("{}")
    with pytest.raises(PermissionError, match="original freeze"):
        _verify(repo)


def test_historical_outputs_are_never_overwritten(repo):
    for h in AZ.HISTORICAL_OUTPUTS:
        with pytest.raises(PermissionError, match="historical output"):
            AZ.refuse_historical(repo / h, repo)
        with pytest.raises(PermissionError, match="historical output"):
            _verify(repo, out=repo / h)
    AZ.refuse_historical(repo / "results" / "main" / "reporting_r1" / "analysis", repo)   # allowed


def test_plain_cell_labels():
    import figures as FG
    assert FG.plain("betabern-s2-m00.5-Binf-P0") == "Beta-Bernoulli ν=2, m0=0.5"
    assert FG.plain("recency-a0.05-b00.2-B3-P1") == "recency α*=0.05, b0=0.2, budget 3, probes"
    assert FG.plain("threshold_fatigue-s2-m00.5-Binf") == "fatigue ν=2, m0=0.5"
    assert FG.plain("not-a-cell") == "not-a-cell"
