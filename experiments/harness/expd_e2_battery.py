"""EXP-D E2 battery (34-docking-protocol §4 E2): run the archetype_decision extension of the
docked BNE-corridor model, 5 reps (run seeds 651-655), collect egress + decision-label + cost
metrics per run. Mirrors expe_battery mechanics.

  pilot            -> base sim + 1 rep (seed 651), for the cost/wall-clock projection
  run  <seed>      -> base sim + that one rep
  battery <seeds>  -> base sim + each seed (default 651..655)

Base sim placement seed fixed (2901); run seeds vary the per-agent decision-sampling RNG only
(distribution mode; D16 run-seed semantics). D38: run WITHOUT a per-run exec-target override
(the model-level gpt-4.1-mini target validates via the strategy-derived capability).
"""
from __future__ import annotations
import gzip, json, sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
from harness.intellisim_client import IntelliSimClient  # noqa: E402
from harness import artifacts  # noqa: E402
import pandas as pd  # noqa: E402

OUT = REPO / "results" / "exp-d" / "extension" / "e2"
MODEL = json.loads((OUT / "model-id.json").read_text(encoding="utf-8"))["exp-D-E2-decision"]
STEPS_CAP = 1000  # D40: N reduced to 60, egress far shorter than the N=300 docked ~763 steps
PLACEMENT_SEED = 2901
A = 1  # one archetype


def make_base_sim(c: IntelliSimClient) -> str:
    sim = c.create_simulation(MODEL, name="exp-D-E2-decision-base", steps=STEPS_CAP, seed=PLACEMENT_SEED)
    sid = sim["id"]
    c.wait_until(sid, {"ready", "failed"}, timeout_s=300)
    artifacts.register_simulation("EXP-D", "exp-D-E2-decision-base", sid, MODEL,
                                  "strategy=archetype_decision", "", "active")
    return sid


def run_rep(c: IntelliSimClient, base_sid: str, seed: int) -> dict:
    dup = c.duplicate_simulation(base_sid, name=f"exp-D-E2-decision-rep{seed}")
    sid = dup["id"]
    artifacts.register_simulation("EXP-D", f"exp-D-E2-decision-rep{seed}", sid, MODEL,
                                  f"seed={seed}, strategy=archetype_decision", "1", "active")
    c.set_run_seed(sid, seed)
    c.run(sid, llm_execution_target=None)  # D38: model-level target, no override
    try:
        c.control(sid, "set_speed", speed_ms=1)
    except Exception:
        pass
    fin = c.wait_until(sid, {"finished", "stopped", "failed"}, interval_s=3, timeout_s=7200)
    rd = OUT / f"run-{seed}"
    rd.mkdir(parents=True, exist_ok=True)
    (rd / "run.json").write_text(json.dumps(fin, indent=1), encoding="utf-8")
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
    logical_pred = A * D_T  # archetype: A calls per due step

    # per-agent egress step: last step each reference_id appears (proxy for exit time)
    egress_steps = []
    dec_events = 0
    label_counts: dict[str, int] = {}
    if "type" in df.columns:
        ag = df[df["type"] == "agent"]
    else:
        ag = df
    if "reference_id" in ag.columns and "step" in ag.columns:
        egress_steps = ag.groupby("reference_id")["step"].max().tolist()
    if "decision" in ag.columns:
        d = ag[ag["decision"].notna() & (ag["decision"].astype(str).str.len() > 0)]
        dec_events = int(len(d))
        for v in d["decision"].astype(str):
            for lbl in v.split(","):
                lbl = lbl.strip()
                if lbl:
                    label_counts[lbl] = label_counts.get(lbl, 0) + 1

    rec = {
        "sim_id": sid, "seed": seed, "status": fin.get("status"),
        "termination_reason": last.get("termination_reason"), "steps": T, "D_T": D_T,
        "egress_time_s": T * 0.5,  # 1 step = 0.5 s (EXP-D units, D31)
        "active_duration_ms": last.get("active_duration_ms"),
        "api_calls_total": total.get("calls"), "api_calls_decision": dec.get("calls"),
        "prompt_tokens": dec.get("prompt_tokens") or total.get("prompt_tokens"),
        "completion_tokens": dec.get("completion_tokens") or total.get("completion_tokens"),
        "reasoning_tokens": dec.get("reasoning_tokens") or total.get("reasoning_tokens"),
        "total_tokens": total.get("total_tokens"),
        "logical_consultations_pred": logical_pred,
        "decision_events_measured": dec_events,
        "label_counts": label_counts,
        "per_agent_egress_steps": egress_steps,
    }
    (rd / "metrics.json").write_text(json.dumps(rec, indent=1), encoding="utf-8")
    print(f"[E2] seed {seed}: status={rec['status']} term={rec['termination_reason']} T={T} "
          f"egress={rec['egress_time_s']}s api_calls={rec['api_calls_total']} tok={rec['total_tokens']} "
          f"dec_events={dec_events} labels={label_counts}", flush=True)
    return rec


if __name__ == "__main__":
    mode = sys.argv[1]
    cli = IntelliSimClient()
    if mode == "pilot":
        base = make_base_sim(cli)
        (OUT / "base-sim.json").write_text(json.dumps({"base_sid": base}, indent=1), encoding="utf-8")
        run_rep(cli, base, 651)
    elif mode == "run":
        seed = int(sys.argv[2])
        bs = OUT / "base-sim.json"
        base = json.loads(bs.read_text())["base_sid"] if bs.exists() else make_base_sim(cli)
        run_rep(cli, base, seed)
    elif mode == "battery":
        seeds = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else [651, 652, 653, 654, 655]
        bs = OUT / "base-sim.json"
        base = json.loads(bs.read_text())["base_sid"] if bs.exists() else make_base_sim(cli)
        for seed in seeds:
            rd = OUT / f"run-{seed}" / "metrics.json"
            if rd.exists():
                print(f"[E2] seed {seed}: already done, skipping", flush=True)
                continue
            run_rep(cli, base, seed)
    else:
        raise SystemExit(f"unknown mode {mode}")
