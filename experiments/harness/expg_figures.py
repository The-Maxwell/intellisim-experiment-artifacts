"""EXP-G article figures (51-protocol §9): final-size-vs-R0 anchor + I(t) mean curves.

Reproducible rebuild:  python -m harness.expg_figures
Outputs (PDF + 300-dpi PNG) to results/exp-g/figures/:
  exp-g-finalsize-vs-R0   observed final size (both tools, mean+95% CI) + analytic z(R0)
  exp-g-It-mean-curves    mean I(t)/N per point, both tools, with light per-rep spaghetti
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import brentq

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
from harness.stats import mean_ci_t  # noqa: E402
from harness import figures  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

OUT = REPO / "results" / "exp-g"
FIG = OUT / "figures"
N = 200
R0_INDEX = {"lo": 1.5, "med": 2.1, "hi": 2.7}
PAIRS = [("lo", 10), ("med", 20), ("hi", 40)]


def _is_curves(point: str) -> list[list[int]]:
    curves = []
    for line in (OUT / "intellisim" / f"point-{point}" / "curves.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            curves.append(json.loads(line)["It"])
    return curves


def _epidem_curves(chance: int) -> list[list[int]]:
    df = pd.read_csv(OUT / "netlogo" / "sweep" / "raw" / "behaviorspace.csv", skiprows=6)
    df.columns = [c.strip() for c in df.columns]
    inf = [c for c in df.columns if "infected" in c][0]
    out = []
    sub = df[df["infection-chance"] == chance]
    for _, g in sub.groupby("[run number]"):
        g = g.sort_values("[step]")
        out.append([int(v) for v in g[inf].tolist()])
    return out


def _mean_curve(curves: list[list[int]]) -> np.ndarray:
    """Pad each I(t) to the max length with 0 (post-burnout) and average, as fraction of N."""
    L = max(len(c) for c in curves)
    M = np.zeros((len(curves), L))
    for i, c in enumerate(curves):
        M[i, : len(c)] = c
    return M.mean(axis=0) / N


def _is_final_vals(point: str) -> np.ndarray:
    man = json.loads((OUT / "intellisim" / "manifest.json").read_text(encoding="utf-8"))
    return np.array([r["final_size"] for r in man["runs"]
                     if r["point"] == point and r.get("status") == "finished"], float)


def _epidem_final_vals(chance: int) -> np.ndarray:
    epi = json.loads((OUT / "netlogo" / "sweep" / "metrics.json").read_text(encoding="utf-8"))
    return np.array(epi[str(chance)]["final_vals"], float)


def fig_finalsize_vs_r0() -> None:
    figures.style()
    fig, ax = plt.subplots(figsize=(figures.SINGLE_COL_W, figures.SINGLE_COL_W * 0.85))
    # analytic well-mixed final-size curve
    def _z(r):
        try:
            return brentq(lambda z: 1 - np.exp(-r * z) - z, 1e-6, 1 - 1e-9)
        except ValueError:
            return 0.0  # no non-trivial root at R0 <= 1
    r0s = np.linspace(1.0, 3.0, 200)
    zs = [_z(r) for r in r0s]
    ax.plot(r0s, zs, "--", color=figures.COLOR_REFERENCE, lw=1.2,
            label="Analytic (well-mixed) $z$")
    xs = [R0_INDEX[p] for p, _ in PAIRS]
    for tool, color, getter, dx in (
        ("IntelliSim", figures.COLOR_INTELLISIM, lambda p, c: _is_final_vals(p), -0.015),
        ("epiDEM Basic", figures.COLOR_NETLOGO, lambda p, c: _epidem_final_vals(c), +0.015),
    ):
        means, los, his = [], [], []
        for p, c in PAIRS:
            v = getter(p, c)
            m, lo, hi = mean_ci_t(v)
            means.append(m); los.append(m - lo); his.append(hi - m)
        ax.errorbar([x + dx for x in xs], means, yerr=[los, his], fmt="o-", color=color,
                    capsize=2.5, lw=1.2, ms=4, label=tool)
    ax.set_xlabel("Empirical $R_0$ (index-tracing)")
    ax.set_ylabel("Final size  $R(\\infty)/N$")
    ax.set_xticks(xs)
    ax.set_ylim(0, 1.0)
    ax.legend(loc="upper left", frameon=False)
    figures.save(fig, FIG, "exp-g-finalsize-vs-R0")


def fig_it_mean_curves() -> None:
    figures.style()
    fig, axes = plt.subplots(1, 3, figsize=(figures.DOUBLE_COL_W, figures.DOUBLE_COL_W * 0.32),
                             sharey=True)
    for ax, (point, chance) in zip(axes, PAIRS):
        is_c = _is_curves(point)
        ep_c = _epidem_curves(chance)
        for c in is_c:
            ax.plot(np.arange(len(c)), np.array(c) / N, color=figures.COLOR_INTELLISIM,
                    alpha=0.08, lw=0.5)
        for c in ep_c:
            ax.plot(np.arange(len(c)), np.array(c) / N, color=figures.COLOR_NETLOGO,
                    alpha=0.08, lw=0.5)
        mi = _mean_curve(is_c); me = _mean_curve(ep_c)
        ax.plot(np.arange(len(mi)), mi, color=figures.COLOR_INTELLISIM, lw=1.6,
                label="IntelliSim")
        ax.plot(np.arange(len(me)), me, color=figures.COLOR_NETLOGO, lw=1.6,
                label="epiDEM Basic")
        ax.set_title(f"{point}  ($R_0\\approx{R0_INDEX[point]}$, chance {chance}%)")
        ax.set_xlabel("Step")
        ax.set_xlim(0, 120)
    axes[0].set_ylabel("Infected fraction  $I(t)/N$")
    axes[0].legend(loc="upper right", frameon=False)
    figures.save(fig, FIG, "exp-g-It-mean-curves")


def main() -> int:
    fig_finalsize_vs_r0()
    fig_it_mean_curves()
    print(f"rendered 2 figures to {FIG}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
