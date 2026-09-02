# EXP-A evacuation — attempt 9 — fidelity scoring (CLEAN BATTERY #5 of 5 — SUCCESS)

Engine: core `0e69b09`. Outcome: **success, 1 dialogue turn (zero refinements)** — weakest draft
of the battery, exactly at threshold.

| # | Element | Score | Note |
|---|---|---|---|
| 1 | Walls + single 1.2 m east door | 1 | east door mid-wall, 2 cells = **1.0 m** |
| 2 | Occupant ≈1.3 m/s | 1 | speed 2 cells/step ≈ 1.0 m/s (no unit note; 23% slow) |
| 3 | Count 100 + random | 2 | both |
| 4 | Move-toward-exit | 2 | ✓ |
| 5 | Exit removal | 2 | position-in + status→exited + remove_agent |
| 6 | Termination when empty | 2 | population==0 unprompted (6th consecutive) |
| 7 | Collision/impenetrability | 2 | block + filled walls + fill:false door |
| 8 | Remaining/left tracking | 1 | remaining ✓ (population); **exited widgets broken** — `agent_property has_exited` counted over LIVE agents is always 0 (exited agents are removed); left-count only derivable |

**Turn-1 total: 13/16 — at threshold (≥13, no zeros), zero refinements.**

Smoke (seed 424609, 300 steps → max_steps): movement ✓, removals ✓ (first at step 1; 11/100
evacuated — narrowest effective door of the battery: 1 clear cell after edge-touch), 89 remaining.
**A1-countable success.**
