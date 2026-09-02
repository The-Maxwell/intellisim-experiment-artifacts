"""EXP-D E2 stats (34-docking-protocol §4 E2 expectations, exploratory; D40 scale-down):
  (a) egress-time variance UP vs the SAME-SCALE rules-only reference (N=60)
  (b) mean total egress >= rules-only reference
  (c) non-degenerate decision-label mix (no single label > 90% overall)
  (d) LLM fallback rate < 5% of consultations (proxy: completeness + no errors)
plus measured cost (API calls, tokens incl. reasoning, $, wall-clock).

Baseline = the rules-only N=60 reference (ref-rules-n60/summary.json), the docked SGEM routing
at the same reduced scale (D40). For context we also cite the full-scale docked N=300 ensemble
(results/exp-d/stats.json: 381.63 s), but the pre-registered comparison is same-scale.
"""
from __future__ import annotations
import csv, gzip, json, statistics, sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
E2 = REPO / "results" / "exp-d" / "extension" / "e2"
REF = json.loads((E2 / "ref-rules-n60" / "summary.json").read_text())
DOCKED_N300 = json.loads((REPO / "results" / "exp-d" / "stats.json").read_text())["intellisim"]
PRICE = {"gpt-4.1-mini": (0.40, 1.60)}  # per 1M in/out (verified 2026-07-24)
SEEDS = [651, 652, 653]


def per_agent_egress_s(gz_path: Path) -> list[float]:
    last: dict[str, int] = {}
    with gzip.open(gz_path, "rt") as f:
        for r in csv.DictReader(f):
            if r.get("type") == "agent":
                rid = r["reference_id"]
                last[rid] = max(last.get(rid, 0), int(r["step"]))
    return [v * 0.5 for v in last.values()]  # 1 step = 0.5 s (D31)


def main() -> int:
    recs = []
    for s in SEEDS:
        p = E2 / f"run-{s}" / "metrics.json"
        if p.exists():
            recs.append(json.loads(p.read_text()))
    if not recs:
        print("no E2 run metrics yet"); return 1

    total_egress = [r["egress_time_s"] for r in recs]
    per_agent_sd, per_agent_p95, per_agent_max = [], [], []
    for s in SEEDS:
        gz = E2 / f"run-{s}" / "export.csv.gz"
        if gz.exists():
            eg = per_agent_egress_s(gz)
            per_agent_sd.append(statistics.pstdev(eg))
            eg.sort()
            per_agent_p95.append(eg[int(0.95 * len(eg))])
            per_agent_max.append(max(eg))

    agg: dict[str, int] = {}
    for r in recs:
        for k, v in (r.get("label_counts") or {}).items():
            agg[k] = agg.get(k, 0) + v
    tot_lbl = sum(agg.values()) or 1
    label_share = {k: round(v / tot_lbl, 4) for k, v in sorted(agg.items(), key=lambda x: -x[1])}
    max_share = max(label_share.values()) if label_share else 1.0

    pin, pout = PRICE["gpt-4.1-mini"]
    calls = sum((r.get("api_calls_total") or 0) for r in recs)
    ptok = sum((r.get("prompt_tokens") or 0) for r in recs)
    ctok = sum((r.get("completion_tokens") or 0) for r in recs)
    ttok = sum((r.get("total_tokens") or 0) for r in recs)
    rtok = sum((r.get("reasoning_tokens") or 0) for r in recs)
    cost = ptok * pin / 1e6 + ctok * pout / 1e6
    wall = [r.get("active_duration_ms") for r in recs if r.get("active_duration_ms")]

    e2_mean = statistics.mean(total_egress)
    e2_sd = statistics.pstdev(total_egress) if len(total_egress) > 1 else 0.0
    e2_pa_sd = statistics.mean(per_agent_sd) if per_agent_sd else None

    ref_mean, ref_pa_sd = REF["egress_mean_s"], REF["per_agent_sd_mean"]

    out = {
        "config": {"N": 60, "decision_frequency": 10, "reps": len(recs), "seeds": SEEDS,
                   "note": "D40 feasibility scale-down from N=300/F=5/5reps (capability demo, not parity)"},
        "all_condition_met": all(r.get("termination_reason") == "condition_met" for r in recs),
        "statuses": {r["status"]: sum(1 for x in recs if x["status"] == r["status"]) for r in recs},
        "e2_total_egress_s": {"values": total_egress, "mean": round(e2_mean, 2),
                              "sd": round(e2_sd, 2), "min": min(total_egress), "max": max(total_egress)},
        "e2_per_agent_egress_s": {"mean_sd": round(e2_pa_sd, 2) if e2_pa_sd else None,
                                  "mean_p95": round(statistics.mean(per_agent_p95), 1) if per_agent_p95 else None,
                                  "mean_max": round(statistics.mean(per_agent_max), 1) if per_agent_max else None},
        "ref_rules_n60": {"egress_mean_s": ref_mean, "egress_sd_s": REF["egress_sd_s"],
                          "per_agent_sd_mean": ref_pa_sd, "n": REF["n"]},
        "docked_n300_context": {"egress_mean_s": DOCKED_N300["mean_s"], "sd_s": DOCKED_N300["sd"]},
        "hypotheses": {
            "a_variance_up": {"metric": "per-agent egress SD (within-run)",
                              "e2": round(e2_pa_sd, 2) if e2_pa_sd else None, "ref": ref_pa_sd,
                              "pass": bool(e2_pa_sd and e2_pa_sd > ref_pa_sd)},
            "b_mean_ge_ref": {"e2_mean": round(e2_mean, 2), "ref_mean": ref_mean,
                              "pass": e2_mean >= ref_mean},
            "c_nondegenerate_mix": {"label_share": label_share, "max_share": round(max_share, 4),
                                    "pass": max_share <= 0.90},
            "d_fallback_lt_5pct": {"proxy": "no engine fallback counter; all condition_met + decisions recorded",
                                   "all_condition_met": all(r.get("termination_reason") == "condition_met" for r in recs)},
        },
        "cost": {"api_calls_total": calls, "prompt_tokens": ptok, "completion_tokens": ctok,
                 "reasoning_tokens": rtok, "total_tokens": ttok, "usd_list": round(cost, 4),
                 "price_per_1M": PRICE["gpt-4.1-mini"],
                 "active_s_mean": round(statistics.mean(wall) / 1000, 1) if wall else None,
                 "discovery_pilot_n300_usd": 3.53,
                 "note": "going-forward E2 spend (N=60 reps) only; the stopped N=300 discovery pilot cost ~$3.53 separately (D40)"},
    }
    (E2 / "stats.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
