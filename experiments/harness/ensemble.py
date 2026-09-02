"""Ensemble runner + determinism gate (harness spec §4/§5).

Usage:
  python -m harness.ensemble configs/<exp>.yaml
  python -m harness.ensemble --determinism-check --sim <id> [--seed S] [--out DIR]

Rep model (D21): a simulation runs AT MOST ONCE — every rep is a fresh
duplicate of the base sim (seed set via PUT on the ready duplicate, or a pinned
full regeneration in docking mode). Duplicates are never deleted (D20) and are
registered in results/ARTIFACTS.md.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import csv as csvmod
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import yaml

from harness import artifacts
from harness.intellisim_client import IntelliSimClient, IntelliSimAPIError

REPO_ROOT = Path(__file__).resolve().parent.parent
TERMINAL = {"finished", "stopped", "failed"}


# ---- git provenance --------------------------------------------------------

def git_head(repo: Path) -> tuple[str, bool]:
    def run(*args: str) -> str:
        return subprocess.run(["git", *args], cwd=repo, capture_output=True,
                              text=True, check=True).stdout.strip()
    head = run("rev-parse", "HEAD")
    dirty = bool(run("status", "--porcelain"))
    return head, dirty


# ---- manifest (spec §2.2) ---------------------------------------------------

class Manifest:
    def __init__(self, path: Path, base: dict):
        self.path = path
        if path.exists():
            self.data = json.loads(path.read_text(encoding="utf-8"))
            # keep prior runs[]; refresh provenance fields
            self.data.update({k: v for k, v in base.items() if k != "runs"})
        else:
            self.data = {**base, "runs": []}
        self.flush()

    def row_for(self, rep: int) -> dict | None:
        return next((r for r in self.data["runs"] if r["rep"] == rep), None)

    def upsert_run(self, row: dict) -> None:
        self.data["runs"] = [r for r in self.data["runs"] if r["rep"] != row["rep"]]
        self.data["runs"].append(row)
        self.data["runs"].sort(key=lambda r: r["rep"])
        self.flush()

    def flush(self) -> None:
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.data, indent=2), encoding="utf-8", newline="\n")
        os.replace(tmp, self.path)


# ---- timeout (spec §3.5) -----------------------------------------------------

def computed_timeout_s(steps: int, step_delay_ms: int, llm: bool, llm_factor: float = 10.0,
                       per_step_overhead_ms: int = 20) -> float:
    t = steps * (step_delay_ms + per_step_overhead_ms) / 1000.0 * 3 + 60
    return t * llm_factor if llm else t


# ---- collection ---------------------------------------------------------------

def collect_rep(client: IntelliSimClient, sim_id: str, rep: int, raw_dir: Path,
                export_format: str, series: list[dict]) -> dict:
    files: dict[str, str] = {}
    if export_format in ("csv", "jsonl"):
        steps_path = raw_dir / f"{sim_id}-rep{rep}-steps.{export_format}"
        client.export_steps(sim_id, str(steps_path), format=export_format)
        files["steps"] = str(steps_path.relative_to(raw_dir.parent)).replace("\\", "/")
    else:  # paged fallback (pre-U3)
        steps_path = raw_dir / f"{sim_id}-rep{rep}-steps.json"
        pages, page = [], 1
        while True:
            resp = client.get_steps(sim_id, page=page, page_size=500)
            pages.extend(resp.get("items") or [])
            if not resp.get("has_more"):
                break
            page += 1
        steps_path.write_text(json.dumps(pages), encoding="utf-8")
        files["steps"] = str(steps_path.relative_to(raw_dir.parent)).replace("\\", "/")

    for s in series or []:
        data = client.results_series(sim_id, s["property"], s["aggregation"])
        p = raw_dir / f"{sim_id}-rep{rep}-series-{s['property']}.json"
        p.write_text(json.dumps(data), encoding="utf-8")

    sim = client.get_simulation(sim_id)
    sim_path = raw_dir / f"{sim_id}-rep{rep}-simulation.json"
    sim_path.write_text(json.dumps(sim, indent=2), encoding="utf-8")
    files["simulation"] = str(sim_path.relative_to(raw_dir.parent)).replace("\\", "/")
    return files


def tidy_from_steps_csv(steps_csv: Path, run_id: str, tool: str, scenario: str,
                        rep: int, seed: int) -> list[dict]:
    """Minimal generic tidy rows from a U3 CSV export: per-step live agent count
    (metric 'population'). Experiment-specific metrics are extracted by their
    own protocols' collectors on top of the same raw files."""
    per_step: dict[int, int] = {}
    with open(steps_csv, newline="", encoding="utf-8") as f:
        for row in csvmod.DictReader(f):
            if row.get("type") == "agent":
                s = int(row["step"])
                per_step[s] = per_step.get(s, 0) + 1
    return [
        {"run_id": run_id, "tool": tool, "scenario": scenario, "param": "",
         "rep": rep, "seed": seed, "metric": "population", "step": s, "value": n}
        for s, n in sorted(per_step.items())
    ]


