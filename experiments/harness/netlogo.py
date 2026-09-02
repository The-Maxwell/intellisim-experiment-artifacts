"""NetLogo headless BehaviorSpace wrapper + CSV normalizer (harness spec §6).

Installed: NetLogo 7.0.0 at F:\\Program Files\\NetLogo (D22; model files are the
7.x .nlogox format). Override with NETLOGO_HOME or a config `netlogo.home`.

Usage:
  python -m harness.netlogo --model <path.nlogox> --setup-file <xml> \
      --experiment <name> --table <out.csv> [--threads 4]
  python -m harness.netlogo --smoke        # Phase-1 Fire smoke (pilot check 4)
"""

from __future__ import annotations

import argparse
import csv
import os
import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_NETLOGO_HOME = Path(os.environ.get("NETLOGO_HOME", r"C:\Program Files\NetLogo"))
MODELS_LIB = DEFAULT_NETLOGO_HOME / "models"

FIRE_MODEL = MODELS_LIB / "Sample Models" / "Earth Science" / "Fire.nlogox"
EPIDEM_MODEL = MODELS_LIB / "Curricular Models" / "epiDEM" / "epiDEM Basic.nlogox"


def netlogo_version(home: Path = DEFAULT_NETLOGO_HOME) -> str:
    readme = home / "readme.md"
    if readme.exists():
        first = readme.read_text(encoding="utf-8", errors="replace").splitlines()[0]
        return first.strip("# ").strip()
    return str(home)


def run_headless(model: Path, setup_file: Path, experiment: str, table_out: Path,
                 *, threads: int = 4, home: Path = DEFAULT_NETLOGO_HOME) -> subprocess.CompletedProcess:
    """Shell out to netlogo-headless.bat; stdout/stderr captured to a log next
    to the CSV; the exact model file used is archived beside the output."""
    table_out.parent.mkdir(parents=True, exist_ok=True)
    archived = table_out.parent / model.name
    if not archived.exists():
        shutil.copy2(model, archived)  # archive the exact model used (spec §6.1)

    cmd = [
        str(home / "netlogo-headless.bat"),
        "--model", str(model),
        "--setup-file", str(setup_file),
        "--experiment", experiment,
        "--table", str(table_out),
        "--threads", str(threads),
    ]
    log_path = table_out.with_suffix(".log")
    proc = subprocess.run(cmd, capture_output=True, text=True, shell=False)
    log_path.write_text(
        f"$ {' '.join(cmd)}\n\n--- stdout ---\n{proc.stdout}\n--- stderr ---\n{proc.stderr}\n",
        encoding="utf-8")
    if proc.returncode != 0:
        raise RuntimeError(f"netlogo-headless exited {proc.returncode}; see {log_path}")
    if not table_out.exists() or table_out.stat().st_size == 0:
        raise RuntimeError(f"netlogo produced no table output; see {log_path}")
    return proc


# ---- BehaviorSpace table normalization (spec §6.3) ---------------------------

def parse_table(table_csv: Path) -> tuple[list[str], list[dict]]:
    """Parse a BehaviorSpace --table CSV (6 preamble lines, then the header row)."""
    with open(table_csv, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    header_idx = next(i for i, r in enumerate(rows) if r and r[0] == "[run number]")
    header = rows[header_idx]
    out = []
    for r in rows[header_idx + 1:]:
        if not r or not r[0]:
            continue
        out.append(dict(zip(header, r)))
    return header, out


def normalize_fire(table_csv: Path, tidy_out: Path, *, scenario: str = "wildfire",
                   seed_base: int = 0) -> int:
    """Fire end-of-run rows → tidy schema (spec §6.3). Metrics:
    burned_fraction, percolated. Param column: density (percent → fraction)."""
    header, rows = parse_table(table_csv)
    # BehaviorSpace names metric columns after the reporter EXPRESSIONS —
    # resolve them by substring so cosmetic whitespace differences don't matter.
    burned_col = next(c for c in header if "burned-trees" in c)
    percolated_col = next((c for c in header if "max-pxcor" in c), None)
    tidy = []
    for r in rows:
        rep = int(r["[run number]"])
        density = float(r["density"])
        pairs = [(burned_col, "burned_fraction")]
        if percolated_col:
            pairs.append((percolated_col, "percolated"))
        for metric_col, metric in pairs:
            tidy.append({
                "run_id": f"netlogo-fire-{rep}-p{density:g}",
                "tool": "netlogo", "scenario": scenario,
                "param": density / 100.0, "rep": rep,
                "seed": seed_base + rep, "metric": metric, "step": "",
                "value": float(r[metric_col]),
            })
    tidy_out.parent.mkdir(parents=True, exist_ok=True)
    with open(tidy_out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["run_id", "tool", "scenario", "param",
                                          "rep", "seed", "metric", "step", "value"])
        w.writeheader()
        w.writerows(tidy)
    return len(tidy)


# ---- Phase-1 smoke (pilot check 4) ---------------------------------------------

FIRE_SMOKE_SEED_BASE = 424000


def smoke() -> int:
    out_dir = REPO_ROOT / "results" / "_smoke" / "netlogo"
    setup = REPO_ROOT / "harness" / "netlogo-experiments" / "fire-smoke.xml"
    table = out_dir / "fire-smoke-table.csv"
    print(f"NetLogo: {netlogo_version()}")
    run_headless(FIRE_MODEL, setup, "fire-smoke", table)
    n = normalize_fire(table, out_dir / "tidy.csv", seed_base=FIRE_SMOKE_SEED_BASE)
    print(f"fire smoke OK: {table.name} parsed, {n} tidy rows")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="NetLogo headless runner")
    ap.add_argument("--smoke", action="store_true", help="Phase-1 Fire smoke run")
    ap.add_argument("--model")
    ap.add_argument("--setup-file")
    ap.add_argument("--experiment")
    ap.add_argument("--table")
    ap.add_argument("--threads", type=int, default=4)
    args = ap.parse_args()
    if args.smoke:
        return smoke()
    if not all([args.model, args.setup_file, args.experiment, args.table]):
        ap.error("--model/--setup-file/--experiment/--table required (or --smoke)")
    run_headless(Path(args.model), Path(args.setup_file), args.experiment,
                 Path(args.table), threads=args.threads)
    return 0


if __name__ == "__main__":
    sys.exit(main())
