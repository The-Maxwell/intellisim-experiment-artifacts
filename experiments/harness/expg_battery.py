"""EXP-G spatial-SIR calibration + sweep + R0 estimation (51-protocol §2-§5).

Modes:
  calib-scan    : 1 rep each over a beta grid -> final size + early-growth R0 (pick 3 points)
  r0 <beta>     : index-tracing R0 (Method 1): K=10 sterile-secondary reps, R0=(ever-inf-K)/K
  sweep <lo> <med> <hi>  : 30 U1-seed reps at each of 3 calibrated betas -> S/I/R curves
  determinism <beta>

Beta = the `random` condition value in the susceptible_gets_infected rule (per-step
infection hazard given >=1 infected within r=1.5). Recovery T_r=20. N=200, 50x50 torus.
"""
from __future__ import annotations

import copy, gzip, hashlib, io, json, sys, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import numpy as np
import pandas as pd

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
from harness.intellisim_client import IntelliSimClient  # noqa: E402
from harness import artifacts  # noqa: E402

REF_MID = "6a610f08ff82d466bf2307b7"
N = 200
STEPS_CAP = 2000
CONCURRENCY = 3
OUT = REPO / "results" / "exp-g"


def make_sim_for_beta(c: IntelliSimClient, beta: float, name: str, *, index_tracing: bool = False) -> str:
    """Duplicate the reference model, set the infection hazard = beta, create a ready sim.
    index_tracing: only person_infected transmits AND secondaries are made sterile by
    routing new infections into a non-transmitting 'person_infected_sterile' archetype."""
    dup = c._request("POST", f"/models/{REF_MID}/duplicate", json={"name": name + "-model"}).json()
    mid = dup.get("id") or (dup.get("model") or {}).get("id")
    m = c.get_model(mid)
    mm = copy.deepcopy(m.get("model", m))
    inf = next(r for r in mm["rules"] if r["id"] == "susceptible_gets_infected")
    for cd in inf["conditions"]:
        if cd.get("type") == "random":
            cd["value"] = beta
    if index_tracing:
        # add sterile archetype = infected clone that never appears as a proximity target
        base = next(a for a in mm["agents"] if a["uid"] == "person_infected")
        sterile = copy.deepcopy(base)
        sterile["uid"] = "person_infected_sterile"
        sterile["name"] = "Infected (sterile secondary)"
        sterile["initialization"] = {"population_count": 0, "initial_state": "infected"}
        mm["agents"].append(sterile)
        # secondaries transform to sterile (so they are counted but never transmit)
        inf["actions"] = [{"type": "transform", "spawn_agent_uid": "person_infected_sterile",
                            "spawn_properties": {"infection_timer": 0}}]
        # sterile agents still age + recover
        for rid, applies in (("increment_infection_timer", "person_infected_sterile"),
                              ("infected_recovers", "person_infected_sterile")):
            r0 = next(r for r in mm["rules"] if r["id"] == rid)
            r0.setdefault("applies_to", [])
            if applies not in r0["applies_to"]:
                r0["applies_to"].append(applies)
        # K=10 index cases, 190 susceptible, disable recovery of indexes long enough:
        for a in mm["agents"]:
            if a["uid"] == "person_susceptible":
                a["initialization"]["population_count"] = 190
            if a["uid"] == "person_infected":
                a["initialization"]["population_count"] = 10
        # termination: stop when both infected pools are gone -> use step cap instead
        term = {"type": "step", "operator": "gte", "value": 60}
        mm["simulation_config"]["termination"] = term
        mm["termination"] = term
        # widgets reference person_infected only; add sterile monitor to avoid ref errors? keep as-is (valid)
    c.update_model(mid, mm)
    seedbase = 8300 if index_tracing else 8200
    sim = c.create_simulation(mid, name=name, steps=(60 if index_tracing else STEPS_CAP),
                              seed=seedbase + int(beta * 1000))
    sid = sim["id"]
    c.wait_until(sid, {"ready", "failed"}, timeout_s=180)
    artifacts.register_model("EXP-G", name + "-model", mid,
                             f"reference duplicate, beta={beta}" + (" index-tracing" if index_tracing else ""), "active")
    artifacts.register_simulation("EXP-G", name, sid, mid, f"beta={beta}", "", "active")
    return sid


