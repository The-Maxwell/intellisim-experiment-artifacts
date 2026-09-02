"""EXP-F docking statistics + figures (41-protocol §0 + §5, D34 metrics).

Inputs:
  results/exp-f/intellisim/sweep-61/raw/manifest.json  (510 runs: 17 densities x 30 reps)
  results/exp-f/netlogo/sweep-61/raw/behaviorspace.csv (same design, NetLogo Fire-61)

Outputs:
  results/exp-f/intellisim/sweep-61/metrics.json  (IS per-point summary + p_mid)
  results/exp-f/analysis/curves.csv               (per-tool per-point merged curve table)
  results/exp-f/analysis/ks-tost-table.csv        (per-point KS + BH + TOST)
  results/exp-f/stats.json                        (criteria verdicts)
  results/exp-f/figures/exp-f-percolation-curves.{pdf,png}
  results/exp-f/figures/exp-f-burned-fraction.{pdf,png}

Usage: python -m harness.expf_stats
"""
from __future__ import annotations

import collections
import csv
import json
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
from harness.stats import bh_correct, ks_two_sample, logistic_midpoint, tost_means  # noqa: E402
from harness.netlogo import parse_table  # noqa: E402
from harness import figures  # noqa: E402

import matplotlib.pyplot as plt  # noqa: E402

OUT = REPO / "results" / "exp-f"
DENSITIES = [0.40, 0.45, 0.50, 0.55, 0.56, 0.57, 0.58, 0.59, 0.60,
             0.61, 0.62, 0.63, 0.64, 0.65, 0.70, 0.75, 0.80]
N_REPS = 30


def load_intellisim() -> dict[float, list[tuple[float, bool]]]:
    man = json.loads((OUT / "intellisim" / "sweep-61" / "raw" / "manifest.json").read_text(encoding="utf-8"))
    byp: dict[float, list[tuple[float, bool]]] = collections.defaultdict(list)
    statuses = collections.Counter(r["status"] for r in man["runs"])
    for r in man["runs"]:
        if r["status"] != "finished":
            continue
        byp[float(r["density"])].append((float(r["burned_frac"]), bool(r["percolated"])))
    print("IntelliSim manifest statuses:", dict(statuses))
    for p in DENSITIES:
        n = len(byp.get(p, []))
        assert n == N_REPS, f"density {p}: {n} finished reps, want {N_REPS}"
    return byp


def load_netlogo() -> dict[float, list[tuple[float, bool]]]:
    header, rows = parse_table(OUT / "netlogo" / "sweep-61" / "raw" / "behaviorspace.csv")
    burncol = next(c for c in header if "shade-of" in c)
    percol = next(c for c in header if "max-pxcor" in c)
    byp: dict[float, list[tuple[float, bool]]] = collections.defaultdict(list)
    for r in rows:
        p = float(r["density"]) / 100.0
        bf = float(r[burncol]) / float(r["initial-trees"])
        byp[p].append((bf, bool(int(float(r[percol])))))
    for p in DENSITIES:
        n = len(byp.get(p, []))
        assert n == N_REPS, f"NetLogo density {p}: {n} reps, want {N_REPS}"
    return byp


def summarize(byp: dict[float, list[tuple[float, bool]]]) -> list[dict]:
    points = []
    for p in DENSITIES:
        bfs = np.array([b for b, _ in byp[p]])
        percs = np.array([q for _, q in byp[p]], dtype=float)
        points.append({
            "p": p, "n": len(bfs),
            "burned_mean": round(float(bfs.mean()), 4),
            "burned_sd": round(float(bfs.std(ddof=1)), 4),
            "perc_prob": round(float(percs.mean()), 4),
        })
    return points


