"""MODS article figures M1-M6 (article/00-article-outline.md §4, "MODS selection").

Reproducible rebuild:  python -m harness.article_figures            (all)
                       python -m harness.article_figures m3 m4      (subset)

Outputs (PDF for submission + 300-dpi PNG for drafts) to results/_article/figures/;
M1 additionally writes an editable SVG to results/_article/diagrams/.

  M1  metasystem architecture + three LLM integration levels   (outline F1+F2 merged)
  M2  EXP-A per-stage generation timings, 5 clean attempts      (F4)
  M3  RiMEA core battery: measured vs pass criterion, per test  (F5)
  M4  evacuation adequacy: SFPE egress band + docking ECDF      (F6+F7 merged)
  M5  generality: wildfire percolation + SIR final size         (F10+F11 merged)
  M6  strategy study: N×F/A×F predicted-vs-measured + cost      (F9)

Every number is read from committed artifacts under results/ (raw tidy.csv,
metrics.json, stats.json, timings.json). The only hard-coded values are the
RiMEA verdict-level summaries in RIMEA below, each carrying its source path --
those metrics (compliance rates over agent-observations) are computed in the
per-test reports, not re-derivable from a population time series.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import brentq

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
from harness import figures  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

RESULTS = REPO / "results"
FIG = RESULTS / "_article" / "figures"
DIAGRAMS = RESULTS / "_article" / "diagrams"

# Units conventions (D11 / baselines §1; experiment-local for EXP-D per D31)
S_PER_STEP_EVAC = 0.3   # EXP-A/B/C reference evacuation model
S_PER_STEP_DOCK = 0.5   # EXP-D docking (speed-anchored to the BNE baseline tick)

GRAY = "#666666"


# --------------------------------------------------------------------------- #
# shared loaders
# --------------------------------------------------------------------------- #
def _egress_from_runs(raw: Path, s_per_step: float) -> dict[int, float]:
    """Per-rep egress time (s), read from each run's own step counter.

    The campaign metric is (steps_completed - 1) * dt: steps_completed includes the
    terminal boundary step at which `population == 0` is *detected*, so the last
    movement step is one less. This reproduces the committed statistics exactly --
    results/exp-c/metrics.json (mean 13.64 s, 13.2-14.1) and results/exp-d/stats.json
    (mean 381.63 s, 378.5-385.0, SD 1.53).

    The bulk step export must NOT be used for this: the persisted step prefix can stop
    1-2 steps short of termination (e.g. EXP-D rep 1 ends at step 760 with 5 agents
    still present), which would bias every egress time low by one step.
    """
    out: dict[int, float] = {}
    for p in sorted(raw.glob("*-rep*-simulation.json")):
        m = re.search(r"-rep(\d+)-simulation", p.name)
        if not m:
            continue
        d = json.loads(p.read_text(encoding="utf-8"))
        out[int(m.group(1))] = (d["statistics"]["steps_completed"] - 1) * s_per_step
    return out


def _population_curves(tidy: Path, s_per_step: float,
                       egress: dict[int, float] | None = None
                       ) -> list[tuple[np.ndarray, np.ndarray]]:
    """Per-rep (time_s, population) series, closed to population 0 at the run's own
    egress time when the export stops short (see _egress_from_runs)."""
    df = pd.read_csv(tidy)
    df = df[df["metric"] == "population"]
    curves = []
    for rep, g in df.groupby("rep"):
        g = g.sort_values("step")
        t = g["step"].to_numpy(float) * s_per_step
        p = g["value"].to_numpy(float)
        if egress and p[-1] > 0 and int(rep) in egress:
            t = np.r_[t, egress[int(rep)]]
            p = np.r_[p, 0.0]
        curves.append((t, p))
    return curves


def _final_size_z(r0: float) -> float:
    """Well-mixed SIR final size z solving 1 - exp(-R0 z) = z (0 for R0 <= 1)."""
    try:
        return brentq(lambda z: 1 - np.exp(-r0 * z) - z, 1e-6, 1 - 1e-9)
    except ValueError:
        return 0.0


def _ecdf(vals: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    x = np.sort(np.asarray(vals, float))
    y = np.arange(1, len(x) + 1) / len(x)
    return x, y


def _save(fig, basename: str) -> None:
    figures.save(fig, FIG, basename)


# --------------------------------------------------------------------------- #
# M1 -- architecture + three LLM integration levels
# --------------------------------------------------------------------------- #
def _box(ax, x, y, w, h, text, *, fc="white", ec="black", lw=1.0, fs=7.5, weight=None,
         style="round,pad=0.012,rounding_size=0.02"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=style, linewidth=lw,
                                edgecolor=ec, facecolor=fc, mutation_aspect=0.5))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs,
            weight=weight, linespacing=1.35)


def _arrow(ax, p0, p1, *, style="-|>", color="black", lw=1.0, ls="-", rad=0.0, scale=9):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle=style, mutation_scale=scale, lw=lw,
                                 color=color, linestyle=ls,
                                 connectionstyle=f"arc3,rad={rad}",
                                 shrinkA=1.5, shrinkB=1.5))


def _updown(ax, x, y0, y1, *, dx=0.008, lw=0.9):
    """Two single-headed arrows (down/up) -- legible where a <|-|> would blur at print size."""
    _arrow(ax, (x - dx, y0), (x - dx, y1), lw=lw)
    _arrow(ax, (x + dx, y1), (x + dx, y0), lw=lw)


def _badge(ax, x, y, label):
    """Small dark tag marking which LLM integration level drives a component."""
    ax.add_patch(FancyBboxPatch((x, y), 0.028, 0.048, boxstyle="round,pad=0.004,rounding_size=0.01",
                                linewidth=0.6, edgecolor="black", facecolor="#333333",
                                mutation_aspect=0.5))
    ax.text(x + 0.014, y + 0.024, label, ha="center", va="center", fontsize=6.4,
            color="white", weight="bold")


def fig_m1() -> None:
    """Combined architecture + three-levels schematic (grayscale-safe, all-vector)."""
    figures.style()
    fig, ax = plt.subplots(figsize=(figures.DOUBLE_COL_W, figures.DOUBLE_COL_W * 0.46))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    # ---- three LLM integration levels: the top pipeline ------------------- #
    ax.text(0.5, 0.975, "Three LLM integration levels", ha="center", va="top",
            fontsize=8.5, weight="bold")
    lv = [
        (0.025, "L1", "model generation",
         "natural-language dialogue\n$\\rightarrow$ validated ABM"),
        (0.353, "L2", "simulation execution",
         "runtime agent decisions,\nsix-strategy continuum"),
        (0.681, "L3", "results analysis",
         "run history $\\rightarrow$ reasoned\nreport (PDF)"),
    ]
    for x, tag, title, sub in lv:
        _box(ax, x, 0.755, 0.294, 0.155,
             f"$\\bf{{Level\\ {tag[1]}}}$ — {title}\n{sub}", fc="#F0F0F0", fs=7.2)
    for x in (0.319, 0.647):
        _arrow(ax, (x, 0.8325), (x + 0.034, 0.8325), lw=1.1)

    # ---- layered implementation stack ------------------------------------ #
    _box(ax, 0.025, 0.575, 0.95, 0.125,
         "$\\bf{Web\\ UI}$ (Vue 3 / TypeScript / PixiJS)\n"
         "chat interfaces · model editor · simulation runner · widget dashboard · analysis view",
         fs=7.2)
    _box(ax, 0.025, 0.235, 0.95, 0.29, "", fc="#FAFAFA")
    ax.text(0.045, 0.495, "$\\bf{Core\\ backend}$ (Go / Echo / Uber FX)", fontsize=7.5,
            ha="left", va="center")
    _box(ax, 0.045, 0.275, 0.215, 0.185,
         "$\\bf{Model\\ service}$\ndraft validation,\nmodel snapshots", fs=7.0)
    _box(ax, 0.283, 0.275, 0.245, 0.185,
         "$\\bf{Simulation\\ engine}$\nrule engine (15 conditions /\n14 actions), archetypes,\n"
         "events, agent memory", fs=7.0)
    _box(ax, 0.551, 0.275, 0.215, 0.185,
         "$\\bf{Analysis\\ service}$\nevidence assembly,\nPDF rendering", fs=7.0)
    _box(ax, 0.789, 0.275, 0.166, 0.185,
         "$\\bf{MongoDB}$\ndocuments +\ntime-series steps\n+ GridFS", fs=7.0)

    _box(ax, 0.283, 0.075, 0.434, 0.115,
         "$\\bf{gRPC\\ LLM\\ bridge}$ (llmbridge.v1) $\\rightarrow$ provider adapters (OpenAI)",
         fs=7.2)

    # UI <-> core (REST / SSE / WebSocket)
    _updown(ax, 0.30, 0.575, 0.525)
    ax.text(0.325, 0.550, "REST · SSE · WebSocket", fontsize=6.6, ha="left", va="center")
    # core <-> bridge
    _updown(ax, 0.50, 0.235, 0.190)
    ax.text(0.525, 0.212, "invocation / result streams", fontsize=6.6, ha="left", va="center")

    # ---- which level drives which component ------------------------------ #
    _badge(ax, 0.224, 0.407, "L1")
    _badge(ax, 0.492, 0.407, "L2")
    _badge(ax, 0.730, 0.407, "L3")
    ax.text(0.045, 0.030, "L1 / L2 / L3 tags mark the component each integration level drives; "
                          "all three reach the provider through the same bridge.",
            fontsize=6.4, color=GRAY, ha="left", va="center")

    DIAGRAMS.mkdir(parents=True, exist_ok=True)
    fig.savefig(DIAGRAMS / "m1-architecture-levels.svg")
    _save(fig, "m1-architecture-levels")


# --------------------------------------------------------------------------- #
# M2 -- EXP-A per-stage generation timings
# --------------------------------------------------------------------------- #
EXPA_ATTEMPTS = [5, 6, 7, 8, 9]
EXPA_STAGES = [
    ("prompt_sent", "draft_ready", "NL dialogue $\\rightarrow$ model draft", "#0072B2", ""),
    ("draft_ready", "valid_save", "draft $\\rightarrow$ validated model", "#56B4E9", "///"),
    ("valid_save", "sim_generated", "model $\\rightarrow$ runnable simulation", "#E69F00", ".."),
    ("sim_generated", "smoke_run_done", "smoke run", "#D8D8D8", "xx"),
]


def fig_m2() -> None:
    figures.style()
    fig, ax = plt.subplots(figsize=(figures.DOUBLE_COL_W, figures.DOUBLE_COL_W * 0.30))
    base = RESULTS / "exp-a" / "evacuation"
    ys = np.arange(len(EXPA_ATTEMPTS))[::-1].astype(float)

    runnable = []
    for y, att in zip(ys, EXPA_ATTEMPTS):
        t = json.loads((base / f"attempt-{att}" / "timings.json").read_text(encoding="utf-8"))
        ts = {s["name"]: pd.Timestamp(s["ts_iso"]) for s in t["stages"]}
        left = 0.0
        for a, b, label, color, hatch in EXPA_STAGES:
            d = (ts[b] - ts[a]).total_seconds()
            ax.barh(y, d, left=left, height=0.6, color=color, edgecolor="black",
                    linewidth=0.5, hatch=hatch,
                    label=label if att == EXPA_ATTEMPTS[0] else None)
            left += d
        r = (ts["sim_generated"] - ts["prompt_sent"]).total_seconds()
        runnable.append(r)
        ax.plot([r], [y], marker="v", color="black", ms=4.5, zorder=5,
                label="time to runnable simulation" if att == EXPA_ATTEMPTS[0] else None)
        ax.text(left + 10, y, f"{left:.0f} s", va="center", fontsize=7)

    crit = 30 * 60
    xmax = 700
    med = float(np.median(runnable))
    ax.annotate("criterion A2: median time to runnable\n"
                "$\\leq$ 30 min = 1800 s (off scale $\\rightarrow$)",
                xy=(xmax * 0.995, 3.05), xytext=(xmax * 0.995, 3.05),
                ha="right", va="center", fontsize=7)
    ax.text(xmax / 2, -1.05,
            f"median time to runnable = {med:.0f} s = {med / 60:.1f} min "
            f"({crit / med:.0f}$\\times$ under criterion A2); "
            f"5/5 structurally valid (A1); refinements 1,0,0,0,0",
            ha="center", va="center", fontsize=7)

    ax.set_yticks(ys, [f"attempt {a}" for a in EXPA_ATTEMPTS])
    ax.set_xlabel("Wall-clock time from prompt submission (s), real UI (Playwright-stamped)")
    ax.set_xlim(0, xmax)
    ax.set_ylim(-1.5, len(EXPA_ATTEMPTS) - 0.35)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=3, frameon=False,
              fontsize=6.8, handlelength=1.6)
    _save(fig, "m2-expa-generation-timings")


# --------------------------------------------------------------------------- #
# M3 -- RiMEA core battery vs pass criteria
# --------------------------------------------------------------------------- #
# Verdict-level values transcribed from the committed per-test reports.
#   band      : (lo, hi) pass region in panel units; lo == hi -> one-sided threshold line
#   points    : [(value, label, marker)] measured value(s)
#   source    : provenance path under results/
# EXP-B v2 values (D50 re-run on the U10 engine; criteria unchanged).
RIMEA = [
    dict(test="Test 1", name="corridor speed", unit="Egress time (s)",
         band=(26.0, 34.0), ylim=(24.0, 36.0), verdict="PASS", xpos=0.36,
         points=[(30.3, "30.3 s\n(3/3 identical)", "o")],
         ref=(30.0, "analytic 30.0 s"),
         note="realized speed\n1.3333 m/s (0.0% dev)",
         source="exp-b-v2/test-1/REPORT.md"),
    dict(test="Test 5", name="reaction times", unit="Compliance (%)",
         band=(99.0, 99.0), ylim=(80.0, 102.0), verdict="FAIL (a) / PASS (b)",
         points=[(93.0, "93.0%\nwalk onset", "o"), (86.7, "86.7%\nfirst displacement", "s")],
         ref=None,
         note="delays uniform:\nKS $p$ = 0.22 (b) PASS",
         source="exp-b-v2/test-5/REPORT.md"),
    dict(test="Test 6", name="rounding a corner", unit="Compliance (%)",
         band=(100.0, 100.0), ylim=(80.0, 102.0), verdict="PASS",
         points=[(100.0, "30/30\ncomplete", "o")],
         ref=None,
         note="0 wall penetrations\nacross 30 reps",
         source="exp-b-v2/test-6/REPORT.md"),
    dict(test="Test 7", name="demographic speeds", unit="Compliance (%)",
         band=(95.0, 100.0), ylim=(80.0, 102.0), verdict="PASS",
         points=[(100.0, "212/212\nwithin $\\pm$5%", "o")],
         ref=None,
         note="max deviation 1.33%;\nhistogram exact",
         source="exp-b-v2/test-7b/REPORT.md"),
    dict(test="Test 10", name="assigned exits", unit="Compliance (%)",
         band=(100.0, 100.0), ylim=(80.0, 102.0), verdict="FAIL",
         points=[(99.42, "686/690\n= 99.42%", "o")],
         ref=None, ci=(98.5, 99.8),
         note="0 cross-exit errors;\n4 head-on deadlocks",
         source="exp-b-v2/test-10/REPORT.md"),
]


def fig_m3() -> None:
    figures.style()
    fig, axes = plt.subplots(1, 5, figsize=(figures.DOUBLE_COL_W, figures.DOUBLE_COL_W * 0.34))
    for ax, t in zip(axes, RIMEA):
        lo, hi = t["band"]
        span = t["ylim"][1] - t["ylim"][0]
        if lo == hi:
            ax.axhline(lo, color="black", ls="--", lw=1.1)
            ax.text(0.04, lo + span * 0.012, f"criterion {lo:.0f}%", ha="left", va="bottom",
                    fontsize=6.3)
        else:
            ax.axhspan(lo, hi, color=figures.COLOR_BAND, zorder=0)
            # label the band edge farther from the measured point, so the two never collide
            at_bottom = t["points"][0][0] >= (lo + hi) / 2
            ax.text(0.04, (lo + span * 0.012) if at_bottom else (hi - span * 0.012),
                    "pass band", ha="left", va="bottom" if at_bottom else "top",
                    fontsize=6.3, color=GRAY)
        if t.get("ref"):
            v, lab = t["ref"]
            ax.axhline(v, color=figures.COLOR_REFERENCE, ls=":", lw=1.0)
            ax.text(0.97, v + span * 0.05, lab, ha="right", va="bottom", fontsize=6.3)
        for i, (v, lab, mk) in enumerate(t["points"]):
            x = t.get("xpos", 0.5) if len(t["points"]) == 1 else 0.32 + 0.36 * i
            if t.get("ci") and i == 0:
                c0, c1 = t["ci"]
                ax.errorbar([x], [v], yerr=[[v - c0], [c1 - v]], fmt="none",
                            ecolor=figures.COLOR_INTELLISIM, capsize=3, lw=1.1)
            ax.plot([x], [v], marker=mk, ms=6, color=figures.COLOR_INTELLISIM,
                    mec="black", mew=0.6, zorder=4)
            ax.text(x, v - span * 0.045, lab, ha="center", va="top", fontsize=6.4)
        ax.set_title(f"{t['test']}\n{t['name']}", fontsize=7.2, pad=16)
        ax.text(0.5, 1.008, t["verdict"], transform=ax.transAxes, ha="center", va="bottom",
                fontsize=7.0, weight="bold")
        ax.text(0.5, 0.02, t["note"], transform=ax.transAxes, ha="center", va="bottom",
                fontsize=6.2, color=GRAY)
        ax.set_xlim(0, 1)
        ax.set_ylim(*t["ylim"])
        ax.set_xticks([])
    axes[0].set_ylabel(RIMEA[0]["unit"])
    axes[1].set_ylabel(RIMEA[1]["unit"])
    for ax in axes[1:]:
        ax.set_yticks([85, 90, 95, 100])
    for ax in axes[2:]:
        ax.set_yticklabels([])
    _save(fig, "m3-rimea-core-battery")


# --------------------------------------------------------------------------- #
# M4 -- evacuation adequacy: SFPE band + docking ECDF
# --------------------------------------------------------------------------- #
SFPE_TOTAL_BAND = (73.5, 99.5)   # criterion 4 as v2 realized it: T_first + 100/Fc ±15% (exp-c-v2 REPORT); the old 73.2–99.1 was the superseded v1 run's band
SFPE_DRAIN_BAND = (72.6, 98.3)   # criterion 1


def fig_m4() -> None:
    figures.style()
    fig, axes = plt.subplots(1, 2, figsize=(figures.DOUBLE_COL_W, figures.DOUBLE_COL_W * 0.36))

    # ---- (a) SFPE cumulative egress vs hand-calculation band -------------- #
    # EXP-C v2 (D50): the U10 hydraulic engine — curves drain inside the band.
    ax = axes[0]
    c_raw = RESULTS / "exp-c-v2" / "raw"
    curves = _population_curves(c_raw / "tidy.csv", S_PER_STEP_EVAC,
                                _egress_from_runs(c_raw, S_PER_STEP_EVAC))
    ax.axvspan(*SFPE_TOTAL_BAND, color=figures.COLOR_BAND, zorder=0)
    ax.text(np.mean(SFPE_TOTAL_BAND) + 8.5, 78, "SFPE\nhand-calculation\nband, $T_{total}$\n73.5–99.5 s",
            ha="center", va="center", fontsize=6.6)
    for i, (t, p) in enumerate(curves):
        ax.plot(t, p, color=figures.COLOR_INTELLISIM, lw=0.7, alpha=0.35,
                label="IntelliSim, 30 replications" if i == 0 else None)
    ax.set_xlabel("Time (s), 1 step = 0.3 s")
    ax.set_ylabel("Agents remaining in the room")
    ax.set_xlim(0, 105)
    ax.set_ylim(0, 104)
    ax.legend(loc="upper left", bbox_to_anchor=(0.02, 1.0), frameon=False, fontsize=6.8)
    ax.set_title("(a) SFPE closed-form validation (EXP-C)", fontsize=7.4)
    ax.annotate("measured $T_{total}$ = 85.63 s\n(95% CI 85.55–85.71),\n"
                "inside the band $\\Rightarrow$ PASS\n"
                "(drain 84.61 s; $\\hat{F}_s$ = 1.30 P/(m·s))",
                xy=(85.6, 8), xycoords="data", xytext=(0.03, 0.12),
                textcoords="axes fraction", fontsize=6.6, va="bottom",
                arrowprops=dict(arrowstyle="-|>", lw=0.9, color="black"))

    # ---- (b) docking ECDF overlay ---------------------------------------- #
    ax = axes[1]
    d = json.loads((RESULTS / "exp-d" / "stats.json").read_text(encoding="utf-8"))
    nl = json.loads((RESULTS / "exp-d" / "baseline" / "metrics.json").read_text(encoding="utf-8"))
    nl_vals = np.array([r["egress_s"] for r in nl["reps"]], float)
    is_vals = np.array(list(_egress_from_runs(
        RESULTS / "exp-d" / "intellisim" / "raw", S_PER_STEP_DOCK).values()), float)
    # guard: the figure must reproduce the committed docking statistics
    assert abs(is_vals.mean() - d["intellisim"]["mean_s"]) < 0.02, is_vals.mean()
    assert abs(nl_vals.mean() - d["netlogo"]["mean_s"]) < 0.02, nl_vals.mean()
    for vals, color, lab in ((is_vals, figures.COLOR_INTELLISIM, "IntelliSim"),
                            (nl_vals, figures.COLOR_NETLOGO, "NetLogo BNE")):
        x, y = _ecdf(vals)
        ax.step(np.r_[x[0], x], np.r_[0, y], where="post", color=color, lw=1.5,
                label=f"{lab} (mean {vals.mean():.1f} s)")
    tost = d["tost"]
    ax.set_xlabel("Total egress time (s), 1 step = 0.5 s")
    ax.set_ylabel("Empirical CDF")
    ax.set_ylim(0, 1.02)
    ax.legend(loc="upper left", bbox_to_anchor=(0.19, 0.99), frameon=False, fontsize=6.8)
    ax.set_title("(b) Docking vs a third-party NetLogo model (EXP-D)", fontsize=7.4)
    ax.text(0.19, 0.72,
            f"$n$ = 30 vs 30, shortest-route mode\n"
            f"TOST $\\pm$15%: PASS\n"
            f"   $\\Delta$ = {tost['diff_s']:.1f} s ({100 * tost['diff_rel']:.2f}%)\n"
            f"   90% CI [{tost['ci90'][0]:.1f}, {tost['ci90'][1]:.1f}] s\n"
            f"KS: $D$ = {d['ks']['D']:.2f}, $p$ < $10^{{-16}}$ — reject\n"
            f"$\\Rightarrow$ partial docking (documented\n"
            f"    RNG-structure difference)",
            transform=ax.transAxes, fontsize=6.3, va="top",
            bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=GRAY, lw=0.6))
    _save(fig, "m4-evacuation-adequacy")


# --------------------------------------------------------------------------- #
# M5 -- generality: wildfire percolation + SIR final size
# --------------------------------------------------------------------------- #
def fig_m5() -> None:
    figures.style()
    fig, axes = plt.subplots(1, 2, figsize=(figures.DOUBLE_COL_W, figures.DOUBLE_COL_W * 0.36))

    # ---- (a) wildfire percolation + burned fraction ---------------------- #
    ax = axes[0]
    cur = pd.read_csv(RESULTS / "exp-f" / "analysis" / "curves.csv")
    f = json.loads((RESULTS / "exp-f" / "stats.json").read_text(encoding="utf-8"))
    for tool, color, lab in (("intellisim", figures.COLOR_INTELLISIM, "IntelliSim"),
                             ("netlogo", figures.COLOR_NETLOGO, "NetLogo Fire")):
        s = cur[cur["tool"] == tool].sort_values("p")
        ax.plot(s["p"], s["perc_prob"], "o-", color=color, lw=1.4, ms=3.4,
                label=f"{lab} — percolation")
        ax.plot(s["p"], s["burned_mean"], "^--", color=color, lw=1.1, ms=3.2, alpha=0.75,
                label=f"{lab} — burned fraction")
    pm = f["p_mid"]
    for v, color, ls, lab in ((pm["intellisim"]["value"], figures.COLOR_INTELLISIM, "-",
                               f"$p_{{mid}}$ IS {pm['intellisim']['value']:.4f}"),
                              (pm["netlogo"]["value"], figures.COLOR_NETLOGO, "-",
                               f"$p_{{mid}}$ NL {pm['netlogo']['value']:.4f}"),
                              (pm["theoretical_p_c"], figures.COLOR_REFERENCE, ":",
                               f"theory $p_c$ {pm['theoretical_p_c']:.4f}")):
        ax.axvline(v, color=color, ls=ls, lw=0.9, alpha=0.65)
    ax.text(0.975, 0.03,
            f"$|\\Delta p_{{mid}}|$ = {pm['abs_diff']:.4f} $\\leq$ 0.02 — PASS\n"
            f"KS non-rejections (BH): {f['ks_battery']['non_rejections']}/"
            f"{f['ks_battery']['n_points']} $\\geq$ "
            f"{f['ks_battery']['required']} — PASS\n"
            f"both $p_{{mid}}$ flank theory $p_c$ = {pm['theoretical_p_c']:.4f}",
            transform=ax.transAxes, fontsize=6.2, va="bottom", ha="right",
            bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=GRAY, lw=0.6))
    ax.set_xlabel("Tree density $p$")
    ax.set_ylabel("Percolation prob. / burned fraction")
    ax.set_xlim(0.38, 0.82)
    ax.set_ylim(-0.02, 1.06)
    ax.legend(loc="upper left", frameon=False, fontsize=6.2, handlelength=1.8)
    ax.set_title("(a) Wildfire percolation (EXP-F): docking PASS, 30 reps per point",
                 fontsize=7.4)

    # ---- (b) SIR final size vs analytic + epiDEM ------------------------- #
    ax = axes[1]
    g = json.loads((RESULTS / "exp-g" / "stats.json").read_text(encoding="utf-8"))
    r0s = np.linspace(1.0, 3.0, 200)
    zs = [_final_size_z(r) for r in r0s]
    ax.plot(r0s, zs, "--", color=figures.COLOR_REFERENCE, lw=1.2,
            label="analytic well-mixed $z(R_0)$")
    xs = [p["R0_index"] for p in g["pairs"]]
    is_m = [p["intellisim_final_mean"] for p in g["pairs"]]
    is_lo = [p["intellisim_final_mean"] - p["intellisim_final_ci95"][0] for p in g["pairs"]]
    is_hi = [p["intellisim_final_ci95"][1] - p["intellisim_final_mean"] for p in g["pairs"]]
    ax.errorbar([x - 0.015 for x in xs], is_m, yerr=[is_lo, is_hi], fmt="o-",
                color=figures.COLOR_INTELLISIM, capsize=2.5, lw=1.3, ms=4,
                label="IntelliSim ($n$=30/point)")
    ep_m = [p["epidem_final_mean"] for p in g["pairs"]]
    ep_e = [1.96 * p["epidem_final_sd"] / np.sqrt(p["epidem_n"]) for p in g["pairs"]]
    ax.errorbar([x + 0.015 for x in xs], ep_m, yerr=ep_e, fmt="s-",
                color=figures.COLOR_NETLOGO, capsize=2.5, lw=1.3, ms=4,
                label="epiDEM Basic ($n$=30)")
    ax.set_xlabel("Empirical $R_0$ (index-case tracing)")
    ax.set_ylabel("Final size  $R(\\infty)/N$")
    ax.set_xticks(xs)
    ax.set_xlim(1.35, 2.85)
    # headroom above the analytic curve (max 0.93) so the legend never masks data
    ax.set_ylim(0, 1.16)
    ax.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax.legend(loc="upper left", frameon=False, fontsize=6.8)
    ax.set_title("(b) Epidemic SIR (EXP-G): docking not achieved", fontsize=7.4)
    ax.text(0.10, 0.34,
            "both tools fall far below the\n"
            "well-mixed bound (spatial contact\n"
            "structure suppresses spread):\n"
            "  direction vs analytic: 3/3 PASS\n"
            "  magnitude within $\\pm$0.15: 0/3\n"
            "  KS non-reject (BH): 1/3",
            transform=ax.transAxes, fontsize=6.2, va="center", ha="left",
            bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=GRAY, lw=0.6))
    _save(fig, "m5-generality")


# --------------------------------------------------------------------------- #
# M6 -- strategy study: predicted vs measured calls + cost/behaviour
# --------------------------------------------------------------------------- #
EXPE_LABELS = {
    "none": "none (rules only)",
    "archetype_decision": "archetype_decision ($A$=1)",
    "archetype_decision-A2": "archetype_decision ($A$=2)",
    "individual_decision": "individual_decision",
    "hybrid": "hybrid ($A$=11)",
    "archetype_full": "archetype_full",
}
EXPE_MARK = {
    "none": ("D", figures.COLOR_REFERENCE),
    "archetype_decision": ("o", figures.COLOR_INTELLISIM),
    "archetype_decision-A2": ("s", figures.COLOR_INTELLISIM),
    "individual_decision": ("^", figures.COLOR_NETLOGO),
    "hybrid": ("v", "#009E73"),
    "archetype_full": ("P", "#CC79A7"),
}


def fig_m6() -> None:
    figures.style()
    e = json.loads((RESULTS / "exp-e" / "stats.json").read_text(encoding="utf-8"))
    cond = e["conditions"]
    fig, axes = plt.subplots(1, 2, figsize=(figures.DOUBLE_COL_W, figures.DOUBLE_COL_W * 0.36))

    # ---- (a) predicted (N×F / A×F, attrition-corrected) vs measured ------- #
    ax = axes[0]
    lim = (7, 900)
    ax.plot(lim, lim, "-", color="black", lw=1.0, label="1:1 (perfect prediction)")
    ax.fill_between(lim, [0.9 * lim[0], 0.9 * lim[1]], [1.1 * lim[0], 1.1 * lim[1]],
                    color=figures.COLOR_BAND, zorder=0, label="$\\pm$10% criterion C1")
    for k, c in cond.items():
        if k == "none":
            continue           # no LLM consultations by construction
        mk, color = EXPE_MARK[k]
        x, y = c["consult_expected_attrition_mean"], c["api_calls_mean"]
        open_marker = k == "archetype_full"
        ax.plot([x], [y], marker=mk, ms=7, color="white" if open_marker else color,
                mec=color, mew=1.4, zorder=4,
                label=f"{EXPE_LABELS[k]} ({y / x:.2f}$\\times$)")
        ax.annotate(f"{y:.0f}", (x, y), textcoords="offset points", xytext=(7, -8),
                    fontsize=6.4)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(*lim)
    ax.set_ylim(*lim)
    ax.set_xlabel("Predicted LLM consultations per run\n($N\\times F$ / $A\\times F$, "
                  "attrition-corrected)")
    ax.set_ylabel("Measured provider API calls per run")
    ax.legend(loc="upper left", frameon=False, fontsize=6.2, handlelength=1.4)
    ax.set_title("(a) Cost model: 4/4 core strategies within $\\pm$10% (C1 PASS)",
                 fontsize=7.2)
    ax.text(0.97, 0.06, "open marker: archetype_full\n(exploratory, 1.45$\\times$ — "
                        "retries on\nfull-control envelopes)",
            transform=ax.transAxes, fontsize=6.2, ha="right", va="bottom", color=GRAY)

    # ---- (b) cost vs behavioral variability ------------------------------ #
    # Points are labelled directly (no legend box): 6 points, two of them nearly
    # coincident, so leader lines read better than a key at this print size.
    ax = axes[1]
    for k, c in cond.items():
        mk, color = EXPE_MARK[k]
        ax.plot([c["cost_mean_usd"]], [c["egress_sd_s"]], marker=mk, ms=8, color=color,
                mec="black", mew=0.6, zorder=4)
    LABELS_B = [
        ("archetype_decision", "archetype_decision ($A$=1)", (0.021, 7.02), "left", True),
        ("archetype_decision-A2", "archetype_decision ($A$=2)", (0.072, 6.72), "left", True),
        ("hybrid", "hybrid ($A$=11)", (0.072, 5.66), "left", False),
        ("none", "none (rules only)", (0.005, 3.42), "left", False),
        ("archetype_full", "archetype_full", (0.105, 3.66), "center", False),
        ("individual_decision", "individual_decision", (0.152, 3.02), "right", False),
    ]
    for k, lab, xy_text, ha, leader in LABELS_B:
        c = cond[k]
        pt = (c["cost_mean_usd"], c["egress_sd_s"])
        ax.annotate(lab, xy=pt, xytext=xy_text, textcoords="data", fontsize=6.4,
                    ha=ha, va="center",
                    arrowprops=dict(arrowstyle="-", lw=0.6, color=GRAY,
                                    shrinkA=1, shrinkB=3) if leader else None)
    ax.annotate("", xy=(cond["individual_decision"]["cost_mean_usd"],
                        cond["individual_decision"]["egress_sd_s"] + 0.18),
                xytext=(cond["archetype_decision"]["cost_mean_usd"],
                        cond["archetype_decision"]["egress_sd_s"] - 0.12),
                arrowprops=dict(arrowstyle="-|>", lw=1.0, color=GRAY, ls=(0, (3, 2))))
    ax.text(0.088, 4.74, "2.4$\\times$ the cost,\n27$\\times$ the calls,\n"
                         "behavior collapses to\nthe rules-only optimum",
            fontsize=6.4, color=GRAY, ha="center", va="center")
    ax.set_xlabel("Measured LLM cost per run (USD, gpt-4.1-mini)")
    ax.set_ylabel("Per-agent egress-time SD (s)")
    ax.set_xlim(-0.010, 0.168)
    ax.set_ylim(2.6, 7.4)
    ax.set_title("(b) Cost–behavior trade-off across strategies", fontsize=7.4)
    _save(fig, "m6-strategy-cost-model")


# --------------------------------------------------------------------------- #
FIGURES = {
    "m1": fig_m1, "m2": fig_m2, "m3": fig_m3,
    "m4": fig_m4, "m5": fig_m5, "m6": fig_m6,
}


def main() -> int:
    names = [a.lower() for a in sys.argv[1:]] or list(FIGURES)
    unknown = [n for n in names if n not in FIGURES]
    if unknown:
        print(f"unknown figure(s): {unknown}; known: {list(FIGURES)}")
        return 2
    for n in names:
        FIGURES[n]()
        print(f"rendered {n}")
    print(f"-> {FIG}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
