"""EXP-E budget projection (35-strategy-study-protocol §6): recompute the study-total cost
from MEASURED pilot per-run tokens + verified pricing. Hard cap $15 (EXP-E + EXP-D E2, D32).

Pricing verified 2026-07-24 (per 1M tokens): gpt-4.1-mini $0.40 in / $1.60 out;
gpt-4o-mini $0.15 in / $0.60 out. Records the rates used.
"""
from __future__ import annotations
import json, sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "results" / "exp-e"
PRICE = {"gpt-4.1-mini": {"in": 0.40, "out": 1.60}, "gpt-4o-mini": {"in": 0.15, "out": 0.60},
         "gpt-4o": {"in": 2.50, "out": 10.00}}
MODEL = "gpt-4.1-mini"
CAP_USD = 15.0

# planned reps per condition (full protocol §2)
PLANNED = {"none": 5, "archetype_decision": 5, "archetype_decision-A2": 5,
           "individual_decision": 5, "hybrid": 5, "archetype_full": 2}


def run_cost(prompt: int, completion: int, model: str = MODEL) -> float:
    p = PRICE[model]
    return (prompt or 0) / 1e6 * p["in"] + (completion or 0) / 1e6 * p["out"]


def load_pilot(cond: str) -> dict | None:
    p = OUT / cond / "run-301" / "metrics.json"
    if not p.exists():
        return None
    return json.loads(p.read_text(encoding="utf-8"))


def main() -> int:
    rows = []
    spent = 0.0
    for cond in ("none", "archetype_decision", "archetype_decision-A2", "individual_decision"):
        m = load_pilot(cond)
        if not m:
            rows.append({"condition": cond, "pilot": "MISSING"})
            continue
        pt, ct = m.get("prompt_tokens") or 0, m.get("completion_tokens") or 0
        cost1 = run_cost(pt, ct)
        spent += cost1
        reps = PLANNED.get(cond, 5)
        rows.append({
            "condition": cond, "pilot_T": m["steps"], "pilot_prompt": pt, "pilot_completion": ct,
            "pilot_total_tokens": m.get("total_tokens"), "pilot_api_calls": m.get("api_calls_total"),
            "pilot_cost_usd": round(cost1, 4),
            "planned_reps": reps,
            "proj_remaining_cost_usd": round(cost1 * (reps - 1), 4),  # pilot already spent as rep 1
            "proj_full_cost_usd": round(cost1 * reps, 4),
        })
    # hybrid/archetype_full projected from analogues (no pilot): hybrid ~ 11x archetype per-consultation
    proj_full = sum(r.get("proj_full_cost_usd", 0) for r in rows if isinstance(r.get("proj_full_cost_usd"), (int, float)))
    summary = {
        "pricing_per_1M": PRICE, "model": MODEL, "cap_usd": CAP_USD,
        "pilot_spend_usd": round(spent, 4),
        "rows": rows,
        "projected_core_full_cost_usd": round(proj_full, 4),
        "note": "core = none+archetype+A2+individual at planned reps; hybrid/archetype_full excluded here (no pilot / stretch).",
    }
    (OUT / "budget.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
