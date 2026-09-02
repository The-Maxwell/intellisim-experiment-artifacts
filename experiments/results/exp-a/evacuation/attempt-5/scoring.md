# EXP-A evacuation — attempt 5 — fidelity scoring (CLEAN BATTERY #1 of 5 — SUCCESS)

Engine: core `0e69b09` (U6..U8, frozen for the battery). Outcome: **success** — 2 dialogue
turns (initial + 1 behavioral refinement), all 5 canonical stages completed.

## Turn-1 draft score (protocol §4)

| # | Element | Score | Note |
|---|---|---|---|
| 1 | Walls + single 1.2 m east door | 1 | 30×30 @ 0.5 m/cell; east door mid-wall; opening 2 cells (1 wall-overlapped) ≈ 0.5–1.0 m — not 1.2 m |
| 2 | Occupant ≈1.3 m/s | 2 | 2.6 cells/step @ 0.5 m/cell |
| 3 | Count 100 + random placement | 2 | both |
| 4 | Move-toward-exit | 2 | `move_toward exit_door` gated on `has_left == false` |
| 5 | Exit removal | 2 | position-in-door + set has_left + remove_agent (U8b live-verified) |
| 6 | Termination when empty | 2 | `{population, eq, 0, visitor}` authored unprompted (3rd attempt in a row) |
| 7 | Collision/impenetrability | 2 | `collision_mode: block`; walls filled/solid; **door authored `fill: false` — the U8 passable-door pattern used natively on turn 1** |
| 8 | Remaining/left tracking | 2 | remaining_inside (population), cumulative_exited (agents_removed), line chart with both — all semantically correct |

**Turn-1 total: 15/16** — threshold (≥13, no zeros) passed with zero refinements.

## Refinement trajectory

1. Smoke 1 (sim `exp-A-evac-attempt-5`, seed 424605, 300 steps → max_steps): 1 evacuation
   (an agent spawned in the door region), then population flat at 99. Cause: the 2-cell door's
   single free cell exactly touches both flanking wall edges — touching counts as overlap, so
   agents entering it are collision-evicted each step. A ≥3-cell opening avoids the edge-touch.
2. **Refinement 1 (template 2: "change the door width to exactly 1.2 meters" + passability
   restated):** LLM widened the wall gap to 5 cells (2.5 m — overshoot; its "1.2 m = 3 cells"
   reply also implies 0.4 m/cell, inconsistent with its own 0.5 m/cell hall) and kept the door
   sensor at w3 h2. Item 1 stays 1.
3. Smoke 2 (sim `exp-A-evac-attempt-5-sim2`, seed 424615, 300 steps): **evacuations work —
   100 → 9 by step 12** (91 removed through the door; crowding visible in the first steps).
   9 stragglers stay wedged against walls for the remaining 287 steps (default collision
   `revert` stuck-policy; U5 `best_effort`/`max_iterations` tuning is the pre-planned Phase-2
   calibration item), so `termination` did not fire and the run ended `max_steps`.

## Verdicts

- Protocol §3 step 7 smoke criteria: movement toward door ✓, removals ✓ → **valid runnable
  model** (A1-countable success in ≤6 iterations: used 1 refinement).
- Findings: U7+U8 combined let gpt-4.1 express the ENTIRE prompt (geometry, behavior, collision,
  termination, tracking) in one turn; residual gaps are quantitative (door width quantization &
  overshoot; straggler wedging) — exactly the calibration/verification territory of EXP-B/C.
