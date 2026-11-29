"""Verify a reporting revision against the frozen record: every number is unchanged.

Compares the revision's analysis directory (e.g. results/main/reporting_r1/analysis) with the frozen
one (results/main/analysis, commit 60a1577):

* analysis.json: every leaf of the frozen file (outside the run-specific "manifest" block) must exist
  in the revision with an IDENTICAL value (floats compared exactly; same code path, same bootstrap
  indices). Keys only in the revision must be R1 additions (``R1_*`` sections, "reporting_revision",
  and the "categories" entries of R1 sections).
* report.md: the frozen report's lines must appear in the revision's report, in order (the revision
  only inserts caveats and appends sections).
* tables/*.csv: every frozen table must exist in the revision, byte-identical.
* the raw inputs the revision analysed (sha256 in analysis.json "inputs") equal the frozen ones.

Writes ``--out``/VERIFY.md and verify.json; exit code 0 if everything holds, 1 otherwise.

Usage::

    .venv/bin/python experiments/verify_reporting_revision.py --frozen results/main/analysis \\
        --revision results/main/reporting_r1/analysis --out results/main/reporting_r1
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any, Iterator

R1_PREFIX = "R1_"
IGNORED_TOP = ("manifest",)          # run-specific (command, timing, git revision)


def leaves(x: Any, path: tuple = ()) -> Iterator[tuple[tuple, Any]]:
    if isinstance(x, dict):
        for k, v in x.items():
            yield from leaves(v, path + (k,))
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from leaves(v, path + (i,))
    else:
        yield path, x


def get(x: Any, path: tuple) -> Any:
    for p in path:
        x = x[p]
    return x


def same(a: Any, b: Any) -> bool:
    if isinstance(a, float) and isinstance(b, float) and math.isnan(a) and math.isnan(b):
        return True
    return type(a) is type(b) and a == b


def allowed_addition(path: tuple) -> bool:
    if not path:
        return False
    if path[0] == "reporting_revision" or path[0] in IGNORED_TOP:
        return True
    if path[0] in ("sections", "categories") and len(path) > 1 and str(path[1]).startswith(R1_PREFIX):
        return True
    return False


def compare_json(frozen: dict, rev: dict) -> dict:
    n, diffs, missing = 0, [], []
    for path, v in leaves(frozen):
        if path and path[0] in IGNORED_TOP:
            continue
        n += 1
        try:
            w = get(rev, path)
        except (KeyError, IndexError, TypeError):
            missing.append("/".join(map(str, path)))
            continue
        if not same(v, w):
            diffs.append({"path": "/".join(map(str, path)), "frozen": v, "revision": w})
    extra = sorted({"/".join(map(str, p[:2])) for p, _ in leaves(rev)
                    if not _has(frozen, p) and not allowed_addition(p)})
    added = sorted({"/".join(map(str, p[:2])) for p, _ in leaves(rev) if not _has(frozen, p) and allowed_addition(p)
                    and p[0] not in IGNORED_TOP})
    return {"n_leaves_compared": n, "n_identical": n - len(diffs) - len(missing), "differences": diffs[:50],
            "n_differences": len(diffs), "missing_in_revision": missing[:50], "n_missing": len(missing),
            "unexpected_additions": extra[:50], "r1_additions": added}


def _has(x: Any, path: tuple) -> bool:
    try:
        get(x, path)
        return True
    except (KeyError, IndexError, TypeError):
        return False


def report_subsequence(frozen_md: str, rev_md: str) -> dict:
    it = iter(rev_md.splitlines())
    lines = frozen_md.splitlines()
    bad = [i for i, line in enumerate(lines) if line not in it]
    return {"n_frozen_lines": len(lines), "all_in_order": not bad, "first_missing_line": bad[0] + 1 if bad else None}


def compare_tables(fd: Path, rd: Path) -> dict:
    out = {"n_frozen": 0, "identical": 0, "differing": [], "missing": [], "new_in_revision": []}
    ft = {p.name: p for p in sorted((fd / "tables").glob("*.csv"))}
    rt = {p.name: p for p in sorted((rd / "tables").glob("*.csv"))}
    for name, p in ft.items():
        out["n_frozen"] += 1
        if name not in rt:
            out["missing"].append(name)
        elif rt[name].read_bytes() == p.read_bytes():
            out["identical"] += 1
        else:
            out["differing"].append(name)
    out["new_in_revision"] = sorted(set(rt) - set(ft))
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--frozen", type=Path, required=True)
    ap.add_argument("--revision", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args(argv)
    fj = json.loads((a.frozen / "analysis.json").read_text())
    rj = json.loads((a.revision / "analysis.json").read_text())
    res = {"frozen": str(a.frozen), "revision": str(a.revision),
           "revision_id": (rj.get("reporting_revision") or {}).get("revision_id"),
           "analysis_json": compare_json(fj, rj),
           "report_md": report_subsequence((a.frozen / "report.md").read_text(), (a.revision / "report.md").read_text()),
           "tables": compare_tables(a.frozen, a.revision),
           "inputs_identical": fj.get("inputs") == rj.get("inputs")}
    j, t, r = res["analysis_json"], res["tables"], res["report_md"]
    ok = (j["n_differences"] == 0 and j["n_missing"] == 0 and not j["unexpected_additions"] and r["all_in_order"]
          and not t["differing"] and not t["missing"] and res["inputs_identical"])
    res["pass"] = ok
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "verify.json").write_text(json.dumps(res, indent=1, default=str) + "\n")
    md = [f"# Verification of reporting revision {res['revision_id']} against the frozen analysis",
          "", f"Frozen: `{a.frozen}`; revision: `{a.revision}`. Result: **{'PASS' if ok else 'FAIL'}**.", "",
          f"- analysis.json: {j['n_identical']} of {j['n_leaves_compared']} frozen leaves identical "
          f"(exact equality; run-specific `manifest` block excluded); {j['n_differences']} differing, "
          f"{j['n_missing']} missing; unexpected additions: {j['unexpected_additions'] or 'none'}.",
          f"- R1 additions: {', '.join(j['r1_additions'])}.",
          f"- report.md: all {r['n_frozen_lines']} frozen lines present in order: {r['all_in_order']}.",
          f"- tables: {t['identical']} of {t['n_frozen']} frozen CSVs byte-identical; differing {t['differing'] or 'none'}; "
          f"missing {t['missing'] or 'none'}; new in the revision: {', '.join(t['new_in_revision']) or 'none'}.",
          f"- analysed inputs (sha256 of rows/datasets/profiles/manifests) identical: {res['inputs_identical']}."]
    (a.out / "VERIFY.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
