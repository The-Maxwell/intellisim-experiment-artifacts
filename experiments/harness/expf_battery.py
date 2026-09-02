"""EXP-F IntelliSim density-sweep battery (41-protocol §4, D34 realization).

Per (density p, rep): duplicate the 61x61 base sim, PUT harness-sampled manual
tree placement (N = round(p*3721) DISTINCT cells, RNG seeded per (p, rep)),
run rules-only, wait, export CSV(.gz), compute burned fraction (non-left-column,
D34 metric) + right-edge percolation, append to the manifest.

Usage:
  python -m harness.expf_battery pilot    # 3 reps x {0.50, 0.59, 0.70}
  python -m harness.expf_battery main     # 30 reps x 17 densities (resumable)
  python -m harness.expf_battery determinism
"""
from __future__ import annotations

import copy
import gzip
import hashlib
import io
import json
import random
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import pandas as pd

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
from harness.intellisim_client import IntelliSimClient, simulation_to_update_request  # noqa: E402
from harness import artifacts  # noqa: E402

MODEL_ID = "6a61096cff82d466bffc5105"
BASE_SIM = "6a61096cff82d466bffc510b"
W = H = 61
CELLS = W * H  # 3721
DENSITIES_MAIN = [0.40, 0.45, 0.50, 0.55, 0.56, 0.57, 0.58, 0.59, 0.60,
                  0.61, 0.62, 0.63, 0.64, 0.65, 0.70, 0.75, 0.80]
DENSITIES_PILOT = [0.50, 0.59, 0.70]
SEED_BASE = 40000  # placement seed = SEED_BASE + int(p*100)*100 + rep
STEPS_CAP = 400
CONCURRENCY = 3
POLL_S = 5
RUN_TIMEOUT_S = 3600

OUT = REPO / "results" / "exp-f" / "intellisim"


def n_trees(p: float) -> int:
    import decimal
    return int(decimal.Decimal(p * CELLS).quantize(0, rounding=decimal.ROUND_HALF_UP))


def placement_seed(p: float, rep: int) -> int:
    return SEED_BASE + int(round(p * 100)) * 100 + rep


