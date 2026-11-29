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


def gu(x: float, sig: int = 2) -> str:
    """Round UP at ``sig`` significant figures (for 'at most' / 'within' bounds)."""
    if x == 0:
        return "0"
    e = math.floor(math.log10(abs(x)))
    q = 10 ** (e - sig + 1)
    return g(math.ceil(x / q - 1e-9) * q, sig)


def gd(x: float, sig: int = 2) -> str:
    """Round DOWN at ``sig`` significant figures (for 'at least' bounds)."""
    if x == 0:
        return "0"
    e = math.floor(math.log10(abs(x)))
    q = 10 ** (e - sig + 1)
    return g(math.floor(x / q + 1e-9) * q, sig)


def ci(v: dict, sig: int = 2, lo: str = "pct_lo", hi: str = "pct_hi") -> str:
    return f"{g(v['mean'], sig)}\\;[{g(v[lo], sig)},\\,{g(v[hi], sig)}]"


def excl0(v: dict) -> bool:
    return v["pct_lo"] > 0 or v["pct_hi"] < 0


def build(an: dict, rows: list[dict] | None = None, mm_rows: list[dict] | None = None, mech: dict | None = None,
          gonogo: dict | None = None) -> tuple[dict[str, str], dict[str, str]]:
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
             HthreeNllUsed=gu(100 * d["h3_cells_max_nll_margin_used"]),
             HthreeCosUsed=gu(100 * d["h3_cells_max_cos_margin_used"], 1),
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
    M.update(MmMatchedA=gu(max(G[(1.0, 1.0, e)]["angle_mean"] for e in "ABCD"), 2), MmMatchedC=g(G[(1.0, 1.0, "C")]["angle_mean"], 2),
             MmCtwoA=g(G[(1.0, 2.0, "A")]["angle_mean"], 3), MmCtwoC=g(G[(1.0, 2.0, "C")]["angle_mean"], 3),
             MmCtwoD=g(G[(1.0, 2.0, "D")]["angle_mean"], 3), MmCtwoCosC=g(G[(1.0, 2.0, "C")]["cos_mean"], 2),
             MmChalfA=g(G[(1.0, 0.5, "A")]["angle_mean"], 2), MmChalfC=g(G[(1.0, 0.5, "C")]["angle_mean"], 2),
             MmBtwoA=g(G[(2.0, 1.0, "A")]["angle_mean"], 2), MmBtwoC=g(G[(2.0, 1.0, "C")]["angle_mean"], 2),
             MmBhalfC=g(G[(0.5, 1.0, "C")]["angle_mean"], 2),
             MmBmaxAngle=g(max(G[(b, c, "B")]["angle_mean"] for b in (0.5, 1.0, 2.0) for c in (0.5, 1.0, 2.0)), 3),
             MmBcOnly=gu(max(G[(1.0, c, "B")]["angle_mean"] for c in (0.5, 2.0)), 2),
             MmNestLo=g(G[(0.5, 1.0, "C")]["angle_mean"], 3), MmNestHi=g(G[(2.0, 1.0, "C")]["angle_mean"], 3),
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
    MM = mm_rows or []

    def mrow(cell, b, c, e):
        return [r for r in MM if r["cell"] == cell and float(r["beta_ratio"]) == b and float(r["c_ratio"]) == c
                and r["estimator"] == e]

    def mmean(cell, b, c, e, k):
        v = [float(r[k]) for r in mrow(cell, b, c, e)]
        return sum(v) / len(v) if v else float("nan")

    def mext(cell, b, c, e, k, fn):
        v = [float(r[k]) for r in mrow(cell, b, c, e)]
        return fn(v) if v else float("nan")

    trows = []
    order = ((1.0, 1.0), (1.0, 0.5), (1.0, 2.0), (0.5, 1.0), (2.0, 1.0), (0.5, 0.5), (0.5, 2.0), (2.0, 0.5), (2.0, 2.0))
    for b, c in order:
        cells = " & ".join(f"{G[(b, c, e)]['angle_mean']:.1f}" for e in "ABCD")
        rk = " & ".join(f"{mmean(H1, b, c, e, 'ranking_accuracy'):.2f}" if MM else "--" for e in "AB")
        col = G[(b, c, "C")].get("n_C_collapsed_to_A")
        trows.append(f"{b:g} & {c:g} & {cells} & {rk} & {'--' if (b, c) == (1.0, 1.0) else col} \\\\")
        if (b, c) == (1.0, 1.0):
            trows.append("\\midrule")
    T["tab_mismatch"] = ("\\begin{tabular}{rr rrrr rr r}\n\\toprule\n & & \\multicolumn{4}{c}{mean angle to $\\theta^*$ (deg)} & "
                         "\\multicolumn{2}{c}{ranking acc.} & \\\\\n\\cmidrule(lr){3-6}\\cmidrule(lr){7-8}\n"
                         "$\\beta$ ratio & $c$ ratio & A & B & C & D & A & B & $\\hat\\alpha{=}0$ \\\\\n\\midrule\n"
                         + "\n".join(trows) + "\n\\bottomrule\n\\end{tabular}\n")
    if MM:
        R0 = "recency-a0-b00.2-Binf-P0"
        bb = [x for x in mism if x["cell"].startswith("betabern") and x["c_ratio"] != 1.0]
        M.update(MmAmatchedMax=gu(max(mext(H1, 1.0, 1.0, e, "angle_deg", max) for e in "ABCD"), 2),
                 MmActwoMin=gd(mext(H1, 1.0, 2.0, "A", "angle_deg", min), 3),
                 MmBseedMaxHone=gu(max(mext(H1, b_, c_, "B", "angle_deg", max) for b_, c_ in order), 2),
                 MmBcOnlySeed=gu(max(mext(H1, 1.0, c_, "B", "angle_deg", max) for c_ in (0.5, 2.0)), 2),
                 MmChalfMinAll=gd(min(mext(H1, 1.0, 0.5, e, "angle_deg", min) for e in "ACD"), 3),
                 MmBmeanMaxRec=g(max(mmean(R0, b_, c_, "B", "angle_deg") for b_, c_ in order), 2),
                 MmBseedMaxRec=g(max(mext(R0, b_, c_, "B", "angle_deg", max) for b_, c_ in order), 2),
                 MmRankActwo=g(mmean(H1, 1.0, 2.0, "A", "ranking_accuracy"), 2),
                 MmRankAmatched=g(mmean(H1, 1.0, 1.0, "A", "ranking_accuracy"), 2),
                 MmRankBctwo=g(mmean(H1, 1.0, 2.0, "B", "ranking_accuracy"), 2),
                 MmRegretActwo=g(mmean(H1, 1.0, 2.0, "A", "regret_recovery"), 2),
                 MmNllActwo=g(mmean(H1, 1.0, 2.0, "A", "nll"), 2),
                 MmPredChalf=g(mmean(H1, 1.0, 0.5, "A", "mean_pred_rate"), 2),
                 MmLabelRate=g(mmean(H1, 1.0, 1.0, "A", "mean_label_rate"), 2),
                 MmCollapseBB=str(sum((x.get("n_C_collapsed_to_A") or 0) == x["n"] for x in bb)), MmBBcWrong=str(len(bb)),
                 MmModesCtwo=g(sum(mmean(H1, 1.0, 2.0, e, "n_modes") for e in "AC") / 2, 2),
                 MmModesMatched=g(sum(mmean(H1, 1.0, 1.0, e, "n_modes") for e in "AC") / 2, 2))
        import math as _m
        q = mmean(H1, 1.0, 1.0, "A", "mean_label_rate")
        M["MmBaseEntropy"] = g(-(q * _m.log(q) + (1 - q) * _m.log(1 - q)), 2)
    if mech:
        mc = mech["cells"][H1]
        M.update(MechDrift=g(mc["drift_logit_mean"]), MechDriftP=g(mc["drift_logit_p95_mean"]),
                 MechAbove=gu(100 * mc["frac_delta_above_2c_any_belief"]), MechRate=g(100 * mc["train_intervention_rate"]))
    # ---------------- secondary / exploratory
    sm = {(x["cell"], x["estimator"]): x for x in s["secondary_metrics"]["result"]}
    M.update(RegretMax=gu(max(sm[(H1, e)]["regret_mean"] for e in "ABCD"), 2),
             RankAccMin=gd(min(sm[(H1, e)]["ranking_accuracy_mean"] for e in "ABCD"), 3))
    bud = s["budget"]["result"]
    M["BudgetEligMin"] = gd(100 * min(x["eligible_frac_mean"] for x in bud if x["budget"] != -1 and x["budget"] is not None))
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
    # ---------------- added after the strict grader audit (reporting revision R2)
    hm = {e: sm[(H1, e)] for e in "ABCD"}
    v = cva[H1]
    M.update(BrierA=g(hm["A"]["brier_mean"], 3), BrierC=g(hm["C"]["brier_mean"], 3), BrierD=g(hm["D"]["brier_mean"], 3),
             BrierCA=f"{g(v['brier_mean'])}\\;[{g(v['brier_lo'])},\\,{g(v['brier_hi'])}]",
             RegretCA=f"{g(v['regret_recovery_mean'])}\\;[{g(v['regret_recovery_lo'])},\\,{g(v['regret_recovery_hi'])}]",
             ExA=g(hm["A"]["excess_nll_mean"]), ExC=g(hm["C"]["excess_nll_mean"]), ExD=g(hm["D"]["excess_nll_mean"]),
             ExRed=g(100 * (1 - hm["C"]["excess_nll_mean"] / hm["A"]["excess_nll_mean"])),
             AngD=g(hm["D"]["angle_deg_mean"], 3), AngB=g(hm["B"]["angle_deg_mean"], 3))
    cvb = {x["cell"]: x for x in s["C_vs_B"]["result"]}[H1]
    M.update(CvbNll=f"{g(cvb['nll_mean'])}\\;[{g(cvb['nll_lo'])},\\,{g(cvb['nll_hi'])}]",
             CvbAng=f"{g(cvb['angle_deg_mean'])}\\;[{g(cvb['angle_deg_lo'])},\\,{g(cvb['angle_deg_hi'])}]")
    rec = [c for c in cva if c.startswith("recency") and not c.startswith("recency-a0-")]
    M["CvaDriftAngMax"] = gu(max(cva[c]["angle_deg_mean"] for c in rec), 2)
    budc = [c for c in rec if "-Binf-" not in c]
    M.update(CvaBudN=str(len(budc)), CvaBudNllPos=str(sum(cva[c]["nll_lo"] > 0 for c in budc)))
    fat = cvd["threshold_fatigue-s2-m00.5-Binf-P0"]
    M["CvdFatigueCI"] = f"{g(fat['nll_mean'])}\\;[{g(fat['nll_lo'])},\\,{g(fat['nll_hi'])}]"
    db = {x["cell"]: x for x in s["directional_bias"]["result"]}
    d1, d0 = db[H1], db[H3A]
    M.update(DirA=f"{g(d1['proj_tangent_A_mean'])}\\;[{g(d1['proj_tangent_A_lo'])},\\,{g(d1['proj_tangent_A_hi'])}]",
             DirC=f"{g(d1['proj_tangent_C_mean'])}\\;[{g(d1['proj_tangent_C_lo'])},\\,{g(d1['proj_tangent_C_hi'])}]",
             DirAneg=str(20 - int(d1["proj_tangent_A_n_pos"])),
             DirAzero=f"{g(d0['proj_tangent_A_mean'])}\\;[{g(d0['proj_tangent_A_lo'])},\\,{g(d0['proj_tangent_A_hi'])}]")
    sens = s["sensitivity"]["result"]
    M.update(SensTau=gu(max(x["angle_change_max"] for x in sens if x["fit_group"].startswith("sens_tau")), 2),
             SensSigma=gu(max(x["angle_change_max"] for x in sens if x["fit_group"].startswith("sens_sigma")), 2),
             SensCells=str(len({x["cell"] for x in sens})))
    M["HthreeANllMean"] = g(h3["intervals"][f"{H3A}/nll"]["mean"])
    import math as _m
    ts = [2.0, 2.0, 1.0]
    nrm = _m.sqrt(sum(x * x for x in ts))
    eq = sum(x / nrm for x in ts) / _m.sqrt(3)
    M.update(EqCos=g(eq, 3), EqAng=g(_m.degrees(_m.acos(eq)), 3))
    if gonogo:
        cs = gonogo["cells"].values()
        M.update(GoCosLo=gd(min(x["mean_cosine"] for x in cs), 4), GoCosHi=g(max(x["mean_cosine"] for x in cs), 4),
                 GoNullLo=gd(min(x["perm_null"]["mean_cosine"] for x in cs), 2),
                 GoNullHi=gu(max(x["perm_null"]["mean_cosine"] for x in cs), 2))

    def sc(v: dict, f: float, sig: int = 2) -> str:
        return f"{g(v['mean'] * f, sig)}\\;[{g(v['pct_lo'] * f, sig)},\\,{g(v['pct_hi'] * f, sig)}]"
    e1, e1p = h1["endpoints"], h1p["endpoints"]
    hI = h3["intervals"]
    T["tab_hyp"] = "\n".join([
        "\\begin{tabular}{@{}l l l l l@{}}", "\\toprule",
        "Test & Cell & $\\Delta$NLL ($10^{-3}$) & $\\Delta\\cos$ ($10^{-4}$) & Result \\\\", "\\midrule",
        f"H1 (confirmatory) & BB, no probes & ${sc(e1['nll'], 1e3)}$ & ${sc(e1['cos'], 1e4)}$ & {'criterion met' if h1['pass'] else 'not met'} \\\\",
        f"H1 rule, probe arm & BB, probes & ${sc(e1p['nll'], 1e3)}$ & ${sc(e1p['cos'], 1e4)}$ & {'(met)' if h1p['pass'] else '(not met)'} \\\\",
        f"H3 (confirm., 90\\%) & $\\alpha^*{{=}}0$, $b_0{{=}}0.2$ & ${sc(hI[H3A + '/nll'], 1e3)}$ & ${sc(hI[H3A + '/cos'], 1e4)}$ & {'criterion met' if h3['pass'] else 'not met'} \\\\",
        f" & $\\alpha^*{{=}}0$, $b_0{{=}}0.8$ & ${sc(hI[H3B + '/nll'], 1e3)}$ & ${sc(hI[H3B + '/cos'], 1e4)}$ & \\\\",
        f"H2 (estimation) & BB, probe vs none & ${sc(hp['intervals']['nll'], 1e3)}$ & ${sc(hp['intervals']['cos'], 1e4)}$ & no threshold$^\\dagger$ \\\\",
        f"\\quad excess NLL & BB, probe vs none & ${sc(hp['intervals']['excess_nll'], 1e3)}$ & & \\\\",
        "\\bottomrule", "\\end{tabular}", ""])
    return M, T


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--analysis", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--mechanism", type=Path, default=None,
                    help="mechanism.json from experiments/mechanism_diagnostics.py (exploratory, post hoc)")
    a = ap.parse_args(argv)
    an = json.loads((a.analysis / "analysis.json").read_text())
    if not an.get("reporting_revision"):
        raise SystemExit("expected a reporting-revision analysis (verified against the frozen one)")
    import hashlib

    def verified(rel: str, key: str):
        p = Path("results") / rel
        want = an["inputs"]["files_sha256"].get(key)
        if p.exists() and want and hashlib.sha256(p.read_bytes()).hexdigest() == want:
            return json.loads(p.read_text())
        raise SystemExit(f"{p} missing or not the file analysis.json was made from")
    rows, mm_rows = verified("main/rows.json", "main/rows.json"), verified("mismatch/rows.json", "mismatch/rows.json")
    mech = json.loads(a.mechanism.read_text()) if a.mechanism and a.mechanism.exists() else None
    if mech and mech["inputs"]["datasets_json_sha256"] != an["inputs"]["files_sha256"]["main/datasets.json"]:
        raise SystemExit("mechanism.json was computed from other datasets")
    gp = Path("results/pilot/gonogo/gonogo_summary.json")
    gonogo = json.loads(gp.read_text()) if gp.exists() else None
    M, T = build(an, rows, mm_rows, mech, gonogo)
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