def run_and_curve(c: IntelliSimClient, sid: str, seed: int, raw_dir: Path, tag: str) -> dict:
    c.set_run_seed(sid, seed)
    c.run(sid)
    try:
        c.control(sid, "set_speed", speed_ms=1)
    except Exception:
        pass
    fin = c.wait_until(sid, {"finished", "stopped", "failed"}, interval_s=3, timeout_s=1800)
    runs = fin.get("execution_runs") or []
    last = runs[-1] if runs else {}
    csv_path = raw_dir / f"{tag}-steps.csv"
    c.export_steps(sid, str(csv_path), format="csv")
    df = pd.read_csv(csv_path, low_memory=False)
    ag = df[df["type"] == "agent"]
    by_step = ag.groupby(["step", "uid"]).size().unstack(fill_value=0)
    for col in ("person_susceptible", "person_infected", "person_recovered", "person_infected_sterile"):
        if col not in by_step.columns:
            by_step[col] = 0
    infected_tot = by_step["person_infected"] + by_step["person_infected_sterile"]
    final_step = int(by_step.index.max())
    recovered_final = int(by_step.loc[final_step, "person_recovered"])
    n0 = int(by_step.iloc[0].sum())
    with open(csv_path, "rb") as fi, gzip.open(str(csv_path) + ".gz", "wb", compresslevel=9) as fo:
        fo.write(fi.read())
    csv_path.unlink()
    return {"sim_id": sid, "seed": seed, "status": fin.get("status"),
            "termination_reason": last.get("termination_reason"), "steps": last.get("steps_completed"),
            "n0": n0, "final_recovered": recovered_final,
            "final_size": round(recovered_final / n0, 6) if n0 else None,
            "peak_infected": int(infected_tot.max()), "peak_step": int(infected_tot.idxmax()),
            "It": [int(v) for v in infected_tot.tolist()],
            "file": csv_path.name + ".gz"}


def early_growth_r0(It: list[int], T_r: int = 20) -> float | None:
    arr = np.array(It, float)
    # exponential phase: first steps while susceptible fraction high; use steps 1..min(T_r, peak)
    peak = int(np.argmax(arr))
    hi = max(3, min(T_r, peak))
    ys = arr[1:hi + 1]
    ys = ys[ys > 0]
    if len(ys) < 3:
        return None
    xs = np.arange(len(ys))
    g = np.polyfit(xs, np.log(ys), 1)[0]
    return float(1 + g * T_r)