# ---- one rep -------------------------------------------------------------------

def run_rep(client: IntelliSimClient, cfg: dict, base_sim_id: str, rep: int, seed: int,
            raw_dir: Path) -> dict:
    name = f"{cfg['experiment']}-rep{rep}"
    row: dict[str, Any] = {"rep": rep, "seed": seed, "sim_id": None, "run_seq": None,
                           "status": "harness_error", "final_step": None,
                           "termination_reason": None, "active_duration_ms": None,
                           "files": {}, "token_usage_total": None, "error": None}
    try:
        dup = client.duplicate_simulation(base_sim_id, name=name)
        sim_id = dup["id"]
        row["sim_id"] = sim_id
        artifacts.register_simulation(
            cfg["experiment"], name, sim_id, source_model=dup.get("model_id", ""),
            provenance=f"duplicate-of {base_sim_id}, rep {rep}, "
            + (f"regen seed {seed}" if cfg.get("regenerate_per_rep") else f"PUT-seed {seed}"),
            runs=f"1 → {seed}", status="active")

        if cfg.get("regenerate_per_rep"):
            client.generate_simulation(sim_id, kind="full", seed=seed)
            client.wait_until(sim_id, {"ready", "generation_failed"}, timeout_s=600)
            sim = client.get_simulation(sim_id)
            if sim["status"] != "ready":
                raise RuntimeError(f"regeneration failed: {sim.get('status_text')}")
        else:
            client.set_run_seed(sim_id, seed)

        run_cfg = cfg.get("run") or {}
        client.run(sim_id, llm_execution_target=run_cfg.get("llm_execution_target"))
        delay = int(run_cfg.get("step_delay_ms", 10))
        try:
            client.control(sim_id, "set_speed", speed_ms=delay)
        except IntelliSimAPIError:
            pass  # run may have finished instantly; speed is best-effort

        sim = client.get_simulation(sim_id)
        steps = sim.get("steps", 1000)
        poll = cfg.get("poll") or {}
        timeout = poll.get("timeout_s") or computed_timeout_s(
            steps, delay, llm=bool(run_cfg.get("llm_execution_target")),
            llm_factor=poll.get("llm_factor", 10))
        try:
            sim = client.wait_until(sim_id, TERMINAL,
                                    interval_s=poll.get("interval_s", 2), timeout_s=timeout)
        except TimeoutError:
            client.control(sim_id, "stop")  # never leave a zombie run (spec §3.5)
            raise

        runs = sim.get("execution_runs") or []
        last = runs[-1] if runs else {}
        row.update({
            "status": sim["status"],
            "run_seq": last.get("seq"),
            "final_step": sim.get("current_step"),
            "termination_reason": last.get("termination_reason"),
            "active_duration_ms": last.get("active_duration_ms"),
            "token_usage_total": (sim.get("token_usage") or {}).get("total"),
        })

        collect = cfg.get("collect") or {}
        row["files"] = collect_rep(client, sim_id, rep, raw_dir,
                                   collect.get("export_format", "csv"),
                                   collect.get("series") or [])
    except Exception as e:  # noqa: BLE001 - recorded, never dropped (spec §4.4)
        row["error"] = str(e)
        if row["status"] not in TERMINAL:
            row["status"] = "harness_error"
    return row


# ---- battery --------------------------------------------------------------------

