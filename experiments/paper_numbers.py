"""Numbers and tables for the manuscript, generated from SAVED results only (no hand-entered data).

Reads the reporting-revision analysis (results/main/reporting_r1/analysis/analysis.json, itself
verified number-for-number against the frozen analysis by experiments/verify_reporting_revision.py)
and the run manifests, and writes LaTeX macros and tables into paper/generated/:

  numbers.tex      \\newcommand macros used in the text (every reported number comes from here)
  tab_hyp.tex      hypothesis results (H1, H3, H2 in the H1 cell)
  tab_mismatch.tex beta/c mismatch grid in the H1 primary cell (mean angle to theta*, deg)
  numbers.json     the same values, machine-readable (for checking)

Usage::

    .venv/bin/python experiments/paper_numbers.py --analysis results/main/reporting_r1/analysis --out paper/generated
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

H1, H1P = "betabern-s2-m00.5-Binf-P0", "betabern-s2-m00.5-Binf-P1"
H3A, H3B = "recency-a0-b00.2-Binf-P0", "recency-a0-b00.8-Binf-P0"


def g(x: float, sig: int = 2) -> str:
    """Significant-figure formatting with LaTeX scientific notation for small/large values."""
    if x is None or (isinstance(x, float) and not math.isfinite(x)):
        return "n/a"
    if x == 0:
        return "0"
    e = math.floor(math.log10(abs(x)))
    if -3 <= e < 4:
        d = max(sig - 1 - e, 0)
        return f"{x:.{d}f}"
    m = x / 10 ** e
    return f"{m:.{sig - 1}f}\\times 10^{{{e}}}"


def ci(v: dict, sig: int = 2, lo: str = "pct_lo", hi: str = "pct_hi") -> str:
    return f"{g(v['mean'], sig)}\\;[{g(v[lo], sig)},\\,{g(v[hi], sig)}]"


def excl0(v: dict) -> bool:
    return v["pct_lo"] > 0 or v["pct_hi"] < 0


def build(an: dict, rows: list[dict] | None = None) -> tuple[dict[str, str], dict[str, str]]:
    s = an["sections"]
    M: dict[str, str] = {}
    T: dict[str, str] = {}
    # ---------------- H1
    h1 = s["H1_primary"]["result"]
    e, eff = h1["endpoints"], h1["effect_sizes"]["endpoints"]
    M.update(HoneNll=ci(e["nll"]), HoneCos=ci(e["cos"]), HoneNllPos=str(e["nll"]["n_seeds_positive"]),
             HoneCosPos=str(e["cos"]["n_seeds_positive"]), HoneNllDz=g(eff["nll"]["cohen_dz"]),
             HoneCosDz=g(eff["cos"]["cohen_dz"]), HoneAng=ci(eff["angle_A_minus_C_deg"]),
             HoneRel=ci(eff["rel_nll_improvement_pct"]), HoneExcess=ci(eff["excess_nll_A_minus_C"]),
             HonePass="PASS" if h1["pass"] else "FAIL",
             HoneMethods="agree" if (h1["pass"] == h1["pass_bca"] == h1["pass_t"]) else "disagree",
             HoneNllCbca=f"[{g(e['nll']['bca_lo'])},\\,{g(e['nll']['bca_hi'])}]",
             HoneNllCt=f"[{g(e['nll']['t_lo'])},\\,{g(e['nll']['t_hi'])}]")
    am = h1["effect_sizes"]["arm_means"]
    M.update(HoneAngA=g(am["ang_a"], 3), HoneAngC=g(am["ang_c"], 3), HoneNllA=g(am["nll_a"], 3),
             HoneNllC=g(am["nll_c"], 3))
    h1p = s["H1_secondary_arm"]["result"]
    M.update(HoneProbeNll=ci(h1p["endpoints"]["nll"]), HoneProbeCos=ci(h1p["endpoints"]["cos"]),
             HoneProbePass="pass" if h1p["pass"] else "fail")
    # ---------------- H3
    h3 = s["H3"]["result"]
    for tag, c in (("A", H3A), ("B", H3B)):
        M[f"Hthree{tag}Nll"] = ci(h3["intervals"][f"{c}/nll"])
        M[f"Hthree{tag}Cos"] = ci(h3["intervals"][f"{c}/cos"])
    M["HthreePass"] = "PASS" if h3["pass"] else "FAIL"
    M["HthreeMethods"] = "agree" if (h3["pass"] == h3["pass_bca"] == h3["pass_t"]) else "disagree"
    d = s["R1_H3_margin_discrimination"]["result"]["summary"][0]
    M.update(HthreeDiscN=str(d["n_cells"]), HthreeDiscPass=str(d["n_pass"]), HthreeDiscFail=str(d["n_fail"]),
             HthreeDiscCbetter=str(d["n_pass_with_C_better_nll95"]),
             HthreeDiscCbetterAny=str(d["n_pass_with_C_better_nll_or_cos95"]),
             HthreeDiscFailCos=str(d["n_fail_cos"]), HthreeMaxSeedDcos=g(d["max_abs_seed_dcos_all_cells"]),
             HthreeNllUsed=g(100 * d["h3_cells_max_nll_margin_used"]),
             HthreeCosUsed=g(100 * d["h3_cells_max_cos_margin_used"], 1),
             HthreeHonePasses="yes" if d["h1_primary_passes_tost"] else "no")
    if rows is not None:   # alpha_hat = 0 fits of C in the H3 cells (from the verified rows.json)
        for tag, c in (("A", H3A), ("B", H3B)):
            M[f"Hthree{tag}AlphaZero"] = str(sum(1 for r in rows if r["cell"] == c and r["estimator"] == "C"
                                                 and r["fit_group"] == "matched" and float(r["hat_alpha"]) == 0.0))
    # ---------------- H2
    h2 = s["H2"]["result"]
    M["HtwoNpairs"] = str(len(h2))
    M["HtwoCosIncl"] = str(sum(not excl0(x["intervals"]["cos"]) for x in h2))
    M["HtwoExcessIncl"] = str(sum(not excl0(x["intervals"]["excess_nll"]) for x in h2))
    M["HtwoNllIncl"] = str(sum(not excl0(x["intervals"]["nll"]) for x in h2))
    hp = next(x for x in h2 if x["cells"][0] == H1)
    M.update(HtwoHoneNll=ci(hp["intervals"]["nll"]), HtwoHoneCos=ci(hp["intervals"]["cos"]),
             HtwoHoneExcess=ci(hp["intervals"]["excess_nll"]),
             HtwoHoneBelief=g(hp["intervals"]["belief_path_mean_diff"]["mean"]))
    art = next(a for a in s["R1_H2_label_artifact"]["result"]["pairs"] if a["section"] == "H2" and a["cells"][0] == H1)
    it = art["intervals"]
    M.update(HtwoOracle=ci(it["nll_oracle_true_p"]), HtwoA=ci(it["nll_A"]), HtwoD=ci(it["nll_D"]),
             HtwoExcessC=ci(it["excess_nll_C"]))
    a0 = [a for a in s["R1_H2_label_artifact"]["result"]["pairs"]
          if a["section"] == "H2" and a["cells"][0] in (H3A, H3B)]
    M["HtwoAzeroIdentical"] = str(sum(a["n_seeds_identical_oracle_nll"] for a in a0))
    M["HtwoAzeroN"] = str(sum(a["n"] for a in a0))
    # profiles
    pr = s["H2_profiles"]["result"]
    pcs = [pc for x in pr for pc in x["profile_checks"].values()]
    M.update(ProfN=str(sum(pc["n"] for pc in pcs)), ProfTrunc=str(sum(pc["n_truncated_by_grid"] for pc in pcs)),
             ProfBoundary=str(sum(pc["n_at_parameter_boundary"] for pc in pcs)),
             ProfNuisance=str(sum(pc["n_nuisance_flagged"] for pc in pcs)),
             ProfNuisanceNear=str(sum(pc["n_nuisance_flagged_near_region"] for pc in pcs)))
    ints = [(x["cells"][0], v) for x in pr for v in x["intervals"].values() if v.get("bootstrapped")]
    ex = [(c, v) for c, v in ints if excl0(v)]
    M.update(ProfIntervals=str(len(ints)), ProfExcl=str(len(ex)), ProfExclLooser=str(sum(v["mean"] < 0 for _, v in ex)),
             ProfExclAzero=str(sum(c.startswith("recency-a0-") for c, _ in ex)))
    rr = s["R1_profile_resolution"]["result"]["table"]
    z = [x for x in rr if x["alpha_true"] == 0.0]
    M.update(ProfAzeroWidthZero=str(sum(x["n_width95_alpha_zero"] for x in z)), ProfAzeroN=str(sum(x["n"] for x in z)),
             ProfGap=str(sum(x["n_gridmin_gap_gt_tol"] for x in rr)), ProfGapMax=g(max(x["max_gridmin_gap"] for x in rr), 3),
             ProfStepSeLo=g(min(x["step_over_median_se"] for x in z)), ProfStepSeHi=g(max(x["step_over_median_se"] for x in z)))
    # interval agreement
    ia = s["R1_interval_agreement_complete"]["result"]
    M.update(AgreeN=str(len(ia["all"])), AgreeDis=str(len(ia["disagreements"])),
             AgreeFrozenN=str(s["interval_agreement"]["result"]["n_checked"]),
             AgreeFrozenDis=str(s["interval_agreement"]["result"]["n_disagree"]),
             AgreeDecisionDis=str(sum(not r["agree"] for r in ia["all"] if r["role"].startswith("decision"))))
    # ---------------- mismatch
    mm = s["mismatch"]["result"]
    grid = [x for x in mm["grid"] if x["cell"] == H1]
    G = {(x["beta_ratio"], x["c_ratio"], x["estimator"]): x for x in grid}
    M.update(MmMatchedA=g(G[(1.0, 1.0, "A")]["angle_mean"], 2), MmMatchedC=g(G[(1.0, 1.0, "C")]["angle_mean"], 2),
             MmCtwoA=g(G[(1.0, 2.0, "A")]["angle_mean"], 3), MmCtwoC=g(G[(1.0, 2.0, "C")]["angle_mean"], 3),
             MmCtwoD=g(G[(1.0, 2.0, "D")]["angle_mean"], 3), MmCtwoCosC=g(G[(1.0, 2.0, "C")]["cos_mean"], 2),
             MmChalfA=g(G[(1.0, 0.5, "A")]["angle_mean"], 2), MmChalfC=g(G[(1.0, 0.5, "C")]["angle_mean"], 2),
             MmBtwoA=g(G[(2.0, 1.0, "A")]["angle_mean"], 2), MmBtwoC=g(G[(2.0, 1.0, "C")]["angle_mean"], 2),
             MmBhalfC=g(G[(0.5, 1.0, "C")]["angle_mean"], 2),
             MmBmaxAngle=g(max(G[(b, c, "B")]["angle_mean"] for b in (0.5, 1.0, 2.0) for c in (0.5, 1.0, 2.0)), 2),
             MmBminCos=g(min(G[(b, c, "B")]["cos_min"] for b in (0.5, 1.0, 2.0) for c in (0.5, 1.0, 2.0)), 3),
             MmCtwoNeg=str(G[(1.0, 2.0, "C")]["n_cos_negative"]),
             MmChalfD=g(G[(1.0, 0.5, "D")]["angle_mean"], 2),
             MmBetaLo=g(min(G[(b, 1.0, e)]["angle_mean"] for b in (0.5, 2.0) for e in "AC"), 3),
             MmBetaHi=g(max(G[(b, 1.0, e)]["angle_mean"] for b in (0.5, 2.0) for e in "AC"), 3),
             MmChalfBound=str(G[(1.0, 0.5, "C")]["n_belief_at_bound"]),
             MmCtwoBoundA=str(G[(1.0, 2.0, "A")]["n_belief_at_bound"]),
             MmGainRatioLo=g(G[(1.0, 0.5, "C")]["angle_mean"] / (G[(1.0, 1.0, "A")]["angle_mean"] - G[(1.0, 1.0, "C")]["angle_mean"]), 2),
             MmGainRatioHi=g(G[(1.0, 2.0, "C")]["angle_mean"] / (G[(1.0, 1.0, "A")]["angle_mean"] - G[(1.0, 1.0, "C")]["angle_mean"]), 2))
    allg = mm["grid"]
    mism = [x for x in allg if x["estimator"] == "C" and (x["beta_ratio"], x["c_ratio"]) != (1.0, 1.0)]
    M.update(MmCollapseCells=str(sum((x.get("n_C_collapsed_to_A") or 0) == x["n"] for x in mism)),
             MmMismatchedCells=str(len(mism)),
             MmCollapseCellsHone=str(sum((x.get("n_C_collapsed_to_A") or 0) == x["n"] for x in mism if x["cell"] == H1)),
             MmMismatchedCellsHone=str(sum(1 for x in mism if x["cell"] == H1)))
    pc = {(x["cell"], x["beta_ratio"], x["c_ratio"]): x for x in mm["paired_C_vs_A"]}
    b2 = pc[(H1, 2.0, 1.0)]
    M.update(MmBtwoNll=ci(b2["nll_A_minus_C"]), MmBtwoCos=ci(b2["cos_C_minus_A"]))
    rows = []
    for b, c in ((1.0, 1.0), (1.0, 0.5), (1.0, 2.0), (0.5, 1.0), (2.0, 1.0), (0.5, 0.5), (0.5, 2.0), (2.0, 0.5),
                 (2.0, 2.0)):
        cells = " & ".join(f"{G[(b, c, e)]['angle_mean']:.1f}" for e in "ABCD")
        col = G[(b, c, "C")].get("n_C_collapsed_to_A")
        neg = sum(G[(b, c, e)]["n_cos_negative"] for e in "ACD")
        rows.append(f"{b:g} & {c:g} & {cells} & {'--' if (b, c) == (1.0, 1.0) else col} \\\\")
        if (b, c) == (1.0, 1.0):
            rows.append("\\midrule")
    T["tab_mismatch"] = ("\\begin{tabular}{rr rrrr r}\n\\toprule\n$\\beta$ ratio & $c$ ratio & A & B & C & D & "
                         "$\\hat\\alpha{=}0$ \\\\\n\\midrule\n" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")
    # ---------------- secondary / exploratory
    sm = {(x["cell"], x["estimator"]): x for x in s["secondary_metrics"]["result"]}
    M.update(RegretMax=g(max(sm[(H1, e)]["regret_mean"] for e in "ABCD"), 2),
             RankAccMin=g(min(sm[(H1, e)]["ranking_accuracy_mean"] for e in "ABCD"), 3))
    bud = s["budget"]["result"]
    M["BudgetEligMin"] = g(100 * min(x["eligible_frac_mean"] for x in bud if x["budget"] != -1 and x["budget"] is not None))
    cva = {x["cell"]: x for x in s["C_vs_A_all_cells"]["result"]}
    nonrec = [c for c in cva if not c.startswith("recency")]
    drift = [c for c in cva if c.startswith("recency") and not c.startswith("recency-a0-")]
    M.update(CvaNonrecN=str(len(nonrec)), CvaNonrecNllPos=str(sum(cva[c]["nll_lo"] > 0 for c in nonrec)),
             CvaNonrecCosPos=str(sum(cva[c]["cosine_lo"] > 0 for c in nonrec)),
             CvaDriftN=str(len(drift)), CvaDriftNllPos=str(sum(cva[c]["nll_lo"] > 0 for c in drift)),
             CvaDriftCosPos=str(sum(cva[c]["cosine_lo"] > 0 for c in drift)))
    rel = [100 * cva[c]["nll_mean"] / sm[(c, "A")]["nll_mean"] for c in drift]
    M.update(CvaDriftRelLo=g(min(rel)), CvaDriftRelHi=g(max(rel), 3))
    cvd = {x["cell"]: x for x in s["C_vs_D"]["result"]}
    tf = [cvd[c]["nll_mean"] for c in cvd if c.startswith("threshold_fatigue")]
    M["CvdFatigue"] = g(sum(tf) / len(tf))
    ava = {x["cell"]: x for x in s["assisted_vs_autonomous"]["result"]["by_cell"]}
    M.update(AvaExec=g(ava[H1]["executed_success_mean"]), AvaAuto=g(ava[H1]["autonomous_success_mean"]),
             AvaRescued=g(100 * ava[H1]["rescued_frac_mean"]))
    bm = {x["cell"]: x for x in s["belief_manipulation"]["result"]}
    M.update(BeliefFirst=g(bm[H1]["belief_first_mean"]), BeliefLast=g(bm[H1]["belief_last_mean"]),
             BeliefRange=g(bm[H1]["range_mean"]))
    conv = [x for x in s["convergence"]["result"] if x["fit_group"] == "matched"]
    M.update(ConvNotC=str(sum(x["n_not_converged"] for x in conv if x["estimator"] == "C")),
             ConvNotAll=str(sum(x["n_not_converged"] for x in conv)), ConvFits=str(sum(x["n_fits"] for x in conv)))
    # ---------------- hypothesis table
    T["tab_hyp"] = "\n".join([
        "\\begin{tabular}{l l l l l}", "\\toprule",
        "Test (category) & Cell & $\\Delta$NLL (nats/dec.) & $\\Delta\\cos$ & Rule / result \\\\", "\\midrule",
        f"H1 (confirmatory) & BB $s{{=}}2$, no probes & ${M['HoneNll']}$ & ${M['HoneCos']}$ & both LB $>0$: {M['HonePass']} \\\\",
        f"H1 rule, probe arm (estimation) & BB $s{{=}}2$, probes & ${M['HoneProbeNll']}$ & ${M['HoneProbeCos']}$ & would {M['HoneProbePass']} \\\\",
        f"H3 (confirmatory, 90\\%) & rec.\\ $\\alpha^*{{=}}0$, $b_0{{=}}0.2$ & ${M['HthreeANll']}$ & ${M['HthreeACos']}$ & \\multirow{{2}}{{*}}{{inside $\\pm0.02/\\pm0.05$: {M['HthreePass']}}} \\\\",
        f" & rec.\\ $\\alpha^*{{=}}0$, $b_0{{=}}0.8$ & ${M['HthreeBNll']}$ & ${M['HthreeBCos']}$ & \\\\",
        f"H2 (estimation) & BB $s{{=}}2$, P0$-$P1 & ${M['HtwoHoneNll']}$ & ${M['HtwoHoneCos']}$ & no threshold \\\\",
        f"\\quad excess NLL, same pair & & ${M['HtwoHoneExcess']}$ & & label-set free \\\\",
        "\\bottomrule", "\\end{tabular}", ""])
    return M, T


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--analysis", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args(argv)
    an = json.loads((a.analysis / "analysis.json").read_text())
    if not an.get("reporting_revision"):
        raise SystemExit("expected a reporting-revision analysis (verified against the frozen one)")
    rp = Path("results/main/rows.json")
    rows = None
    if rp.exists():
        import hashlib
        want = an["inputs"]["files_sha256"].get("main/rows.json")
        if want and hashlib.sha256(rp.read_bytes()).hexdigest() == want:
            rows = json.loads(rp.read_text())
    M, T = build(an, rows)
    a.out.mkdir(parents=True, exist_ok=True)
    head = (f"% GENERATED by experiments/paper_numbers.py from {a.analysis}/analysis.json "
            f"(reporting revision {an['reporting_revision']['revision_id']}); do not edit by hand.\n")
    (a.out / "numbers.tex").write_text(head + "".join(f"\\newcommand{{\\{k}}}{{{v}}}\n" for k, v in M.items()))
    for k, v in T.items():
        (a.out / f"{k}.tex").write_text(head + v)
    (a.out / "numbers.json").write_text(json.dumps(M, indent=1) + "\n")
    print(f"wrote {len(M)} macros and {len(T)} tables to {a.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
