"""EXP-E determinism gate (35-strategy-study-protocol §7.0): the `none` arm, same U1 seed
twice -> byte-identical canonical series. (The none arm is the determinism control; LLM arms
are nondeterministic by construction — LLM sampling.)"""
from __future__ import annotations
import gzip, hashlib, io, json, sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
from harness.intellisim_client import IntelliSimClient  # noqa: E402
from harness import artifacts  # noqa: E402
import harness.expe_battery as B  # noqa: E402
import pandas as pd  # noqa: E402

OUT = REPO / "results" / "exp-e" / "determinism"


def canon_hash(sid: str, c: IntelliSimClient) -> str:
    tmp = OUT / f"{sid}.csv"
    OUT.mkdir(parents=True, exist_ok=True)
    c.export_steps(sid, str(tmp), format="csv")
    df = pd.read_csv(tmp, low_memory=False)
    tmp.unlink()
    cols = [x for x in ("step", "id", "x", "y", "state", "type", "uid") if x in df.columns]
    key = [x for x in ("step", "id") if x in df.columns]
    canon = df[cols].sort_values(key).to_csv(index=False)
    return hashlib.sha256(canon.encode()).hexdigest()


def main() -> int:
    c = IntelliSimClient()
    base = B.make_base_sim(c, "none")
    hashes = []
    for k in (1, 2):
        dup = c.duplicate_simulation(base, name=f"exp-E-none-determinism-run{k}")
        sid = dup["id"]
        artifacts.register_simulation("EXP-E", f"exp-E-none-determinism-run{k}", sid,
                                      B.CONDITIONS["none"]["model"], "seed 301", "", "active")
        c.set_run_seed(sid, 301)
        c.run(sid, llm_execution_target=None)
        try:
            c.control(sid, "set_speed", speed_ms=1)
        except Exception:
            pass
        c.wait_until(sid, {"finished", "stopped", "failed"}, interval_s=2, timeout_s=600)
        hashes.append({"run": k, "sim_id": sid, "sha256": canon_hash(sid, c)})
        print(f"run {k}: {sid} sha={hashes[-1]['sha256'][:16]}...", flush=True)
    identical = hashes[0]["sha256"] == hashes[1]["sha256"]
    res = {"seed": 301, "identical": identical, "runs": hashes}
    (OUT / "result.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(f"DETERMINISM GATE (none): {'PASS (identical)' if identical else 'FAIL'}", flush=True)
    return 0 if identical else 1


if __name__ == "__main__":
    sys.exit(main())
