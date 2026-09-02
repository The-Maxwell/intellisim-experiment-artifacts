# EXP-A evacuation — attempt 8 — fidelity scoring (CLEAN BATTERY #4 of 5 — SUCCESS)

Engine: core `0e69b09`. Outcome: **success, 1 dialogue turn (zero refinements)**.

| # | Element | Score | Note |
|---|---|---|---|
| 1 | Walls + single 1.2 m east door | 1 | east door mid-wall, 4 cells = 2 m |
| 2 | Occupant ≈1.3 m/s | 2 | 2.6 cells/step @ 0.5 m/cell |
| 3 | Count 100 + random | 2 | both |
| 4 | Move-toward-exit | 2 | ✓ |
| 5 | Exit removal | 2 | position-in + set has_exited + remove_agent |
| 6 | Termination when empty | 2 | population==0 unprompted (5th consecutive) |
| 7 | Collision/impenetrability | 2 | block + filled walls + fill:false door |
| 8 | Remaining/left tracking | 2 | population + agents_removed monitors + line chart |

**Turn-1 total: 15/16 — threshold passed, zero refinements.**

Smoke (seed 424608, 300 steps → max_steps): movement ✓, removals ✓ (24/100 evacuated, 76 wedged
— slow-drain regime as attempts 6–7). **A1-countable success.**
