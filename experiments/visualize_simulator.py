"""Illustrations of the actual pushing simulator: episodes, interventions, frozen-policy probes and
the shadow held-out set (pilot seed only; descriptive, not evidence).

    .venv/bin/python experiments/visualize_simulator.py [--seed 1000] [--out results/pilot/simulator_viz]

Every panel is drawn from one ``simulate()`` call. The configuration is the H1 cell (Beta-Bernoulli
s = 2, m0 = 0.5, unlimited budget) with the probe arm switched on, so probes are visible.
Figures:
  episodes.png  ordinary episodes at an early and a late checkpoint: object path, executed
                interventions (red), obstacle, goal; title gives executed vs autonomous success
  probes.png    the 5 frozen-policy probe slots, overlaid across the 3 probe rounds: matched initial
                states, identical paths up to the first intervention, divergence afterwards
  timeline.png  per-step true intervention probability p and Delta for one episode, with the
                supervisor's decisions; per-round belief, intervention rate and success
  shadow.png    the 5 shadow held-out trajectories and their true intervention probability in
                early vs late rounds (labels only; never executed, never used for training)
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import Circle  # noqa: E402

from supervisor_belief_drift import config as C  # noqa: E402
from supervisor_belief_drift import model  # noqa: E402
from supervisor_belief_drift.simulate import simulate  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
PILOT_NOTE = "pilot seed {seed}; illustration only"


def unit_for(seed: int) -> C.UnitConfig:
    assert seed in C.PILOT_SEEDS, "illustrations use pilot seeds only"
    sup = C.SupervisorConfig(kind="betabern", b0=0.5, strength=2.0, budget=None)
    return C.UnitConfig(supervisor=sup, protocol=C.ProtocolConfig(probes=True), seed=seed)


def episode_slices(episode: np.ndarray, K: int) -> list[slice]:
    b = np.searchsorted(episode, np.arange(K + 1))
    return [slice(b[k], b[k + 1]) for k in range(K)]


def draw_scene(ax, cfg: C.EnvConfig, z: np.ndarray) -> None:
    ax.add_patch(Circle(tuple(z), cfg.r_obs, color="0.55", alpha=0.6, lw=0))
    ax.add_patch(Circle(tuple(z), cfg.r_obs + cfg.r_obj, fill=False, ls=":", color="0.4", lw=0.8))
    ax.add_patch(Circle(cfg.goal, cfg.r_goal, color="tab:green", alpha=0.35, lw=0))
    ax.set_xlim(0.05, 0.95)
    ax.set_ylim(0.2, 0.8)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])


def draw_path(ax, state: np.ndarray, I: np.ndarray, color="tab:blue", lw=1.4, alpha=1.0, label=None) -> None:
    p = state[:, 0:2]
    ax.plot(p[:, 0], p[:, 1], "-", color=color, lw=lw, alpha=alpha, label=label)
    ax.plot(p[0, 0], p[0, 1], "o", color=color, ms=4, alpha=alpha)
    hit = np.flatnonzero(I == 1)
    if hit.size:
        ax.plot(p[hit, 0], p[hit, 1], "o", mfc="none", mec="tab:red", ms=7, mew=1.4, alpha=alpha)


def fig_episodes(sim, cfg, sl, out: Path, seed: int) -> dict:
    tr, trc = sim.train, sim.trace
    ordinary = np.flatnonzero(~tr.ep_is_probe)
    picks = {"round 0 (novice checkpoint)": [e for e in ordinary if tr.ep_round[e] == 0][:3],
             "round 9 (competent checkpoint)": [e for e in ordinary if tr.ep_round[e] == 9][:3]}
    fig, axes = plt.subplots(2, 3, figsize=(9.0, 5.6), gridspec_kw={"hspace": 0.5})
    info = {}
    for row, (lab, eps) in enumerate(picks.items()):
        for col, e in enumerate(eps):
            ax = axes[row, col]
            s = sl[e]
            draw_scene(ax, cfg, trc.state[s][0, 4:6])
            draw_path(ax, trc.state[s], tr.I[s])
            ex, au = int(tr.outcome[e]), int(trc.ep_autonomous_success[e])
            n_i = int(tr.I[s].sum())
            ax.set_title(f"episode {e}: {n_i} intervention{'' if n_i == 1 else 's'}\nexecuted success {ex}, "
                         f"autonomous {au}", fontsize=9)
            info[int(e)] = {"round": int(tr.ep_round[e]), "interventions": int(tr.I[s].sum()),
                            "executed_success": ex, "autonomous_success": au,
                            "belief": float(sim.truth.belief_train[e])}
        axes[row, 0].set_ylabel(lab, fontsize=9)
    fig.suptitle("Ordinary episodes: object path (blue), executed interventions (red circles), "
                 "obstacle (grey), goal (green)\n" + PILOT_NOTE.format(seed=seed), fontsize=9)
    fig.savefig(out / "episodes.png", dpi=160, bbox_inches="tight")
    plt.close(fig)
    return info


def fig_probes(sim, cfg, sl, out: Path, seed: int) -> dict:
    tr, trc = sim.train, sim.trace
    rounds = [int(r) for r in sim.truth.probe_rounds]
    probe_eps = np.flatnonzero(tr.ep_is_probe)
    by_round = {r: [e for e in probe_eps if tr.ep_round[e] == r] for r in rounds}
    colors = ["tab:blue", "tab:orange", "tab:purple"]
    fig, axes = plt.subplots(1, 5, figsize=(14, 3.4))
    info = {"probe_rounds": rounds, "slots": []}
    for j, ax in enumerate(axes):
        eps = [by_round[r][j] for r in rounds]
        draw_scene(ax, cfg, trc.state[sl[eps[0]]][0, 4:6])
        rec = {}
        for c, r, e in zip(colors, rounds, eps):
            s = sl[e]
            draw_path(ax, trc.state[s], tr.I[s], color=c, alpha=0.85,
                      label=f"round {r}: b={sim.truth.belief_train[e]:.2f}, I={int(tr.I[s].sum())}")
            rec[r] = {"episode": int(e), "belief": float(sim.truth.belief_train[e]),
                      "interventions": int(tr.I[s].sum()), "matched_prefix_steps": int(trc.matched_prefix[s].sum()),
                      "executed_success": int(tr.outcome[e])}
        ax.set_title(f"probe slot {j}", fontsize=9)
        ax.legend(fontsize=6, loc="lower left", frameon=False)
        info["slots"].append(rec)
    fig.suptitle("Frozen-policy probes (w = 0.5): same initial state and robot randomness in all three probe "
                 "rounds;\npaths coincide until the first intervention (red), then diverge. " + PILOT_NOTE.format(seed=seed),
                 fontsize=9)
    fig.tight_layout()
    fig.savefig(out / "probes.png", dpi=160)
    plt.close(fig)
    return info


def fig_timeline(sim, cfg, sl, out: Path, seed: int) -> dict:
    tr, f, truth = sim.train, sim.train.features, sim.truth
    ordinary = np.flatnonzero(~tr.ep_is_probe & (tr.ep_round == 1))
    e = int(ordinary[np.argmax([tr.I[sl[k]].sum() for k in ordinary])])
    s = sl[e]
    d = model.delta(truth.theta_star, f.psi[s], f.mu_nov[s], f.mu_comp[s], truth.belief_train[e])
    fig, axes = plt.subplots(1, 2, figsize=(11, 3.4))
    ax = axes[0]
    t = np.arange(d.size)
    ax.plot(t, truth.p_train[s], "-o", ms=3, label="true P(I=1)")
    ax.plot(t, d, "-", color="0.5", label="Δ(θ*, b, s)")
    ax.axhline(truth.c, color="0.5", ls=":", lw=0.8, label="c")
    hit = np.flatnonzero(tr.I[s] == 1)
    ax.plot(hit, truth.p_train[s][hit], "o", mfc="none", mec="tab:red", ms=8, mew=1.4, label="intervened")
    ax.set_xlabel("step t")
    ax.set_title(f"Episode {e} (round 1, belief {truth.belief_train[e]:.2f})", fontsize=9)
    ax.legend(fontsize=7, frameon=False)
    ax = axes[1]
    R = tr.n_rounds
    el = f.eligible
    rate = [tr.I[el & (f.round == r)].mean() for r in range(R)]
    succ = [tr.outcome[tr.ep_round == r].mean() for r in range(R)]
    auto = [sim.trace.ep_autonomous_success[tr.ep_round == r].mean() for r in range(R)]
    bel = [truth.belief_train[tr.ep_round == r].mean() for r in range(R)]
    ax.plot(range(R), bel, "-o", label="true belief (mean)")
    ax.plot(range(R), succ, "-s", label="executed success")
    ax.plot(range(R), auto, "--s", label="autonomous success")
    ax.plot(range(R), rate, "-^", label="intervention rate")
    for r in truth.probe_rounds:
        ax.axvspan(r - 0.4, r + 0.4, color="0.9", zorder=0)
    ax.set_xlabel("checkpoint round (grey = probe round)")
    ax.set_ylim(0, 1)
    ax.legend(fontsize=7, frameon=False)
    ax.set_title("Per-round summary of this dataset", fontsize=9)
    fig.suptitle(PILOT_NOTE.format(seed=seed), fontsize=8)
    fig.tight_layout()
    fig.savefig(out / "timeline.png", dpi=160)
    plt.close(fig)
    return {"episode": e, "belief_by_round": bel, "executed_success_by_round": succ,
            "autonomous_success_by_round": auto, "intervention_rate_by_round": rate}


def fig_shadow(sim, cfg, out: Path, seed: int) -> dict:
    ef, truth = sim.eval_features, sim.truth
    f = ef.features
    J = int(ef.shadow_id.max()) + 1
    fig, axes = plt.subplots(1, 2, figsize=(11, 3.6))
    ax = axes[0]
    draw_scene(ax, cfg, sim.trace.eval_state[0, 4:6])
    for j in range(J):
        m = (ef.shadow_id == j) & (f.round == 0)
        st = sim.trace.eval_state[m]
        ax.plot(st[:, 0], st[:, 1], "-", lw=1.2)
    ax.set_title("Shadow held-out trajectories (probe policy, never executed with interventions)\n"
                 "obstacle shown for shadow 0 only", fontsize=8)
    ax = axes[1]
    m0 = ef.shadow_id == 0
    att = {int(r): float(truth.belief_train[f.episode[m0 & (f.round == r)][0]]) for r in np.unique(f.round[m0])}
    r_lo, r_hi = min(att, key=att.get), max(att, key=att.get)   # rounds with the lowest / highest belief
    for r, ls in ((r_lo, "-"), (r_hi, "--")):
        m = m0 & (f.round == r)
        ax.plot(f.t[m], truth.p_eval[m], ls, marker="o", ms=3,
                label=f"round {r}: belief {truth.belief_train[f.episode[m][0]]:.2f}")
    ax.set_xlabel("step t (shadow 0)")
    ax.set_ylabel("true P(I=1)")
    ax.set_title("Same states, different supervisor belief: held-out labels track belief only", fontsize=8)
    ax.legend(fontsize=7, frameon=False)
    fig.suptitle(PILOT_NOTE.format(seed=seed), fontsize=8)
    fig.tight_layout()
    fig.savefig(out / "shadow.png", dpi=160)
    plt.close(fig)
    return {"n_shadow": J, "n_heldout_decisions": int(f.n)}


def fig_overview(sim, cfg, sl, out: Path, seed: int) -> dict:
    """Compact three-panel overview for the manuscript's Methods section (pilot illustration): one novice
    and one competent episode (object path, executed takeovers), and the per-round belief, executed and
    autonomous success and intervention rate of the same dataset. No title: the caption describes it."""
    tr, trc, f, truth = sim.train, sim.trace, sim.train.features, sim.truth
    ordinary = np.flatnonzero(~tr.ep_is_probe)
    nov = [e for e in ordinary if tr.ep_round[e] == 0][:3]
    e_nov = int(nov[int(np.argmax([tr.I[sl[e]].sum() for e in nov]))])
    e_comp = int([e for e in ordinary if tr.ep_round[e] == 9][0])
    fig, axes = plt.subplots(1, 3, figsize=(7.6, 2.15), gridspec_kw={"width_ratios": [1, 1, 1.25], "wspace": 0.12})
    for ax, e, lab in ((axes[0], e_nov, "novice"), (axes[1], e_comp, "competent")):
        s = sl[e]
        draw_scene(ax, cfg, trc.state[s][0, 4:6])
        draw_path(ax, trc.state[s], tr.I[s])
        n_i = int(tr.I[s].sum())
        ax.set_title(f"({'ab'[ax is axes[1]]}) {lab}: {n_i} takeover{'' if n_i == 1 else 's'}", fontsize=8, loc="left")
    ax = axes[2]
    R = tr.n_rounds
    el = f.eligible
    ax.plot(range(R), [truth.belief_train[tr.ep_round == r].mean() for r in range(R)], "-o", ms=3, label="belief")
    ax.plot(range(R), [tr.outcome[tr.ep_round == r].mean() for r in range(R)], "-s", ms=3, label="executed success")
    ax.plot(range(R), [trc.ep_autonomous_success[tr.ep_round == r].mean() for r in range(R)], "--s", ms=3,
            label="autonomous success")
    ax.plot(range(R), [tr.I[el & (f.round == r)].mean() for r in range(R)], "-^", ms=3, label="intervention rate")
    ax.set_ylim(0, 1)
    ax.set_xticks(range(0, R, 3))
    ax.set_xlabel("checkpoint round", fontsize=8)
    ax.tick_params(labelsize=7)
    ax.yaxis.tick_right()
    h, lab = ax.get_legend_handles_labels()
    fig.legend(h, lab, fontsize=7, frameon=False, loc="lower center", bbox_to_anchor=(0.31, -0.04), ncol=2,
               title="(c):", title_fontsize=7)
    ax.set_title("(c) per-round summary", fontsize=8, loc="left")
    fig.savefig(out / "overview.png", dpi=200, bbox_inches="tight")
    plt.close(fig)
    return {"novice_episode": e_nov, "competent_episode": e_comp}


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--seed", type=int, default=1000)
    ap.add_argument("--out", default=str(ROOT / "results/pilot/simulator_viz"))
    a = ap.parse_args(argv)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    unit = unit_for(a.seed)
    sim = simulate(unit)
    cfg = unit.env
    sl = episode_slices(sim.train.features.episode, sim.train.n_episodes)
    summary = {"label": "PILOT ILLUSTRATION (not evidence)", "seed": a.seed, "unit_config": C.to_dict(unit),
               "config_hash": C.config_hash(unit),
               "episodes": fig_episodes(sim, cfg, sl, out, a.seed),
               "probes": fig_probes(sim, cfg, sl, out, a.seed),
               "timeline": fig_timeline(sim, cfg, sl, out, a.seed),
               "shadow": fig_shadow(sim, cfg, out, a.seed),
               "overview": fig_overview(sim, cfg, sl, out, a.seed)}
    (out / "summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print(f"wrote {sorted(p.name for p in out.iterdir())} to {out}")


if __name__ == "__main__":
    main()
