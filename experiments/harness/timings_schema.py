"""timings.json validation + derived durations (harness spec §9, EXP-A).

Interactive Playwright UI sessions write one file per generation attempt:
results/exp-a*/raw/attempt-<id>/timings.json. This module is the single source
of the derivation rules (consumed by stats/figures for F4/T5/MT1).

Usage: python -m harness.timings_schema <path...>   # validate + print derived
"""

from __future__ import annotations

import datetime
import json
import sys
from pathlib import Path

CANONICAL_STAGES = ["prompt_sent", "draft_ready", "valid_save", "sim_generated", "smoke_run_done"]
OUTCOMES = {"success", "invalid_model", "gave_up"}
SCENARIOS = {"evacuation", "wildfire", "epidemic"}


class TimingsError(ValueError):
    pass


def _parse_ts(s: str) -> datetime.datetime:
    dt = datetime.datetime.fromisoformat(s)
    if dt.tzinfo is None:
        raise TimingsError(f"timestamp {s!r} has no UTC offset (ISO-8601 with offset required)")
    return dt


def validate(doc: dict) -> dict:
    """Validate one timings.json document; returns derived durations (seconds).

    Rules (spec §9): stages append-only in canonical order, strictly increasing;
    total = prompt + completion; reasoning ≤ completion; failed attempts
    truncate stages and set outcome.
    """
    if doc.get("schema_version") != 1:
        raise TimingsError("schema_version must be 1")
    if doc.get("scenario") not in SCENARIOS:
        raise TimingsError(f"scenario must be one of {SCENARIOS}")
    if doc.get("outcome") not in OUTCOMES:
        raise TimingsError(f"outcome must be one of {OUTCOMES}")

    stages = doc.get("stages") or []
    names = [s["name"] for s in stages]
    if names != CANONICAL_STAGES[: len(names)]:
        raise TimingsError(f"stages must be a prefix of {CANONICAL_STAGES}, got {names}")
    if doc["outcome"] == "success" and len(names) != len(CANONICAL_STAGES):
        raise TimingsError("outcome=success requires all canonical stages")

    ts = [_parse_ts(s["ts_iso"]) for s in stages]
    for a, b in zip(ts, ts[1:]):
        if b <= a:
            raise TimingsError("stage timestamps must be strictly increasing")

    tok = doc.get("tokens") or {}
    if tok:
        if tok.get("total") != tok.get("prompt", 0) + tok.get("completion", 0):
            raise TimingsError("tokens.total must equal prompt + completion")
        if tok.get("reasoning", 0) > tok.get("completion", 0):
            raise TimingsError("tokens.reasoning must be ≤ completion (engine invariant)")

    idx = {n: i for i, n in enumerate(names)}
    derived: dict[str, float] = {}
    for name, i in idx.items():
        if i > 0:
            derived[f"dur_{name}_s"] = (ts[i] - ts[i - 1]).total_seconds()
    if "valid_save" in idx:
        derived["time_to_model_s"] = (ts[idx["valid_save"]] - ts[0]).total_seconds()
    if "sim_generated" in idx:
        derived["time_to_runnable_s"] = (ts[idx["sim_generated"]] - ts[0]).total_seconds()
    if "smoke_run_done" in idx:
        derived["total_time_s"] = (ts[idx["smoke_run_done"]] - ts[0]).total_seconds()
    return derived


def main() -> int:
    rc = 0
    for arg in sys.argv[1:]:
        try:
            derived = validate(json.loads(Path(arg).read_text(encoding="utf-8")))
            print(f"{arg}: OK {json.dumps(derived)}")
        except (TimingsError, KeyError, json.JSONDecodeError) as e:
            print(f"{arg}: INVALID — {e}")
            rc = 1
    return rc


if __name__ == "__main__":
    sys.exit(main())
