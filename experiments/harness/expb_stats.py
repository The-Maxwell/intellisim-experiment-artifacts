"""EXP-B RiMEA metrics + verdicts (32-rimea-protocol.md) from a battery's raw exports.

Usage:
    python -m harness.expb_stats t1   [results/exp-b-v2/test-1]
    python -m harness.expb_stats t5   [results/exp-b-v2/test-5]
    python -m harness.expb_stats t6   [results/exp-b-v2/test-6]
    python -m harness.expb_stats t7b  [results/exp-b-v2/test-7b]
    python -m harness.expb_stats t10  [results/exp-b-v2/test-10]
    python -m harness.expb_stats t4   [results/exp-b-v2/test-4]   (reads N50/N150/N300)
    python -m harness.expb_stats t12  [results/exp-b-v2/test-12]
    python -m harness.expb_stats t13  [results/exp-b-v2/test-13]

The original EXP-B battery's numbers were computed ad hoc (no committed script — D44-class
gap); this module encodes the protocol §1–§6 metric definitions plus the as-run REPORT
conventions so the v2 re-run (D50) is recomputable. Occupancy-zone rectangles for T12/T13
are documented constants below (the originals were ad hoc; the v2 criteria are qualitative).
Writes <dir>/metrics.json (t4: <dir>/fundamental-diagram.json too) and prints verdicts.
"""
from __future__ import annotations

import csv, hashlib, json, math, sys
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

DT = 0.3
CELL = 0.4

DEFAULT_DIR = {
    "t1": "results/exp-b-v2/test-1", "t5": "results/exp-b-v2/test-5",
    "t6": "results/exp-b-v2/test-6", "t7b": "results/exp-b-v2/test-7b",
    "t10": "results/exp-b-v2/test-10", "t4": "results/exp-b-v2/test-4",
    "t12": "results/exp-b-v2/test-12", "t13": "results/exp-b-v2/test-13",
}


# ---- shared loading ---------------------------------------------------------------

def load_manifest(d: Path) -> dict:
    return json.load(open(d / "raw" / "manifest.json", encoding="utf-8"))