def run_battery(config_path: Path) -> int:
    cfg = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    if cfg.get("rep_mode", "duplicate") != "duplicate":
        raise SystemExit("rep_mode must be 'duplicate' (D21: a sim runs at most once)")
    if cfg.get("seed_mode", "put") != "put":
        raise SystemExit("seed_mode 'run_body' is not implemented engine-side (D21)")

    out_dir = REPO_ROOT / cfg["output_dir"]
    raw_dir = out_dir / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)

    engine_commit, engine_dirty = git_head(REPO_ROOT.parent / "intellisim.core")
    protocol_commit, _ = git_head(REPO_ROOT)
    n_reps = int(cfg["n_reps"])
    if engine_dirty and n_reps > 3:
        raise SystemExit("engine tree is dirty — allowed for pilots (≤3 reps) only (spec §2.2)")

    client = IntelliSimClient()
    base_sim_id = cfg.get("base_sim_id")
    if not base_sim_id:
        raise SystemExit("config must set base_sim_id (create the base sim first)")
    snap = client.get_model_snapshot(base_sim_id)
    (raw_dir / "model-snapshot.json").write_text(json.dumps(snap, indent=2), encoding="utf-8")

    seeds = cfg.get("seed_list") or [int(cfg["seed_base"]) + k for k in range(1, n_reps + 1)]
    if len(seeds) != n_reps:
        raise SystemExit("seed_list length must equal n_reps")

    base_sim = client.get_simulation(base_sim_id)
    manifest = Manifest(raw_dir / "manifest.json", {
        "schema_version": 1,
        "experiment": cfg["experiment"],
        "protocol_doc": cfg.get("protocol_doc", ""),
        "protocol_commit": protocol_commit,
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "engine_commit": engine_commit,
        "engine_dirty": engine_dirty,
        "model_id": base_sim.get("model_id", ""),
        "model_snapshot_path": "raw/model-snapshot.json",
        "base_sim_id": base_sim_id,
        "sim_ids": [base_sim_id],
        "seeds": seeds,
        "config_path": str(config_path.relative_to(REPO_ROOT)).replace("\\", "/"),
        "harness_args": " ".join(sys.argv),
        "notes": "",
    })

    # Resume: skip reps whose row is finished and whose files exist non-empty (§4.5).
    pending = []
    for k, seed in enumerate(seeds, start=1):
        row = manifest.row_for(k)
        if row and row["status"] == "finished" and all(
                (out_dir / f).exists() and (out_dir / f).stat().st_size > 0
                for f in (row.get("files") or {}).values()):
            print(f"rep {k}: already finished — skipping")
            continue
        pending.append((k, seed))

    failures_in_a_row = 0
    conc = max(1, int(cfg.get("concurrency", 2)))
    with concurrent.futures.ThreadPoolExecutor(max_workers=conc) as pool:
        futures = {pool.submit(run_rep, client, cfg, base_sim_id, k, seed, raw_dir): k
                   for k, seed in pending}
        for fut in concurrent.futures.as_completed(futures):
            row = fut.result()
            if row["status"] != "finished" and row["error"]:
                retry = run_rep(client, cfg, base_sim_id, row["rep"],
                                row["seed"], raw_dir)  # retry once (§4.4)
                row = retry if retry["status"] == "finished" else row
            manifest.upsert_run(row)
            if row["sim_id"] and row["sim_id"] not in manifest.data["sim_ids"]:
                manifest.data["sim_ids"].append(row["sim_id"])
                manifest.flush()
            failures_in_a_row = 0 if row["status"] == "finished" else failures_in_a_row + 1
            print(f"rep {row['rep']}: {row['status']}"
                  + (f" ({row['error']})" if row["error"] else ""))
            if failures_in_a_row >= 3:
                raise SystemExit("3 consecutive failures — stack almost certainly down (§4.4)")

    # Tidy normalization over finished reps.
    tidy_rows: list[dict] = []
    for row in manifest.data["runs"]:
        if row["status"] != "finished" or "steps" not in (row.get("files") or {}):
            continue
        steps_file = out_dir / row["files"]["steps"]
        if steps_file.suffix == ".csv":
            tidy_rows.extend(tidy_from_steps_csv(
                steps_file, run_id=f"intellisim-{cfg['experiment']}-{row['rep']}",
                tool="intellisim", scenario=cfg.get("scenario", ""),
                rep=row["rep"], seed=row["seed"]))
    if tidy_rows:
        tidy_path = raw_dir / "tidy.csv"
        with open(tidy_path, "w", newline="", encoding="utf-8") as f:
            w = csvmod.DictWriter(f, fieldnames=list(tidy_rows[0].keys()))
            w.writeheader()
            w.writerows(tidy_rows)

    done = sum(1 for r in manifest.data["runs"] if r["status"] == "finished")
    print(f"battery complete: {done}/{n_reps} finished")
    return 0 if done == n_reps else 1


