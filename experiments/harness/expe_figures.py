"""EXP-E article figures (35-strategy-study-protocol §8):
  exp-e-cost-vs-strategy   measured API calls + tokens per condition (log scale) — the N x F / A x F story
  exp-e-label-share        stacked decision-label fractions per condition
  exp-e-egress             egress-time distribution per condition vs the none baseline
Reproducible: python -m harness.expe_figures
"""
from __future__ import annotations
import gzip, io, json, sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from harness import figures  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

OUT = REPO / "results" / "exp-e"
FIG = OUT / "figures"
ORDER = ["none", "archetype_decision", "archetype_decision-A2", "hybrid", "individual_decision", "archetype_full"]
LABELS4 = ["proceed_to_exit", "follow_crowd", "wait_briefly", "seek_alternate_route"]
LABEL_COLORS = {"proceed_to_exit": "#0072B2", "follow_crowd": "#009E73",
                "wait_briefly": "#E69F00", "seek_alternate_route": "#CC79A7"}
DISPLAY = {"none": "none", "archetype_decision": "arch-dec", "archetype_decision-A2": "arch-dec A2",
           "hybrid": "hybrid", "individual_decision": "indiv-dec", "archetype_full": "arch-full"}


def load_runs(cond: str) -> list[dict]:
    return [json.loads(p.read_text(encoding="utf-8")) for p in sorted((OUT / cond).glob("run-*/metrics.json"))]


def present() -> list[str]:
    return [c for c in ORDER if (OUT / c).exists() and load_runs(c)]


def egress_times(cond: str, seed: int) -> list[float]:
    p = OUT / cond / f"run-{seed}" / "export.csv.gz"
    if not p.exists():
        return []
    with gzip.open(p, "rb") as f:
        df = pd.read_csv(io.BytesIO(f.read()), low_memory=False)
    ag = df[df["type"] == "agent"] if "type" in df.columns else df
    idc = next((c for c in ("reference_id", "id") if c in ag.columns), None)
    if not idc:
        return []
    return [(int(s) + 1) * 0.3 for s in ag.groupby(idc)["step"].max()]


def fig_cost() -> None:
    figures.style()
    conds = present()
    calls = [np.mean([r.get("api_calls_total") or 0 for r in load_runs(c)]) for c in conds]
    toks = [np.mean([r.get("total_tokens") or 0 for r in load_runs(c)]) for c in conds]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(figures.DOUBLE_COL_W, figures.DOUBLE_COL_W * 0.34))
    x = np.arange(len(conds))
    ax1.bar(x, [max(c, 0.5) for c in calls], color=figures.COLOR_INTELLISIM)
    ax1.set_yscale("log"); ax1.set_ylabel("Mean LLM API calls / run")
    ax1.set_xticks(x); ax1.set_xticklabels([DISPLAY[c] for c in conds], rotation=30, ha="right")
    for xi, v in zip(x, calls):
        ax1.text(xi, max(v, 0.5), f"{v:.0f}", ha="center", va="bottom", fontsize=7)
    ax2.bar(x, [t / 1000 for t in toks], color=figures.COLOR_NETLOGO)
    ax2.set_ylabel("Mean tokens / run (thousands)")
    ax2.set_xticks(x); ax2.set_xticklabels([DISPLAY[c] for c in conds], rotation=30, ha="right")
    figures.save(fig, FIG, "exp-e-cost-vs-strategy")


def fig_label_share() -> None:
    figures.style()
    # decision-menu arms only (archetype_full uses full-control action intents, not the 4-label menu)
    conds = [c for c in present() if c not in ("none", "archetype_full")]
    fig, ax = plt.subplots(figsize=(figures.SINGLE_COL_W * 1.4, figures.SINGLE_COL_W))
    x = np.arange(len(conds))
    bottom = np.zeros(len(conds))
    for lbl in LABELS4:
        fracs = []
        for c in conds:
            tot = {}
            for r in load_runs(c):
                for k, v in (r.get("label_counts") or {}).items():
                    tot[k] = tot.get(k, 0) + v
            s = sum(tot.values()) or 1
            fracs.append(tot.get(lbl, 0) / s)
        ax.bar(x, fracs, bottom=bottom, label=lbl, color=LABEL_COLORS[lbl])
        bottom += np.array(fracs)
    ax.set_ylabel("Decision-label share"); ax.set_ylim(0, 1)
    ax.set_xticks(x); ax.set_xticklabels([DISPLAY[c] for c in conds], rotation=30, ha="right")
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.02), ncol=2, frameon=False, fontsize=7)
    figures.save(fig, FIG, "exp-e-label-share")


def fig_egress() -> None:
    figures.style()
    conds = present()
    data = []
    for c in conds:
        vals = []
        for r in load_runs(c):
            vals.extend(egress_times(c, r["seed"]))
        data.append(vals)
    fig, ax = plt.subplots(figsize=(figures.DOUBLE_COL_W * 0.6, figures.SINGLE_COL_W))
    bp = ax.boxplot(data, labels=[DISPLAY[c] for c in conds], showfliers=False, patch_artist=True)
    for patch in bp["boxes"]:
        patch.set_facecolor("#DDEEF6")
    ax.set_ylabel("Per-agent egress time (s)")
    ax.set_xticklabels([DISPLAY[c] for c in conds], rotation=30, ha="right")
    figures.save(fig, FIG, "exp-e-egress")


def main() -> int:
    FIG.mkdir(parents=True, exist_ok=True)
    fig_cost(); fig_label_share(); fig_egress()
    print(f"rendered 3 figures to {FIG}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
