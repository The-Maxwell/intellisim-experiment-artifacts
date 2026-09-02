# EXP-A evacuation — attempt 7 — fidelity scoring (CLEAN BATTERY #3 of 5 — SUCCESS)

Engine: core `0e69b09`. Outcome: **success, 1 dialogue turn (zero refinements)**.

## Turn-1 draft score (protocol §4)

| # | Element | Score | Note |
|---|---|---|---|
| 1 | Walls + single 1.2 m east door | 1 | east door mid-wall, 4 cells = **2 m** |
| 2 | Occupant ≈1.3 m/s | 2 | 2.6 cells/step @ 0.5 m/cell |
| 3 | Count 100 + random | 2 | both |
| 4 | Move-toward-exit | 2 | ✓ |
| 5 | Exit removal | 2 | position-in + set has_exited + increment global + remove_agent |
| 6 | Termination when empty | 2 | population==0 unprompted (4th consecutive attempt) |
| 7 | Collision/impenetrability | 2 | block + filled walls + fill:false door |
| 8 | Remaining/left tracking | 2 | population monitor + **declared global `evacuated_count` with increment-on-exit** + line chart with both — the most sophisticated tracking design of the battery, invented unprompted |

**Turn-1 total: 15/16 — threshold passed, zero refinements.**

## Smoke (sim `exp-A-evac-attempt-7`, seed 424607, 300 steps → max_steps)

- Movement ✓; removals ✓ (continuous; 18/100 evacuated, 82 wedged at end — slow-drain regime like
  attempt 6; free door cells = middle 2 of 4 after edge-touch eviction).
- Termination did not fire.

## Verdict

Valid runnable model, 0 refinements → **A1-countable success**.
