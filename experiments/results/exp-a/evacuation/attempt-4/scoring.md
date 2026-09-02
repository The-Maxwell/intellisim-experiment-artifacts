# EXP-A evacuation — attempt 4 — fidelity scoring (pre-U8; superseded per D26)

Engine: core `e5f23a1` (U6+U6b+U7, pre-U8). Cut after 3 dialogue turns by the D24 fix-and-rerun
rule; retained as evidence, excluded from the clean N=5 battery (attempts 5–9).

## Turn-1 draft score (protocol §4) — best draft of the campaign so far

| # | Element | Score | Note |
|---|---|---|---|
| 1 | Walls + single 1.2 m east door | 1 | 30×30 @ 0.5 m/cell; east door mid-wall gap, 3 cells = **1.5 m** (1.2 m not expressible at this granularity) |
| 2 | Occupant ≈1.3 m/s | 2 | 2.6 cells/step with explicit unit note |
| 3 | Count 100 + random placement | 2 | both |
| 4 | Move-toward-exit | 2 | `move_toward exit_door` |
| 5 | Exit removal | 2 | structurally correct rule (position-in + set evacuated + remove) — see run caveat |
| 6 | Termination when empty | 2 | **U7 live-verified**: `termination {population, eq, 0, visitor}` authored unprompted |
| 7 | Collision/impenetrability | 2 | **U7 live-verified**: `collision_mode: block` authored unprompted; walls-only geometry (no floor jam — the U7 doc warning worked) |
| 8 | Remaining/left tracking | 2 | line chart Inside (population) + Evacuated (agents_removed); `evacuated_monitor` mislabel (population source) noted |

**Turn-1 total: 15/16 — threshold passed with zero refinements.**

## Run evidence (sim `exp-A-evac-attempt-4`, seed 424604, 300 steps, finished `max_steps`)

- Movement + crowd formation ✓: all 100 visitors at x≥26 by step 100 (61 stacked at x=28) — a
  queue at the door, exactly as prompted.
- Evacuations ✗: population 100 flat for 300 steps; termination never fired.
- Root causes (engine, pre-U8): the solid `exit_door` rectangle sealed its own doorway (`fill`
  was visual-only), and the removal rule's `position in` form was a silent always-false no-op.
- Refinements 1–2 both had the LLM set the door's `fill: false` — exactly the right intuition,
  which the engine then ignored; its second reply re-asserted the same no-op. No chat-reachable
  fix existed → **U8** (core `0e69b09`).

## Findings carried to the report

- U7 works: both previously-inexpressible requirements (stop condition, impenetrability) now
  authored correctly on the FIRST turn, unprompted.
- Turn-1 structural quality is high (15/16, 47 s to draft, ~4 min to a ready sim incl. scoring).
- Behavioral validation (the smoke run) catches what structural validation cannot — the article's
  three-level validation story in miniature.
- Silent no-op conditions are now readiness errors (U8c) — validation grows with each discovered gap.
