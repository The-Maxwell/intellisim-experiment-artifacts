"""EXP-G determinism gate (51-protocol §3.5): same U1 seed twice -> byte-identical I(t)."""
from __future__ import annotations
import hashlib, json, sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
from harness.intellisim_client import IntelliSimClient  # noqa: E402
from harness.expg_battery import make_sim_for_beta, run_and_curve  # noqa: E402
from harness import artifacts  # noqa: E402

OUT = REPO / "results" / "exp-g" / "intellisim" / "determinism"


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    c = IntelliSimClient()
    beta, seed = 0.18, 8888
    base = make_sim_for_beta(c, beta, "exp-G-determinism-base")
    hashes = []
    for k in (1, 2):
        dup = c.duplicate_simulation(base, name=f"exp-G-determinism-run{k}")
        did = dup["id"]
        artifacts.register_simulation("EXP-G", f"exp-G-determinism-run{k}", did,
                                      "6a610f08ff82d466bf2307b7", f"beta={beta}, seed {seed}", "", "active")
        r = run_and_curve(c, did, seed=seed, raw_dir=OUT, tag=f"det-run{k}")
        series = json.dumps(r["It"], separators=(",", ":"))
        h = hashlib.sha256(series.encode()).hexdigest()
        hashes.append({"run": k, "sim_id": did, "steps": r["steps"], "sha256": h, "It_len": len(r["It"])})
        print(f"run {k}: steps={r['steps']} sha256={h[:16]}...", flush=True)
    identical = hashes[0]["sha256"] == hashes[1]["sha256"]
    res = {"beta": beta, "seed": seed, "identical": identical, "runs": hashes}
    (OUT / "result.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(f"DETERMINISM GATE: {'PASS (identical)' if identical else 'FAIL (divergent)'}", flush=True)
    return 0 if identical else 1


if __name__ == "__main__":
    sys.exit(main())
