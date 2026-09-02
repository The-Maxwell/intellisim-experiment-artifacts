"""EXP-C metrics + verdicts (33-sfpe-protocol.md §4/§6) from a battery's raw exports.

Usage:
    python -m harness.expc_stats results/exp-c-v2/pilot
    python -m harness.expc_stats results/exp-c-v2

Reads <dir>/raw/manifest.json for the rep list, computes per-rep
T_first / T_total / T_drain / F̂c / F̂s / v̂_free (path-sum + endpoint diagnostic)
exactly per protocol §4, runs the integrity checks (R(t) monotone, condition_met,
no wall penetration, t(100) == final step × dt), and evaluates the §6 pre-registered
criteria with the CI-within-band decision rule. Writes <dir>/metrics.json and prints
the verdict table. Bands are the protocol's as-built 1.2 m door values — UNCHANGED
from the original EXP-C evaluation (D50: no goalpost moves).

Interval convention for v̂_free (the original ad-hoc script was not committed; this
is the protocol text made precise and is recorded in the v2 REPORT): path-sum speed
= Σ_{t=w0..w1} |pos(t) − pos(t−1)| × 0.4 m ÷ ((w1−w0+1) × 0.3 s) with (w0,w1) =
(2,11); the neighbour filter (nearest neighbour ≥ 3 cells) applies at every step
t ∈ [w0, w1]. If a rep has < 5 qualifying agents the window extends to (2,21) and
the rep is flagged `window_extended`; still < 5 ⇒ the rep contributes no v̂_free
observation (logged). Endpoint diagnostic = |pos(w1) − pos(w0−1)| × 0.4 ÷ (10 × 0.3).
"""
from __future__ import annotations

import csv, gzip, json, math, sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
from harness.stats import mean_ci_t  # noqa: E402

DT = 0.3          # s per step
CELL = 0.4        # m per cell
WE = 0.90         # effective door width, m (1.2 m − 2×0.15 m)
N_AGENTS = 100

# §6 bands (as-built 1.2 m door; protocol §3 recomputation).
BAND_T_DRAIN = (72.6, 98.3)
BAND_FS = (1.0, 1.4)
BAND_FS_TARGET = (1.2, 1.3)
BAND_VFREE = (1.19, 1.34)
FC_CALC = 1.17    # P/s — used for the criterion-4 accounting band
MAX_CENSORED = 2

# Wall cell spans of the frozen room (model spec §10): rect cells [x, x+w) × [y, y+h).
WALLS = [
    (0, 0, 40, 1), (0, 39, 40, 1), (0, 1, 1, 38), (39, 1, 1, 17), (39, 21, 1, 18),
]


def openf(path: Path):
    if path.suffix == ".gz" or path.name.endswith(".csv.gz"):
        return gzip.open(path, "rt", encoding="utf-8")
    return open(path, encoding="utf-8")


def load_rep(steps_path: Path):
    """Parse one steps CSV → (removed_by_step {step: R}, agent_pos {step: {id: (x,y)}})."""
    removed, agents = {}, {}
    with openf(steps_path) as f:
        for row in csv.DictReader(f):
            step = int(row["step"])
            if row["type"] == "environment":
                stats = json.loads(row["statistics"]) if row.get("statistics") else {}
                removed[step] = int(stats.get("agents_removed", 0))
            elif row["type"] == "agent":
                agents.setdefault(step, {})[int(row["reference_id"])] = (
                    float(row["x"]), float(row["y"]))
    return removed, agents


def t_of_k(removed: dict[int, int], k: int):
    for step in sorted(removed):
        if removed[step] >= k:
            return step * DT
    return None


def nearest_dist(pos: dict[int, tuple], aid: int) -> float:
    ax, ay = pos[aid]
    best = math.inf
    for bid, (bx, by) in pos.items():
        if bid == aid:
            continue
        d = math.hypot(ax - bx, ay - by)
        if d < best:
            best = d
    return best


