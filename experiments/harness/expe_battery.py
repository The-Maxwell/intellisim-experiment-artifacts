"""EXP-E battery (35-strategy-study-protocol §3, §4): run strategy conditions, collect
cost + behavior metrics per run.

Conditions map to (model_id, agent-type-implied strategy). Strategy type is `decision` for the
LLM arms and `none` for the rules-only arm; individual-vs-archetype is the model's agent `type`.

Per run we record: execution_runs (steps, active_duration_ms, termination_reason, status),
token_usage (total + by_purpose simulation_decision + by_run), the U3 step export (incl. the
`decision` column), and the label distribution. Logical consultations are COMPUTED (the engine
exposes only API `calls`): archetype = A x D(T); individual = N x D(T), D(T)=floor(T/5).
"""
from __future__ import annotations
import copy, gzip, json, sys, time
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
from harness.intellisim_client import IntelliSimClient  # noqa: E402
from harness import artifacts  # noqa: E402

import pandas as pd  # noqa: E402

OUT = REPO / "results" / "exp-e"
TARGET = {"provider_uid": "openai", "model_uid": "gpt-4.1-mini"}
STEPS_CAP = 300
IDS = json.loads((OUT / "reference-model" / "model-ids.json").read_text(encoding="utf-8"))

# condition -> (model_id, strategy_kind, N agents, A archetypes)
CONDITIONS = {
    "none":                {"model": IDS["none_frozen_v2"], "strategy": "none",     "N": 100, "A": 1},
    "archetype_decision":  {"model": IDS["exp-E-decision"], "strategy": "decision", "N": 100, "A": 1},
    "archetype_decision-A2": {"model": IDS["exp-E-A2"],     "strategy": "decision", "N": 100, "A": 2},
    "individual_decision": {"model": IDS["exp-E-individual"], "strategy": "decision", "N": 100, "A": 100},
    "hybrid": {"model": IDS.get("exp-E-hybrid", ""), "strategy": "hybrid", "N": 100, "A": 11},
    "archetype_full": {"model": IDS.get("exp-E-archetype_full", ""), "strategy": "full", "N": 100, "A": 1},
}


def make_base_sim(c: IntelliSimClient, condition: str) -> str:
    spec = CONDITIONS[condition]
    sim = c.create_simulation(spec["model"], name=f"exp-E-{condition}-base", steps=STEPS_CAP,
                              seed=3001)  # fixed placement seed; run seeds (301..) never touch placement (D16)
    sid = sim["id"]
    c.wait_until(sid, {"ready", "failed"}, timeout_s=180)
    artifacts.register_simulation("EXP-E", f"exp-E-{condition}-base", sid, spec["model"],
                                  f"strategy={spec['strategy']}", "", "active")
    return sid


def run_rep(c: IntelliSimClient, base_sid: str, seed: int, condition: str) -> dict:
    spec = CONDITIONS[condition]
    dup = c.duplicate_simulation(base_sid, name=f"exp-E-{condition}-rep{seed}")
    sid = dup["id"]
    artifacts.register_simulation("EXP-E", f"exp-E-{condition}-rep{seed}", sid, spec["model"],
                                  f"seed={seed}, strategy={spec['strategy']}", "1", "active")
    c.set_run_seed(sid, seed)
    # D38: POST /run's exec-target OVERRIDE is validated against simulation_execution
    # unconditionally (run_service.go:171), rejecting decision-capable mini targets. The
    # model-level exec target (gpt-4.1-mini, set in expe_setup) validates correctly against
    # the strategy-derived capability via ValidateRunnable, so we run WITHOUT an override.
    c.run(sid, llm_execution_target=None)
    try:
        c.control(sid, "set_speed", speed_ms=1)
    except Exception:
        pass
    fin = c.wait_until(sid, {"finished", "stopped", "failed"}, interval_s=3, timeout_s=5400)
    rd = OUT / condition / f"run-{seed}"
    rd.mkdir(parents=True, exist_ok=True)
    # full simulation record (token_usage, execution_runs, statistics)
    (rd / "run.json").write_text(json.dumps(fin, indent=1), encoding="utf-8")
    # export steps (has decision column)
    csv_path = rd / "export.csv"
    c.export_steps(sid, str(csv_path), format="csv")
    df = pd.read_csv(csv_path, low_memory=False)
    with open(csv_path, "rb") as fi, gzip.open(str(csv_path) + ".gz", "wb", compresslevel=9) as fo:
        fo.write(fi.read())
    csv_path.unlink()

    runs = fin.get("execution_runs") or []
    last = runs[-1] if runs else {}
    T = int(last.get("steps_completed") or 0)
    tok = fin.get("token_usage") or {}
    total = tok.get("total") or {}
    by_purpose = {p.get("purpose"): p for p in (tok.get("by_purpose") or [])}
    dec = by_purpose.get("simulation_decision") or {}
    D_T = T // 5
    logical_pred = spec["A"] * D_T if condition != "none" else 0
    # measured decision events from export (agent rows with a non-empty decision, decision steps)
    dec_events = 0
    label_counts: dict[str, int] = {}
    if "decision" in df.columns:
        ag = df[(df.get("type") == "agent")] if "type" in df.columns else df
        d = ag[ag["decision"].notna() & (ag["decision"].astype(str).str.len() > 0)]
        dec_events = int(len(d))
        for v in d["decision"].astype(str):
            for lbl in v.split(","):
                lbl = lbl.strip()
                if lbl:
                    label_counts[lbl] = label_counts.get(lbl, 0) + 1
    rec = {
        "sim_id": sid, "seed": seed, "condition": condition, "status": fin.get("status"),
        "termination_reason": last.get("termination_reason"), "steps": T, "D_T": D_T,
        "active_duration_ms": last.get("active_duration_ms"),
        "api_calls_total": total.get("calls"), "api_calls_decision": dec.get("calls"),
        "prompt_tokens": dec.get("prompt_tokens") or total.get("prompt_tokens"),
        "completion_tokens": dec.get("completion_tokens") or total.get("completion_tokens"),
        "reasoning_tokens": dec.get("reasoning_tokens") or total.get("reasoning_tokens"),
        "total_tokens": total.get("total_tokens"),
        "logical_consultations_pred": logical_pred,
        "decision_events_measured": dec_events,
        "label_counts": label_counts,
    }
    (rd / "metrics.json").write_text(json.dumps(rec, indent=1), encoding="utf-8")
    print(f"[{condition}] seed {seed}: status={rec['status']} T={T} api_calls={rec['api_calls_total']} "
          f"tok={rec['total_tokens']} dec_events={dec_events} labels={label_counts}", flush=True)
    return rec


if __name__ == "__main__":
    mode = sys.argv[1]
    cli = IntelliSimClient()
    if mode == "pilot":
        conds = sys.argv[2:] or list(CONDITIONS)
        for cond in conds:
            base = make_base_sim(cli, cond)
            run_rep(cli, base, 301, cond)
    elif mode == "run":
        cond = sys.argv[2]; seed = int(sys.argv[3])
        base = make_base_sim(cli, cond)
        run_rep(cli, base, seed, cond)
    elif mode == "battery":
        # remaining reps (seeds 302..305) per condition; LLM runs strictly sequential (protocol §1)
        conds = sys.argv[2].split(",") if len(sys.argv) > 2 else list(CONDITIONS)
        seeds = [int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else [302, 303, 304, 305]
        for cond in conds:
            base = make_base_sim(cli, cond)
            for seed in seeds:
                run_rep(cli, base, seed, cond)
    else:
        raise SystemExit(f"unknown mode {mode}")