def sample_cells(p: float, rep: int) -> list[tuple[int, int]]:
    rng = random.Random(placement_seed(p, rep))
    idx = rng.sample(range(CELLS), n_trees(p))
    return [(i % W, i // W) for i in idx]


def run_one(c: IntelliSimClient, p: float, rep: int, raw_dir: Path, tmpl_agents) -> dict:
    name = f"exp-F-p{p:.2f}-rep{rep}"
    row = {"density": p, "rep": rep, "seed": placement_seed(p, rep), "sim_id": None,
           "status": "harness_error", "steps": None, "error": None}
    try:
        dup = c.duplicate_simulation(BASE_SIM, name=name)
        sid = dup["id"]
        row["sim_id"] = sid
        artifacts.register_simulation("EXP-F", name, sid, MODEL_ID,
                                      f"duplicate-of {BASE_SIM}, manual placement seed {row['seed']}, N={n_trees(p)}",
                                      "1", "active")
        sim = c.get_simulation(sid)
        tmpl = copy.deepcopy(tmpl_agents[0])
        agents = []
        for i, (x, y) in enumerate(sample_cells(p, rep), start=1):
            a = copy.deepcopy(tmpl)
            a["id"] = i
            a["agent_uid"] = "tree"
            a["position"] = {"x": x, "y": y}
            agents.append(a)
        body = simulation_to_update_request(sim)
        body["agents"] = agents
        c.update_simulation(sid, body)

        c.run(sid)
        try:
            c.control(sid, "set_speed", speed_ms=1)
        except Exception:
            pass
        fin = c.wait_until(sid, {"finished", "stopped", "failed"},
                           interval_s=POLL_S, timeout_s=RUN_TIMEOUT_S)
        runs = fin.get("execution_runs") or []
        last = runs[-1] if runs else {}
        row["status"] = fin.get("status")
        row["termination_reason"] = last.get("termination_reason")
        row["steps"] = last.get("steps_completed")
        row["active_ms"] = last.get("active_duration_ms")

        csv_path = raw_dir / f"{sid}-p{p:.2f}-rep{rep}-steps.csv"
        c.export_steps(sid, str(csv_path), format="csv")
        df = pd.read_csv(csv_path, low_memory=False)
        ag = df[df["type"] == "agent"]
        final_step = int(ag["step"].max())
        fin_rows = ag[ag["step"] == final_step]
        n_all = n_trees(p)
        # D34 metric: exclude left-column trees on both sides
        placed = sample_cells(p, rep)
        n_left = sum(1 for (x, _) in placed if x == 0)
        ash_rows = fin_rows[fin_rows["uid"] == "ash"]
        ash_nonleft = int((ash_rows["x"] > 0).sum())
        # denominator: non-left-column trees, minus col-1 trees is NOT excluded (NetLogo initial-trees
        # counts col>0 trees; col-1 trees are in both denominator and burned set on both sides)
        denom = n_all - n_left
        row["burned_frac"] = round(ash_nonleft / denom, 6) if denom else None
        row["percolated"] = bool(((fin_rows["uid"] == "ash") & (fin_rows["x"] == W - 1)).any())
        row["n_trees"] = n_all
        row["files"] = {"steps": csv_path.name + ".gz"}
        with open(csv_path, "rb") as fi, gzip.open(str(csv_path) + ".gz", "wb", compresslevel=9) as fo:
            fo.write(fi.read())
        csv_path.unlink()
    except Exception as e:  # noqa: BLE001
        row["error"] = str(e)[:400]
    return row


def load_manifest(path: Path) -> dict:
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {"experiment": None, "model_id": MODEL_ID, "base_sim_id": BASE_SIM,
            "world": f"{W}x{H}", "steps_cap": STEPS_CAP, "runs": []}


def battery(kind: str) -> int:
    if kind == "pilot":
        densities, reps, outdir = DENSITIES_PILOT, 3, OUT / "pilot-61"
    else:
        densities, reps, outdir = DENSITIES_MAIN, 30, OUT / "sweep-61"
    raw = outdir / "raw"
    raw.mkdir(parents=True, exist_ok=True)
    man_path = raw / "manifest.json"
    man = load_manifest(man_path)
    man["experiment"] = f"exp-F-{kind}-61"
    done = {(r["density"], r["rep"]) for r in man["runs"] if r.get("status") == "finished"}

    c = IntelliSimClient()
    base = c.get_simulation(BASE_SIM)
    tmpl_agents = base.get("agents") or []
    assert tmpl_agents, "base sim has no agents to use as a template"
    (raw / "model-snapshot.json").write_text(json.dumps(c.get_model_snapshot(BASE_SIM), indent=2), encoding="utf-8")

    jobs = [(p, k) for p in densities for k in range(1, reps + 1) if (p, k) not in done]
    print(f"{len(jobs)} runs pending ({len(done)} already finished)")
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=CONCURRENCY) as pool:
        futs = {pool.submit(run_one, c, p, k, raw, tmpl_agents): (p, k) for p, k in jobs}
        n_done = 0
        for fut in as_completed(futs):
            row = fut.result()
            man["runs"] = [r for r in man["runs"] if not (r["density"] == row["density"] and r["rep"] == row["rep"])]
            man["runs"].append(row)
            man_path.write_text(json.dumps(man, indent=2), encoding="utf-8")
            n_done += 1
            print(f"[{n_done}/{len(jobs)}] p={row['density']} rep={row['rep']}: {row['status']} "
                  f"steps={row['steps']} bf={row.get('burned_frac')} perc={row.get('percolated')} "
                  f"({row.get('error') or 'ok'})", flush=True)
    print(f"battery {kind} done in {round((time.time()-t0)/60, 1)} min")
    return 0


def determinism() -> int:
    """Same manual placement run twice -> identical burned set (spec §4.2)."""
    c = IntelliSimClient()
    base = c.get_simulation(BASE_SIM)
    tmpl_agents = base.get("agents") or []
    raw = OUT / "determinism" / "raw"
    raw.mkdir(parents=True, exist_ok=True)
    hashes = []
    for tag in ("det-a", "det-b"):
        row = run_one(c, 0.59, 99, raw, tmpl_agents)
        src = raw / (row["files"]["steps"])
        with gzip.open(src, "rb") as f:
            df = pd.read_csv(io.BytesIO(f.read()), low_memory=False)
        ag = df[df["type"] == "agent"].sort_values(["step", "reference_id"])
        canon = ag[["step", "reference_id", "uid", "x", "y"]].to_csv(index=False)
        h = hashlib.sha256(canon.encode()).hexdigest()
        hashes.append(h)
        print(tag, row["sim_id"], row["status"], "hash", h[:16])
    print("determinism:", "IDENTICAL" if hashes[0] == hashes[1] else "DIVERGED")
    (OUT / "determinism" / "result.json").write_text(json.dumps(
        {"hashes": hashes, "identical": hashes[0] == hashes[1]}, indent=2), encoding="utf-8")
    return 0 if hashes[0] == hashes[1] else 1


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "pilot"
    if mode == "determinism":
        sys.exit(determinism())
    sys.exit(battery(mode))
