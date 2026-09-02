"""EXP-D E2 rules-only N=60 reference (D40): the docked SGEM routing at N=60, 3 reps with
placement (generation-seed) variation, no LLM. Baseline for the E2 variance/mean comparison.
"""
from __future__ import annotations
import csv, gzip, json, statistics, sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
from harness.intellisim_client import IntelliSimClient  # noqa: E402
from harness import artifacts  # noqa: E402

OUT = REPO / "results" / "exp-d" / "extension" / "e2" / "ref-rules-n60"
MODEL = json.loads((REPO / "results" / "exp-d" / "extension" / "e2" / "ref-model-id.json").read_text())["exp-D-E2-ref-rules-n60"]
SEEDS = [671, 672, 673]
STEPS_CAP = 1000


def egress_and_peragent(gz):
    last = {}
    with gzip.open(gz, "rt") as f:
        for r in csv.DictReader(f):
            if r.get("type") == "agent":
                rid = r["reference_id"]
                last[rid] = max(last.get(rid, 0), int(r["step"]))
    tot = (max(last.values()) if last else 0) * 0.5
    pa = [v * 0.5 for v in last.values()]
    return tot, pa


def main() -> int:
    c = IntelliSimClient()
    OUT.mkdir(parents=True, exist_ok=True)
    recs = []
    for seed in SEEDS:
        sim = c.create_simulation(MODEL, name=f"exp-D-E2-ref-rules-n60-rep{seed}", steps=STEPS_CAP, seed=seed)
        sid = sim["id"]
        c.wait_until(sid, {"ready", "failed"}, timeout_s=300)
        artifacts.register_simulation("EXP-D", f"exp-D-E2-ref-rules-n60-rep{seed}", sid, MODEL,
                                      f"gen_seed={seed}, rules-only ref", "", "active")
        c.run(sid, llm_execution_target=None)
        try:
            c.control(sid, "set_speed", speed_ms=1)
        except Exception:
            pass
        fin = c.wait_until(sid, {"finished", "stopped", "failed"}, interval_s=3, timeout_s=1800)
        rd = OUT / f"run-{seed}"
        rd.mkdir(parents=True, exist_ok=True)
        csv_path = rd / "export.csv"
        c.export_steps(sid, str(csv_path), format="csv")
        with open(csv_path, "rb") as fi, gzip.open(str(csv_path) + ".gz", "wb", compresslevel=9) as fo:
            fo.write(fi.read())
        csv_path.unlink()
        runs = fin.get("execution_runs") or []
        last = runs[-1] if runs else {}
        tot, pa = egress_and_peragent(str(rd / "export.csv.gz"))
        rec = {"sim_id": sid, "seed": seed, "status": fin.get("status"),
               "termination_reason": last.get("termination_reason"),
               "steps": last.get("steps_completed"), "egress_time_s": tot,
               "per_agent_egress_sd": round(statistics.pstdev(pa), 2) if len(pa) > 1 else 0.0}
        (rd / "metrics.json").write_text(json.dumps(rec, indent=1), encoding="utf-8")
        recs.append(rec)
        print(f"[REF] seed {seed}: {rec['status']} term={rec['termination_reason']} "
              f"egress={tot}s per_agent_sd={rec['per_agent_egress_sd']}", flush=True)
    tots = [r["egress_time_s"] for r in recs]
    summary = {"n": len(recs), "egress_mean_s": round(statistics.mean(tots), 2),
               "egress_sd_s": round(statistics.pstdev(tots), 2) if len(tots) > 1 else 0.0,
               "per_agent_sd_mean": round(statistics.mean(r["per_agent_egress_sd"] for r in recs), 2),
               "reps": recs}
    (OUT / "summary.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    print("REF SUMMARY:", json.dumps(summary), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
