# EXP-A evacuation — attempt 6 — fidelity scoring (CLEAN BATTERY #2 of 5 — SUCCESS)

Engine: core `0e69b09`. Outcome: **success, 1 dialogue turn (zero refinements)**.

## Turn-1 draft score (protocol §4)

| # | Element | Score | Note |
|---|---|---|---|
| 1 | Walls + single 1.2 m east door | 1 | east door mid-wall, but 8 cells = **4 m** (over-wide) |
| 2 | Occupant ≈1.3 m/s | 2 | 2.6 cells/step @ 0.5 m/cell |
| 3 | Count 100 + random | 2 | both |
| 4 | Move-toward-exit | 2 | ✓ |
| 5 | Exit removal | 2 | position-in + set has_left + remove_agent |
| 6 | Termination when empty | 2 | population==0, authored unprompted |
| 7 | Collision/impenetrability | 2 | block + filled walls + fill:false door (U8 pattern native) |
| 8 | Remaining/left tracking | 2 | one line chart with Inside (population) + Left (agents_removed) |

**Turn-1 total: 15/16 — threshold passed, no refinements needed.**

## Smoke (sim `exp-A-evac-attempt-6`, seed 424606, 300 steps → max_steps)

- Movement toward door ✓; removals occur ✓ (first at step 0 — 4 spawned inside the door region;
  continuous thereafter).
- Drain rate LOW: 25/100 evacuated in 300 steps (vs attempt 5's 91 in 12 steps through a
  narrower gap) — crowd/wall wedging dominates under the default collision `revert` policy.
  Large between-attempt behavioral variance under the identical prompt = the spread EXP-A
  measures; wedging → Phase-2 calibration (U5 `best_effort`).
- Termination did not fire (75 remaining).

## Verdict

Valid runnable model within 0 refinements → **A1-countable success**.