def vfree_for_rep(agents: dict[int, dict], w0: int = 2, w1: int = 11):
    """Mean path-sum + endpoint speed over qualifying agents; None if < 5 qualify."""
    steps = list(range(w0 - 1, w1 + 1))
    if any(s not in agents for s in steps):
        return None, None, 0
    ids = set(agents[w0 - 1])
    for s in steps:
        ids &= set(agents[s])
    qualifying = [a for a in ids
                  if all(nearest_dist(agents[s], a) >= 3.0 for s in range(w0, w1 + 1))]
    if len(qualifying) < 5:
        return None, None, len(qualifying)
    n_int = w1 - w0 + 1
    paths, ends = [], []
    for a in qualifying:
        path = sum(math.hypot(agents[s][a][0] - agents[s - 1][a][0],
                              agents[s][a][1] - agents[s - 1][a][1])
                   for s in range(w0, w1 + 1))
        paths.append(path * CELL / (n_int * DT))
        ex = agents[w1][a][0] - agents[w0 - 1][a][0]
        ey = agents[w1][a][1] - agents[w0 - 1][a][1]
        ends.append(math.hypot(ex, ey) * CELL / (n_int * DT))
    return (sum(paths) / len(paths), sum(ends) / len(ends), len(qualifying))


def wall_penetrations(agents: dict[int, dict]) -> int:
    pen = 0
    for step, pos in agents.items():
        for (x, y) in pos.values():
            for (wx, wy, ww, wh) in WALLS:
                if wx <= x < wx + ww and wy <= y < wy + wh:
                    pen += 1
    return pen


def ci_within(ci: tuple[float, float, float], band: tuple[float, float]) -> bool:
    _, lo, hi = ci
    return not math.isnan(lo) and lo >= band[0] and hi <= band[1]