def main() -> int:
    is_byp = load_intellisim()
    nl_byp = load_netlogo()

    is_points = summarize(is_byp)
    nl_points = summarize(nl_byp)

    ps = np.array(DENSITIES)
    is_mid, is_k, is_ci = logistic_midpoint(ps, [pt["perc_prob"] for pt in is_points])
    nl_mid, nl_k, nl_ci = logistic_midpoint(ps, [pt["perc_prob"] for pt in nl_points])

    (OUT / "intellisim" / "sweep-61" / "metrics.json").write_text(json.dumps({
        "points": is_points,
        "p_mid": round(is_mid, 4), "p_mid_k": round(is_k, 2),
        "p_mid_ci95": [round(is_ci[0], 4), round(is_ci[1], 4)],
    }, indent=2), encoding="utf-8")

    # ---- criterion 1: transition midpoint ------------------------------------
    mid_diff = abs(is_mid - nl_mid)
    crit1_pass = bool(mid_diff <= 0.02)

    # ---- criterion 2: per-point KS + BH; secondary TOST ±0.05 abs -------------
    ks_rows = []
    pvals = []
    for p in DENSITIES:
        is_bf = np.array([b for b, _ in is_byp[p]])
        nl_bf = np.array([b for b, _ in nl_byp[p]])
        D, pv = ks_two_sample(is_bf, nl_bf)
        tost = tost_means(is_bf, nl_bf, margin=0.05, relative=False)
        ks_rows.append({
            "p": p, "ks_D": round(float(D), 4), "ks_p": float(pv),
            "mean_is": round(float(is_bf.mean()), 4), "mean_nl": round(float(nl_bf.mean()), 4),
            "mean_diff": round(float(is_bf.mean() - nl_bf.mean()), 4),
            "tost_equivalent": bool(tost.equivalent),
        })
        pvals.append(pv)
    adjusted, reject = bh_correct(pvals, alpha=0.05)
    for row, adj, rej in zip(ks_rows, adjusted, reject):
        row["ks_p_bh"] = float(adj)
        row["reject_bh"] = bool(rej)
    n_nonreject = int(sum(1 for r in ks_rows if not r["reject_bh"]))
    crit2_pass = bool(n_nonreject >= 14)
    worst = max(ks_rows, key=lambda r: r["ks_D"])
    tost_pass_points = int(sum(1 for r in ks_rows if r["tost_equivalent"]))

    # ---- analysis tables ------------------------------------------------------
    analysis = OUT / "analysis"
    analysis.mkdir(exist_ok=True)
    with open(analysis / "curves.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["tool", "p", "n", "burned_mean", "burned_sd", "perc_prob"])
        for tool, pts in (("intellisim", is_points), ("netlogo", nl_points)):
            for pt in pts:
                w.writerow([tool, pt["p"], pt["n"], pt["burned_mean"], pt["burned_sd"], pt["perc_prob"]])
    with open(analysis / "ks-tost-table.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(ks_rows[0].keys()))
        w.writeheader()
        w.writerows(ks_rows)

    stats = {
        "design": {"world": "61x61 (D34)", "densities": DENSITIES, "reps_per_point": N_REPS,
                   "metric": "burned non-left-column trees / non-left-column trees (D34)"},
        "p_mid": {
            "intellisim": {"value": round(is_mid, 4), "k": round(is_k, 2),
                           "ci95": [round(is_ci[0], 4), round(is_ci[1], 4)]},
            "netlogo": {"value": round(nl_mid, 4), "k": round(nl_k, 2),
                        "ci95": [round(nl_ci[0], 4), round(nl_ci[1], 4)]},
            "abs_diff": round(float(mid_diff), 4),
            "criterion_1_pass": crit1_pass, "margin": 0.02,
            "theoretical_p_c": 0.5927,
        },
        "ks_battery": {
            "n_points": len(ks_rows), "alpha": 0.05, "correction": "benjamini-hochberg",
            "non_rejections": n_nonreject, "required": 14,
            "criterion_2_pass": crit2_pass,
            "max_divergence": {"p": worst["p"], "ks_D": worst["ks_D"], "ks_p_bh": worst["ks_p_bh"]},
        },
        "tost_secondary": {"margin_abs": 0.05, "equivalent_points": tost_pass_points,
                           "n_points": len(ks_rows), "gating": False},
        "verdict": ("docking PASS" if (crit1_pass and crit2_pass)
                    else "partial docking (documented differences)"),
    }
    (OUT / "stats.json").write_text(json.dumps(stats, indent=2), encoding="utf-8")
    print(json.dumps(stats, indent=1))

    # ---- figures ---------------------------------------------------------------
    figures.style()
    figdir = OUT / "figures"

    fig, ax = plt.subplots(figsize=(figures.SINGLE_COL_W, 60 * figures.MM))
    for pts, mid, color, label in ((nl_points, nl_mid, figures.COLOR_NETLOGO, "NetLogo Fire"),
                                   (is_points, is_mid, figures.COLOR_INTELLISIM, "IntelliSim")):
        ax.plot(ps, [pt["perc_prob"] for pt in pts], "o-", ms=3, color=color,
                label=f"{label} (p_mid {mid:.3f})")
    ax.axvline(0.5927, color=figures.COLOR_REFERENCE, ls="--", lw=0.8, label="p_c 0.5927 (theory)")
    ax.set_xlabel("tree density p")
    ax.set_ylabel("percolation probability")
    ax.legend(frameon=False)
    figures.save(fig, figdir, "exp-f-percolation-curves")

    fig, ax = plt.subplots(figsize=(figures.SINGLE_COL_W, 60 * figures.MM))
    for byp, color, label in ((nl_byp, figures.COLOR_NETLOGO, "NetLogo Fire"),
                              (is_byp, figures.COLOR_INTELLISIM, "IntelliSim")):
        means = np.array([np.mean([b for b, _ in byp[p]]) for p in DENSITIES])
        sds = np.array([np.std([b for b, _ in byp[p]], ddof=1) for p in DENSITIES])
        ax.plot(ps, means, "o-", ms=3, color=color, label=label)
        ax.fill_between(ps, means - sds, means + sds, color=color, alpha=0.2, linewidth=0)
    ax.set_xlabel("tree density p")
    ax.set_ylabel("burned fraction (non-left-column trees)")
    ax.legend(frameon=False)
    figures.save(fig, figdir, "exp-f-burned-fraction")
    print("figures written to", figdir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