def load_steps(path: Path):
    """steps CSV → (per_step {step: {id: (x, y)}}, uid_of {id: archetype uid},
    props {step: {id: {col: raw}}}, env {step: stats dict})."""
    per_step: dict[int, dict] = defaultdict(dict)
    uid_of: dict[int, str] = {}
    props: dict[int, dict] = defaultdict(dict)
    env: dict[int, dict] = {}
    with open(path, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        extra = [c for c in reader.fieldnames
                 if c not in ("step", "type", "uid", "reference_id", "x", "y",
                              "state", "decision", "color", "statistics")]
        for row in reader:
            step = int(row["step"])
            if row["type"] == "agent":
                aid = int(row["reference_id"])
                per_step[step][aid] = (float(row["x"]), float(row["y"]))
                uid_of[aid] = row["uid"]
                props[step][aid] = {c: row[c] for c in extra}
            elif row["type"] == "environment" and row.get("statistics"):
                env[step] = json.loads(row["statistics"])
    return per_step, uid_of, props, env


def reps_of(d: Path):
    man = load_manifest(d)
    for run in man["runs"]:
        yield run, d / "raw" / Path(run["files"]["steps"]).name


def wilson(k: int, n: int, z: float = 1.959964) -> tuple[float, float]:
    if n == 0:
        return math.nan, math.nan
    p = k / n
    den = 1 + z * z / n
    center = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return center - half, center + half


def in_rect(pos, rect) -> bool:
    x, y = pos
    rx, ry, rw, rh = rect
    return rx <= x <= rx + rw - 1 and ry <= y <= ry + rh - 1


def wall_rects(model_snapshot: Path):
    m = json.load(open(model_snapshot, encoding="utf-8"))
    m = m.get("model", m)
    rects = []
    for sh in m["environment"]["shapes"]:
        g = sh.get("geometry") or {}
        fill = g.get("fill", sh.get("fill"))
        if fill is not True:
            continue
        pos = g.get("position") or sh.get("position")
        w = (g.get("width") or {}).get("value") if isinstance(g.get("width"), dict) else sh.get("width")
        h = (g.get("height") or {}).get("value") if isinstance(g.get("height"), dict) else sh.get("height")
        rects.append((sh["uid"], (pos["x"], pos["y"], w, h)))
    return rects


def out(d: Path, payload: dict, name: str = "metrics.json"):
    (d / name).write_text(json.dumps(payload, indent=1), encoding="utf-8")
    print(f"wrote {d / name}")


# ---- T1 — corridor speed ----------------------------------------------------------

def run_t1(d: Path):
    rows, hashes = [], set()
    for run, steps_path in reps_of(d):
        per_step, _, _, env = load_steps(steps_path)
        t_steps = next((s for s in sorted(env) if env[s].get("agents_removed", 0) >= 1), None)
        # realized speed: mean per-step displacement while walking (steps 2..t_steps-1)
        aid = next(iter(per_step[min(per_step)]))
        disp = []
        for s in range(2, (t_steps or 0)):
            if s in per_step and s - 1 in per_step and aid in per_step[s] and aid in per_step[s - 1]:
                (x1, y1), (x0, y0) = per_step[s][aid], per_step[s - 1][aid]
                disp.append(math.hypot(x1 - x0, y1 - y0))
        speed_cells = sum(disp) / len(disp) if disp else math.nan
        h = hashlib.sha256(steps_path.read_bytes()).hexdigest()[:16]
        hashes.add(h)
        rows.append({"rep": run["rep"], "seed": run["seed"], "T_steps": t_steps,
                     "T_s": round(t_steps * DT, 4) if t_steps else None,
                     "speed_cells_per_step": round(speed_cells, 6),
                     "speed_m_s": round(speed_cells * CELL / DT, 6),
                     "termination": run.get("termination_reason"), "sha16": h})
    t_ok = all(r["T_s"] is not None and 26.0 <= r["T_s"] <= 34.0 for r in rows)
    v_ok = all(abs(r["speed_m_s"] - 4.0 / 3.0) / (4.0 / 3.0) <= 0.05 for r in rows)
    verdicts = {
        "criterion_T_band_26_34s": {"values": [r["T_s"] for r in rows], "pass": t_ok},
        "criterion_speed_within_5pct": {"values": [r["speed_m_s"] for r in rows], "pass": v_ok},
        "integrity_byte_identical": {"hashes": sorted(hashes), "pass": len(hashes) == 1},
    }
    out(d, {"test": "t1", "reps": rows, "verdicts": verdicts})
    return verdicts


# ---- T5 — reaction times ----------------------------------------------------------

def run_t5(d: Path):
    from scipy import stats as sps
    assigned_all, raw_hits, onset_hits, offsets, early2 = [], 0, 0, defaultdict(int), 0
    n_obs = 0
    rows = []
    for run, steps_path in reps_of(d):
        per_step, _, props, _ = load_steps(steps_path)
        steps_sorted = sorted(per_step)
        first = steps_sorted[0]
        for aid in per_step[first]:
            k = float(props[first][aid]["reaction_left"])
            assigned_all.append(k)
            kk = math.ceil(k)
            move_steps = []
            for s in steps_sorted[1:]:
                if aid not in per_step[s] or s - 1 not in per_step or aid not in per_step.get(s - 1, {}):
                    break
                if per_step[s][aid] != per_step[s - 1][aid]:
                    move_steps.append(s)
            n_obs += 1
            k_raw = move_steps[0] if move_steps else None
            if k_raw is not None and abs(k_raw - kk) <= 1:
                raw_hits += 1
            # walk onset: first displacement that continues next step or ends in removal
            k_onset = None
            move_set = set(move_steps)
            for s in move_steps:
                nxt_present = (s + 1) in per_step and aid in per_step[s + 1]
                if (s + 1) in move_set or not nxt_present:
                    k_onset = s
                    break
            if k_onset is not None:
                off = k_onset - kk
                offsets[off] += 1
                if abs(off) <= 1:
                    onset_hits += 1
                if off < -1:
                    early2 += 1
        rows.append({"rep": run["rep"], "seed": run["seed"],
                     "final_step": run.get("final_step"),
                     "termination": run.get("termination_reason")})
    ks = sps.kstest(assigned_all, "uniform", args=(34, 333 - 34))
    lo_r, hi_r = wilson(raw_hits, n_obs)
    lo_o, hi_o = wilson(onset_hits, n_obs)
    verdicts = {
        "criterion_a_raw_first_displacement": {
            "hits": raw_hits, "n": n_obs, "pct": round(100 * raw_hits / n_obs, 1),
            "wilson95": [round(100 * lo_r, 1), round(100 * hi_r, 1)],
            "pass": raw_hits / n_obs >= 0.99},
        "walk_onset_metric": {
            "hits": onset_hits, "n": n_obs, "pct": round(100 * onset_hits / n_obs, 1),
            "wilson95": [round(100 * lo_o, 1), round(100 * hi_o, 1)],
            "offsets": {str(k): v for k, v in sorted(offsets.items())},
            "early_beyond_1": early2},
        "criterion_b_uniform_delays": {
            "ks_D": round(float(ks.statistic), 4), "p": round(float(ks.pvalue), 4),
            "range_steps": [round(min(assigned_all), 1), round(max(assigned_all), 1)],
            "pass": bool(ks.pvalue > 0.05)},
    }
    out(d, {"test": "t5", "n_obs": n_obs, "reps": rows, "verdicts": verdicts})
    return verdicts


# ---- T6 — corner ------------------------------------------------------------------

def run_t6(d: Path):
    walls = wall_rects(d / "raw" / "model-snapshot.json")
    rows, pen_total, complete = [], 0, 0
    freezes_total = 0
    for run, steps_path in reps_of(d):
        per_step, _, _, _ = load_steps(steps_path)
        pen = 0
        for s, pos in per_step.items():
            for aid, p in pos.items():
                for _, rect in walls:
                    if in_rect(p, rect):
                        pen += 1
        # freezes: stationary > 10 consecutive steps mid-route (before removal)
        freezes = 0
        agents = {aid for pos in per_step.values() for aid in pos}
        steps_sorted = sorted(per_step)
        for aid in agents:
            run_len = 0
            prev = None
            for s in steps_sorted:
                if aid not in per_step[s]:
                    break
                cur = per_step[s][aid]
                if prev is not None and cur == prev:
                    run_len += 1
                    if run_len > 10:
                        freezes += 1
                        break
                else:
                    run_len = 0
                prev = cur
        done = run.get("termination_reason") == "condition_met"
        complete += done
        pen_total += pen
        freezes_total += freezes
        rows.append({"rep": run["rep"], "seed": run["seed"], "pen": pen, "freezes": freezes,
                     "final_step": run.get("final_step"), "complete": done})
    verdicts = {
        "criterion_zero_penetrations": {"total": pen_total, "pass": pen_total == 0},
        "criterion_all_complete": {"complete": complete, "n": len(rows), "pass": complete == len(rows)},
        "freezes_reported": freezes_total,
        "egress_steps": sorted(r["final_step"] for r in rows),
    }
    out(d, {"test": "t6", "reps": rows, "verdicts": verdicts})
    return verdicts


# ---- T7b — demographic speeds -----------------------------------------------------

T7_CLASS_SPEED = {"class_v160": 1.60, "class_v145": 1.45, "class_v130": 1.30,
                  "class_v115": 1.15, "class_v100": 1.00}  # m/s


def run_t7b(d: Path):
    qual, within, drop = 0, 0, 0
    histogram_ok = True
    per_class = defaultdict(list)
    for run, steps_path in reps_of(d):
        per_step, uid_of, _, _ = load_steps(steps_path)
        w0, w1 = 1, 51  # positions at steps 1..51 = the "steps 2–51" walk, 50 × 0.3 s = 15 s
        if any(s not in per_step for s in (w0, w1)):
            continue
        ids = [a for a in per_step[w0] if a in per_step[w1]]
        for aid in ids:
            # global min pairwise distance during the window
            mind = math.inf
            ok = True
            for s in range(2, w1 + 1):
                pos = per_step.get(s, {})
                if aid not in pos:
                    ok = False
                    break
                ax, ay = pos[aid]
                for bid, (bx, by) in pos.items():
                    if bid == aid:
                        continue
                    dd = math.hypot(ax - bx, ay - by)
                    if dd < mind:
                        mind = dd
                    if mind < 3.0:
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                drop += 1
                continue
            qual += 1
            (x1, y1), (x0, y0) = per_step[w1][aid], per_step[w0][aid]
            v = math.hypot(x1 - x0, y1 - y0) * CELL / 15.0
            cls = uid_of[aid]
            target = T7_CLASS_SPEED[cls]
            per_class[cls].append(v)
            if abs(v - target) / target <= 0.05:
                within += 1
            nearest = min(T7_CLASS_SPEED, key=lambda c: abs(T7_CLASS_SPEED[c] - v))
            if nearest != cls:
                histogram_ok = False
    verdicts = {
        "criterion_a_95pct_within_5pct": {
            "within": within, "qualifying": qual, "dropped": drop,
            "pct": round(100 * within / qual, 2) if qual else None,
            "pass": qual > 0 and within / qual >= 0.95},
        "criterion_b_histogram_exact": {"pass": histogram_ok and qual > 0},
        "per_class_n": {c: len(v) for c, v in per_class.items()},
        "per_class_max_dev_pct": {
            c: round(100 * max(abs(v - T7_CLASS_SPEED[c]) / T7_CLASS_SPEED[c] for v in vs), 2)
            for c, vs in per_class.items() if vs},
    }
    out(d, {"test": "t7b", "verdicts": verdicts})
    return verdicts


# ---- T10 — assigned exits ---------------------------------------------------------

def run_t10(d: Path):
    correct, wrong, stuck, n = 0, 0, 0, 0
    per_rep_all_ok = 0
    doorstep = 0
    rows = []
    for run, steps_path in reps_of(d):
        per_step, uid_of, _, _ = load_steps(steps_path)
        steps_sorted = sorted(per_step)
        last_step = steps_sorted[-1]
        agents = {aid for pos in per_step.values() for aid in pos}
        # Doorstep-spawn convention (original battery): an agent removed in step 0's
        # rule phase never gets an export row — it spawned overlapping its assigned
        # exit and is counted correct.
        expected = 23
        if len(agents) < expected:
            doorstep += expected - len(agents)
            n += expected - len(agents)
            correct += expected - len(agents)
        rep_ok = True
        for aid in agents:
            n += 1
            assigned_west = uid_of[aid] == "person_a"
            alive_at_end = aid in per_step[last_step]
            if alive_at_end and run.get("termination_reason") != "condition_met":
                stuck += 1
                rep_ok = False
                continue
            last_seen = max(s for s in steps_sorted if aid in per_step[s])
            x = per_step[last_seen][aid][0]
            went_west = x <= 25
            if went_west == assigned_west:
                correct += 1
            else:
                wrong += 1
                rep_ok = False
        per_rep_all_ok += rep_ok
        rows.append({"rep": run["rep"], "seed": run["seed"],
                     "termination": run.get("termination_reason"),
                     "final_step": run.get("final_step")})
    lo, hi = wilson(correct, n)
    verdicts = {
        "criterion_all_assigned": {
            "correct": correct, "n": n, "pct": round(100 * correct / n, 2),
            "wilson95": [round(100 * lo, 1), round(100 * hi, 1)],
            "cross_exit_errors": wrong, "never_removed": stuck,
            "doorstep_spawn_removals": doorstep,
            "reps_at_100pct": per_rep_all_ok, "pass": correct == n},
    }
    out(d, {"test": "t10", "reps": rows, "verdicts": verdicts})
    return verdicts


# ---- T4 — fundamental diagram -----------------------------------------------------

T4_OPEN_X = 41                      # opening column
T4_MEAS = (36, 11, 5, 10)           # rect x,y,w,h — 5 cells deep × 10 cells wide upstream = 2×4 m
T4_AREA_M2 = 8.0                    # 10×5 cells × 0.16 m²
T4_WIDTH_M = 4.0
T4_WIN = 5                          # 1.5 s windows


def run_t4(d: Path):
    samples = []  # (density P/m², Fs P/(m·s))
    for sub in ("N50", "N150", "N300"):
        subdir = d / sub
        for run, steps_path in reps_of(subdir):
            per_step, _, _, _ = load_steps(steps_path)
            steps_sorted = sorted(per_step)
            # per-step: occupancy of the measurement rect; crossings into x >= T4_OPEN_X
            occ, cross = {}, {}
            prev = None
            for s in steps_sorted:
                pos = per_step[s]
                occ[s] = sum(1 for p in pos.values() if in_rect(p, T4_MEAS))
                c = 0
                if prev is not None:
                    for aid, p in pos.items():
                        if p[0] >= T4_OPEN_X and aid in prev and prev[aid][0] < T4_OPEN_X:
                            c += 1
                    # agents removed this step that were west of the plane never crossed
                cross[s] = c
                prev = pos
            for w_start in range(steps_sorted[1], steps_sorted[-1] - T4_WIN + 1, T4_WIN):
                win = list(range(w_start, w_start + T4_WIN))
                if any(s not in occ for s in win):
                    continue
                d_mean = (sum(occ[s] for s in win) / T4_WIN) / T4_AREA_M2
                fs = (sum(cross[s] for s in win) / (T4_WIN * DT)) / T4_WIDTH_M
                samples.append((d_mean, fs))
    bins = defaultdict(list)
    for dv, fs in samples:
        bins[round((math.floor(dv / 0.25) + 0.5) * 0.25, 3)].append(fs)
    curve = [{"d_mid": k, "fs_mean": round(sum(v) / len(v), 4), "n_windows": len(v)}
             for k, v in sorted(bins.items())]
    payload = {"test": "t4", "windows": len(samples),
               "measurement_rect_cells": T4_MEAS, "opening_x": T4_OPEN_X,
               "curve": curve}
    out(d, payload, "fundamental-diagram.json")
    out(d, payload)
    return {"curve_points": len(curve)}


# ---- T12 / T13 — occupancy zones --------------------------------------------------

T12_ZONE1 = (20, 10, 6, 7)   # upstream of the Room-1 door (x=26, rows 12–14)
T12_ZONE2 = (57, 10, 6, 7)   # upstream of the Room-2 exit (x=63, rows 12–14)
T13_ZONE_DOOR = (20, 10, 6, 7)   # upstream of the room door (x=26)
T13_ZONE_STAIR = (39, 11, 6, 5)  # stair foot, immediately upstream of the stair zone (x=45)


def occupancy_series(per_step, rect):
    return {s: sum(1 for p in pos.values() if in_rect(p, rect)) for s, pos in per_step.items()}


def run_t12(d: Path):
    rows = []
    for run, steps_path in reps_of(d):
        per_step, _, _, _ = load_steps(steps_path)
        z1 = occupancy_series(per_step, T12_ZONE1)
        z2 = occupancy_series(per_step, T12_ZONE2)
        last = max(per_step)
        drained = 150 - len(per_step[last])
        rows.append({"rep": run["rep"], "seed": run["seed"],
                     "peak_z1": max(z1.values()), "peak_z2": max(z2.values()),
                     "steps_z1_ge10": sum(1 for v in z1.values() if v >= 10),
                     "steps_z2_ge10": sum(1 for v in z2.values() if v >= 10),
                     "drained": drained, "termination": run.get("termination_reason")})
    p1 = [r["peak_z1"] for r in rows]
    p2 = [r["peak_z2"] for r in rows]
    verdicts = {
        "criterion_upstream_congestion": {
            "peak_z1_mean": round(sum(p1) / len(p1), 1), "peak_z1_range": [min(p1), max(p1)],
            "peak_z2_mean": round(sum(p2) / len(p2), 1), "peak_z2_range": [min(p2), max(p2)],
            "ratio": round(sum(p1) / max(sum(p2), 1), 2),
            "no_overlap": min(p1) > max(p2),
            "pass": (sum(p1) / len(p1)) > (sum(p2) / len(p2)) and min(p1) > max(p2)},
        "zones": {"z1": T12_ZONE1, "z2": T12_ZONE2},
        "drained": [r["drained"] for r in rows],
    }
    out(d, {"test": "t12", "reps": rows, "verdicts": verdicts})
    return verdicts


def run_t13(d: Path):
    rows = []
    for run, steps_path in reps_of(d):
        per_step, _, _, _ = load_steps(steps_path)
        zd = occupancy_series(per_step, T13_ZONE_DOOR)
        zs = occupancy_series(per_step, T13_ZONE_STAIR)
        last = max(per_step)
        # Growth-while-inflow-continues: the stair-foot queue must peak AFTER the
        # door queue peaks and higher than it stood at the door-queue peak (the
        # protocol's "grows during inflow"; sampling fixed fractions of the
        # max_steps-capped window misses the active drain phase entirely).
        t_door_peak = max(zd, key=lambda s: (zd[s], -s))
        t_stair_peak = max(zs, key=lambda s: (zs[s], -s))
        rows.append({"rep": run["rep"], "seed": run["seed"],
                     "peak_door": max(zd.values()), "peak_stair": max(zs.values()),
                     "t_door_peak": t_door_peak, "t_stair_peak": t_stair_peak,
                     "stair_at_door_peak": zs.get(t_door_peak),
                     "grew": bool(t_stair_peak > t_door_peak
                                  and max(zs.values()) > zs.get(t_door_peak, 0)),
                     "drained": 150 - len(per_step[last]),
                     "termination": run.get("termination_reason")})
    grows = sum(1 for r in rows if r["grew"])
    verdicts = {
        "criterion_two_queues_and_growth": {
            "peak_door_range": [min(r["peak_door"] for r in rows), max(r["peak_door"] for r in rows)],
            "peak_stair_range": [min(r["peak_stair"] for r in rows), max(r["peak_stair"] for r in rows)],
            "reps_with_stair_growth": grows, "n": len(rows),
            "pass": grows == len(rows) and all(r["peak_stair"] >= 5 for r in rows)},
        "zones": {"door": T13_ZONE_DOOR, "stair_foot": T13_ZONE_STAIR},
    }
    out(d, {"test": "t13", "reps": rows, "verdicts": verdicts})
    return verdicts


RUNNERS = {"t1": run_t1, "t5": run_t5, "t6": run_t6, "t7b": run_t7b,
           "t10": run_t10, "t4": run_t4, "t12": run_t12, "t13": run_t13}


def main() -> int:
    test = sys.argv[1]
    d = REPO / (sys.argv[2] if len(sys.argv) > 2 else DEFAULT_DIR[test])
    verdicts = RUNNERS[test](d)
    print(json.dumps(verdicts, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