def main() -> int:
    outdir = REPO / (sys.argv[1] if len(sys.argv) > 1 else "results/exp-c-v2")
    manifest = json.load(open(outdir / "raw" / "manifest.json", encoding="utf-8"))
    rows, problems = [], []
    for run in manifest["runs"]:
        steps_file = outdir / "raw" / Path(run["files"]["steps"]).name
        sim_file = outdir / "raw" / Path(run["files"]["simulation"]).name
        sim = json.load(open(sim_file, encoding="utf-8"))
        sim = sim.get("simulation", sim)
        censored = run.get("termination_reason") != "condition_met"
        removed, agents = load_rep(steps_file)
        # Integrity: monotone R(t).
        seq = [removed[s] for s in sorted(removed)]
        if any(b < a for a, b in zip(seq, seq[1:])):
            problems.append(f"rep {run['rep']}: R(t) not monotone")
        t1, t100 = t_of_k(removed, 1), t_of_k(removed, N_AGENTS)
        final_step = run.get("final_step")
        if not censored and t100 is not None and final_step is not None:
            # D41 campaign convention: the U2 population==0 termination lands one
            # step after the 100th removal, so t(100) == (final_step − 1) × dt.
            if abs(t100 - (final_step - 1) * DT) > DT / 2:
                problems.append(
                    f"rep {run['rep']}: t(100)={t100:.1f} != (final_step-1)*dt={(final_step - 1) * DT:.1f}")
        t20, t80 = t_of_k(removed, 20), t_of_k(removed, 80)
        fc = 60.0 / (t80 - t20) if (t20 is not None and t80 is not None and t80 > t20) else None
        vf, vend, nq = vfree_for_rep(agents, 2, 11)
        window = "2-11"
        if vf is None:
            vf, vend, nq = vfree_for_rep(agents, 2, 21)
            window = "2-21(ext)" if vf is not None else "insufficient"
        pen = wall_penetrations(agents)
        if pen:
            problems.append(f"rep {run['rep']}: {pen} wall-penetration agent-steps")
        rows.append({
            "rep": run["rep"], "seed": run["seed"], "sim_id": run["sim_id"],
            "termination_reason": run.get("termination_reason"), "censored": censored,
            "final_step": final_step,
            "T_first": t1, "T_total": t100,
            "T_drain": (t100 - t1) if (t1 is not None and t100 is not None) else None,
            "Fc": fc, "Fs": (fc / WE) if fc else None,
            "vfree": vf, "vfree_endpoint": vend, "n_vfree": nq, "vfree_window": window,
            "pen": pen,
        })

    ok = [r for r in rows if not r["censored"]]
    n_censored = sum(r["censored"] for r in rows)

    def agg(key):
        vals = [r[key] for r in ok if r.get(key) is not None]
        if not vals:
            return (math.nan, math.nan, math.nan), 0
        if len(set(vals)) == 1:
            # Zero-variance sample (the deterministic service staircase makes
            # T_drain/F̂s literally identical across reps): the CI degenerates to
            # the point — scipy's t-interval yields NaN on sem == 0.
            return (vals[0], vals[0], vals[0]), len(vals)
        return mean_ci_t(vals), len(vals)

    ci_drain, _ = agg("T_drain")
    ci_total, _ = agg("T_total")
    ci_first, _ = agg("T_first")
    ci_fs, _ = agg("Fs")
    ci_vf, n_vf = agg("vfree")
    ci_vend, _ = agg("vfree_endpoint")

    # Criterion 4 band: mean(T_first) + 100/Fc ± 15%.
    t_total_center = ci_first[0] + N_AGENTS / FC_CALC
    band_total = (0.85 * t_total_center, 1.15 * t_total_center)

    verdicts = {
        "criterion_1_T_drain": {
            "band": BAND_T_DRAIN, "mean": ci_drain[0], "ci": ci_drain[1:],
            "censored": n_censored,
            "pass": ci_within(ci_drain, BAND_T_DRAIN) and n_censored <= MAX_CENSORED,
        },
        "criterion_2_Fs": {
            "band": BAND_FS, "target_band": BAND_FS_TARGET,
            "mean": ci_fs[0], "ci": ci_fs[1:],
            "pass": ci_within(ci_fs, BAND_FS),
            "target_holds": ci_within(ci_fs, BAND_FS_TARGET),
        },
        "criterion_3_vfree": {
            "band": BAND_VFREE, "mean": ci_vf[0], "ci": ci_vf[1:],
            "endpoint_mean": ci_vend[0], "endpoint_ci": ci_vend[1:], "n_reps": n_vf,
            "pass": ci_within(ci_vf, BAND_VFREE),
        },
        "criterion_4_T_total": {
            "band": [round(band_total[0], 1), round(band_total[1], 1)],
            "band_center": round(t_total_center, 1),
            "mean": ci_total[0], "ci": ci_total[1:],
            "pass": ci_within(ci_total, band_total),
        },
    }

    out = {
        "source": str(outdir), "n_reps": len(rows), "n_censored": n_censored,
        "T_first_mean_ci": ci_first, "problems": problems,
        "verdicts": verdicts, "reps": rows,
    }
    (outdir / "metrics.json").write_text(json.dumps(out, indent=1), encoding="utf-8")

    print(f"== EXP-C metrics: {outdir} ({len(rows)} reps, {n_censored} censored) ==")
    for r in rows:
        print(f" rep {r['rep']:>2} seed {r['seed']:>3}: T_first {r['T_first']:.1f}  "
              f"T_total {r['T_total']:.1f}  T_drain {r['T_drain']:.1f}  "
              f"Fs {r['Fs']:.3f}  vfree {r['vfree'] if r['vfree'] is None else round(r['vfree'], 3)} "
              f"(n={r['n_vfree']}, {r['vfree_window']})  pen {r['pen']}  {r['termination_reason']}")
    for name, v in verdicts.items():
        print(f" {name}: mean {v['mean']:.3f} CI [{v['ci'][0]:.3f}, {v['ci'][1]:.3f}] "
              f"band {v['band']} -> {'PASS' if v['pass'] else 'FAIL'}")
    if problems:
        print(" INTEGRITY PROBLEMS:")
        for p in problems:
            print("  -", p)
    return 0


if __name__ == "__main__":
    sys.exit(main())