# ---- determinism gate (spec §5) ---------------------------------------------------

def _strip_volatile(obj: Any) -> Any:
    """Remove wall-clock-ish keys recursively so the canonical projection only
    carries world state (spec §5: run-metadata excluded)."""
    volatile = {"timestamp", "created_at", "updated_at", "started_at", "finished_at"}
    if isinstance(obj, dict):
        return {k: _strip_volatile(v) for k, v in sorted(obj.items()) if k not in volatile}
    if isinstance(obj, list):
        return [_strip_volatile(v) for v in obj]
    return obj


def canonical_steps_hash(client: IntelliSimClient, sim_id: str) -> tuple[str, int]:
    pages, page = [], 1
    while True:
        resp = client.get_steps(sim_id, page=page, page_size=500)
        pages.extend(resp.get("items") or [])
        if not resp.get("has_more"):
            break
        page += 1
    canon = json.dumps(_strip_volatile(pages), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canon.encode("utf-8")).hexdigest(), len(pages)


def _run_duplicate(client: IntelliSimClient, base_sim_id: str, name: str, seed: int,
                   experiment: str) -> str:
    dup = client.duplicate_simulation(base_sim_id, name=name)
    sim_id = dup["id"]
    artifacts.register_simulation(experiment, name, sim_id,
                                  source_model=dup.get("model_id", ""),
                                  provenance=f"duplicate-of {base_sim_id}, PUT-seed {seed}",
                                  runs=f"1 → {seed}", status="final")
    client.set_run_seed(sim_id, seed)
    client.run(sim_id)
    try:
        client.control(sim_id, "set_speed", speed_ms=10)
    except IntelliSimAPIError:
        pass
    client.wait_until(sim_id, TERMINAL, timeout_s=600)
    return sim_id


def determinism_check(sim_id: str, seed: int | None, out_dir: Path) -> int:
    client = IntelliSimClient()
    base = client.get_simulation(sim_id)
    seed = seed if seed is not None else base["seed"]
    out_dir.mkdir(parents=True, exist_ok=True)
    exp = "exp-smoke"

    a = _run_duplicate(client, sim_id, f"{exp}-det-a", seed, exp)
    b = _run_duplicate(client, sim_id, f"{exp}-det-b", seed, exp)
    c = _run_duplicate(client, sim_id, f"{exp}-det-c", seed + 1, exp)

    hash_a, n_a = canonical_steps_hash(client, a)
    hash_b, n_b = canonical_steps_hash(client, b)
    hash_c, n_c = canonical_steps_hash(client, c)

    same_seed_identical = hash_a == hash_b and n_a == n_b
    diff_seed_differs = hash_a != hash_c

    verdict = {
        "base_sim_id": sim_id,
        "seed": seed,
        "runs": {"a": {"sim_id": a, "hash": hash_a, "steps": n_a},
                 "b": {"sim_id": b, "hash": hash_b, "steps": n_b},
                 "c": {"sim_id": c, "seed": seed + 1, "hash": hash_c, "steps": n_c}},
        "same_seed_identical": same_seed_identical,
        "different_seed_differs": diff_seed_differs,
        "pass": same_seed_identical and diff_seed_differs,
    }
    (out_dir / "determinism-gate.json").write_text(json.dumps(verdict, indent=2),
                                                   encoding="utf-8")
    print(json.dumps(verdict, indent=2))
    return 0 if verdict["pass"] else 1


# ---- CLI ---------------------------------------------------------------------------

def main() -> int:
    ap = argparse.ArgumentParser(description="IntelliSim ensemble runner / determinism gate")
    ap.add_argument("config", nargs="?", help="per-experiment YAML (spec §4.1)")
    ap.add_argument("--determinism-check", action="store_true")
    ap.add_argument("--sim", help="base sim id for --determinism-check")
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--out", default="results/_smoke")
    args = ap.parse_args()

    if args.determinism_check:
        if not args.sim:
            ap.error("--determinism-check requires --sim")
        return determinism_check(args.sim, args.seed, REPO_ROOT / args.out)
    if not args.config:
        ap.error("config path required (or --determinism-check)")
    return run_battery(Path(args.config) if Path(args.config).is_absolute()
                       else REPO_ROOT / "harness" / args.config
                       if not (REPO_ROOT / args.config).exists()
                       else REPO_ROOT / args.config)


if __name__ == "__main__":
    sys.exit(main())
