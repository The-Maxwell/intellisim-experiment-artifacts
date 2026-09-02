"""results/ARTIFACTS.md registry helper (D20).

Every metasystem entity the harness creates gets a row appended in the same
work item that creates it. Nothing is ever deleted. Tables: Chats / Models /
Simulations / Analyses; the summary counts are recomputed on every append.
"""

from __future__ import annotations

import datetime
import re
import sys
import threading
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
ARTIFACTS_PATH = REPO_ROOT / "results" / "ARTIFACTS.md"

# The registry is read-modify-write; concurrent ensemble reps MUST serialize
# their appends or rows get clobbered (D20 would silently lose provenance).
_LOCK = threading.Lock()

_SECTION_FOR_KIND = {
    "chat": "## Chats",
    "model": "## Models",
    "simulation": "## Simulations",
    "analysis": "## Analyses (Level 3)",
}


def today() -> str:
    return datetime.date.today().isoformat()


def append_row(kind: str, cells: list[str]) -> None:
    """Append one row to the kind's table (cells exclude the leading/trailing
    pipes). Removes the "_none yet_" placeholder on first real row.
    Thread-safe (module lock) — ensemble reps append concurrently."""
    with _LOCK:
        _append_row_locked(kind, cells)


def _append_row_locked(kind: str, cells: list[str]) -> None:
    section = _SECTION_FOR_KIND[kind]
    text = ARTIFACTS_PATH.read_text(encoding="utf-8")
    lines = text.splitlines()

    start = next(i for i, l in enumerate(lines) if l.strip() == section)
    # Table ends at the first blank line after the header rows.
    end = start
    for i in range(start + 1, len(lines)):
        if lines[i].strip() == "" and i > start + 2:
            end = i
            break
    else:
        end = len(lines)

    # Drop the placeholder row if present.
    table = [l for l in lines[start:end] if "_none yet_" not in l]
    row = "| " + " | ".join(c.replace("|", "\\|") for c in cells) + " |"
    table.append(row)

    lines[start:end] = table
    text = "\n".join(lines) + ("\n" if text.endswith("\n") else "")
    text = _recount(text)
    ARTIFACTS_PATH.write_text(text, encoding="utf-8", newline="\n")


def _recount(text: str) -> str:
    """Recompute the summary-counts table from the entity tables."""
    def count_rows(section: str) -> int:
        m = re.search(re.escape(section) + r"\n(.*?)(\n## |\Z)", text, re.S)
        if not m:
            return 0
        rows = [l for l in m.group(1).splitlines()
                if l.startswith("|") and "---" not in l and "_none yet_" not in l]
        return max(0, len(rows) - 1)  # minus header row

    counts = {
        "Chats": count_rows("## Chats"),
        "Models": count_rows("## Models"),
        "Simulations": count_rows("## Simulations"),
        "Analyses": count_rows("## Analyses (Level 3)"),
    }
    # Runs = one run per simulation row whose "Runs (seq → seed)" cell records an
    # executed run. A cell starting with "none" (duplication base, or a rep whose
    # battery aborted before it ran) is NOT a run — counting those inflated the
    # total by 13 until the Phase-4 reconciliation caught it (D44).
    #
    # CAVEAT the count cannot fix: register_simulation is called right after
    # duplicate_simulation, i.e. BEFORE the run executes, so a battery that dies
    # mid-flight leaves rows claiming a run that never happened. Only a diff
    # against the live DB's execution_runs settles it (see ARTIFACTS.md §Summary
    # counts for the 2026-07-25 reconciliation).
    sim_section = re.search(re.escape("## Simulations") + r"\n(.*?)(\n## |\Z)", text, re.S)
    runs = 0
    if sim_section:
        for l in sim_section.group(1).splitlines():
            if l.startswith("|") and "---" not in l and "_none yet_" not in l:
                cols = [c.strip() for c in l.strip("|").split("|")]
                if (len(cols) >= 7 and cols[6] not in ("", "—", "Runs (seq → seed)")
                        and not cols[6].lower().startswith("none")):
                    runs += 1

    updated = 0
    for entity, n in [("Chats", counts["Chats"]), ("Models", counts["Models"]),
                      ("Simulations", counts["Simulations"]), ("Runs", runs),
                      ("Analyses", counts["Analyses"])]:
        text, k = re.subn(rf"^\| {entity} \| \d+ \|$", f"| {entity} | {n} |", text, flags=re.M)
        updated += k
    if not updated:
        # The Phase-4 finalized counts table (DB-verified, 3 columns) is in place and
        # must not be clobbered by this weaker row-counting formula. Say so loudly
        # rather than leaving the reader with silently stale counts.
        print("WARNING: ARTIFACTS.md carries the finalized DB-verified counts table; the row "
              "was appended but the counts were NOT updated. Re-run the reconciliation "
              "(ARTIFACTS.md -> 'Verification method') before quoting any count.",
              file=sys.stderr)
    return text


def register_model(experiment: str, name: str, model_id: str, provenance: str,
                   status: str = "active") -> None:
    append_row("model", [today(), experiment, name, model_id, provenance, status])


def register_simulation(experiment: str, name: str, sim_id: str, source_model: str,
                        provenance: str, runs: str = "", status: str = "active") -> None:
    append_row("simulation", [today(), experiment, name, sim_id, source_model,
                              provenance, runs, status])