def calib_scan(betas: list[float]) -> int:
    raw = OUT / "calibration" / "scan"
    raw.mkdir(parents=True, exist_ok=True)
    c = IntelliSimClient()
    rows = []
    for b in betas:
        sid = make_sim_for_beta(c, b, f"exp-G-calib-b{b}")
        r = run_and_curve(c, sid, seed=9000 + int(b * 1000), raw_dir=raw, tag=f"b{b}")
        r["beta"] = b
        r["r0_growth"] = early_growth_r0(r["It"])
        rows.append({k: v for k, v in r.items() if k != "It"})
        print(f"beta={b}: final_size={r['final_size']} peak={r['peak_infected']}@{r['peak_step']} "
              f"R0_growth={r['r0_growth']} steps={r['steps']} ({r['status']})", flush=True)
    (raw.parent / "scan.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
    return 0


def sweep(betas: dict[str, float]) -> int:
    """betas = {'lo': .., 'med': .., 'hi': ..}. 30 U1 seeds per point."""
    c = IntelliSimClient()
    man = {"experiment": "exp-G-sweep", "reference_model": REF_MID, "points": betas, "runs": []}
    for point, b in betas.items():
        raw = OUT / "intellisim" / f"point-{point}" / "raw"
        raw.mkdir(parents=True, exist_ok=True)
        sid = make_sim_for_beta(c, b, f"exp-G-{point}-b{b}")
        # 30 reps require 30 sims (a sim runs once) -> duplicate per rep
        base = sid
        jobs = list(range(1, 31))

        def one(rep):
            dup = c.duplicate_simulation(base, name=f"exp-G-{point}-rep{rep}")
            did = dup["id"]
            artifacts.register_simulation("EXP-G", f"exp-G-{point}-rep{rep}", did, REF_MID,
                                          f"beta={b}, U1 seed {8500+rep}", "1", "active")
            return run_and_curve(c, did, seed=8500 + rep, raw_dir=raw, tag=f"{point}-rep{rep}")

        with ThreadPoolExecutor(max_workers=CONCURRENCY) as pool:
            futs = {pool.submit(one, k): k for k in jobs}
            for fut in as_completed(futs):
                r = fut.result()
                r["point"] = point
                r["beta"] = b
                man["runs"].append({k: v for k, v in r.items() if k != "It"})
                # keep It in a per-point curves file
                cf = raw.parent / "curves.jsonl"
                with open(cf, "a", encoding="utf-8") as f:
                    f.write(json.dumps({"rep": r["seed"] - 8500, "It": r["It"]}) + "\n")
                print(f"[{point}] rep seed {r['seed']}: final_size={r['final_size']} "
                      f"peak={r['peak_infected']}@{r['peak_step']} ({r['status']})", flush=True)
        (OUT / "intellisim" / "manifest.json").write_text(json.dumps(man, indent=2), encoding="utf-8")
    return 0


def r0_scan(betas: list[float], reps: int = 10) -> int:
    """Index-tracing R0 (Method 1, PRIMARY): K=10 index cases, sterile secondaries,
    R0 = mean over reps of (ever-infected - K)/K after one infectious generation."""
    raw = OUT / "calibration" / "r0-scan"
    raw.mkdir(parents=True, exist_ok=True)
    c = IntelliSimClient()
    K = 10
    rows = []
    for b in betas:
        sid0 = make_sim_for_beta(c, b, f"exp-G-r0-b{b}", index_tracing=True)
        r0s = []
        for rep in range(1, reps + 1):
            dup = c.duplicate_simulation(sid0, name=f"exp-G-r0-b{b}-rep{rep}")
            did = dup["id"]
            r = run_and_curve(c, did, seed=8700 + rep, raw_dir=raw, tag=f"b{b}-rep{rep}")
            # ever-infected = 190 initial-susceptible that became sterile + recovered from sterile.
            # final_recovered counts recovered from BOTH pools; index cases (K=10) also recover.
            # ever-infected-secondary = total recovered - K  (indexes) if all recovered, else use
            # peak of sterile pool; simplest robust: secondaries = (recovered_final - index_recovered).
            # We approximate: secondaries_ever = final_recovered - K (indexes all recover by step 60).
            sec = max(0, r["final_recovered"] - K)
            r0s.append(sec / K)
        arr = np.array(r0s, float)
        rows.append({"beta": b, "reps": reps, "R0_mean": round(float(arr.mean()), 3),
                     "R0_sd": round(float(arr.std(ddof=1)), 3), "R0_vals": [round(x, 2) for x in r0s]})
        print(f"beta={b}: R0_index={arr.mean():.3f} +/- {arr.std(ddof=1):.3f}", flush=True)
    (raw.parent / "r0-scan.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "calib-scan":
        grid = [float(x) for x in sys.argv[2:]] or [0.05, 0.10, 0.15, 0.20, 0.30, 0.50]
        sys.exit(calib_scan(grid))
    if mode == "r0-scan":
        sys.exit(r0_scan([float(x) for x in sys.argv[2:]]))
    if mode == "sweep":
        sys.exit(sweep({"lo": float(sys.argv[2]), "med": float(sys.argv[3]), "hi": float(sys.argv[4])}))
    raise SystemExit(f"unknown mode {mode}")
