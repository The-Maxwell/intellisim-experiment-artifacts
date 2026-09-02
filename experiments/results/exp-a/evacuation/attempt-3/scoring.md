# EXP-A evacuation — attempt 3 — fidelity scoring (pre-U7; superseded per D25)

Engine: core `a62d30d` (U6+U6b, pre-U7). Attempt cut after 5 dialogue turns by the D24/D25
fix-and-rerun rule; retained as evidence, excluded from the clean N=5 battery (attempts 4–8).

## Turn-1 draft score (protocol §4)

| # | Element | Score | Note |
|---|---|---|---|
| 1 | Walls + single 1.2 m east door | 1 | 30×30 @ 0.5 m/cell; full walls; east door in the middle BUT 2 cells = 1.0 m (1.2 m not expressible at this granularity) |
| 2 | Occupant ≈1.3 m/s | 2 | visitor movable, speed 2.6 cells/step with explicit 0.5 m/cell mapping = 1.3 m/s at 1 step = 1 s |
| 3 | Count 100 + random placement | 2 | both |
| 4 | Move-toward-exit | 2 | `move_toward` targeting exit_door |
| 5 | Exit removal | 2 | position-in-door + status→evacuated + remove_agent |
| 6 | Termination when empty | 0 | not stated turn-1; **not Level-1-authorable pre-U7** (contract excluded simulation_config) |
| 7 | Collision/impenetrability | 1 | collision_mode not exposed pre-U7; LLM compensated with barrier/proximity speed-0 rules (partial) |
| 8 | Remaining/left tracking | 1 | agents_removed monitor only; display message claimed an "inside" tracker that never materialized (fail-soft drop) |

**Turn-1 total: 11/16** (threshold ≥13 & no zeros).

## Refinement trajectory

1. **Ref 1 (tracker, template 1)** → SUCCESS: `inside_monitor_line_chart` with Inside +
   Evacuated series. Item 8 → 2 (running total 12).
2. **Ref 2 (stop condition, template 1)** → stated the stop intent (description updated — item
   6 → 1 on the protocol's intent fallback; running total 13 = threshold) BUT also emitted rule
   `stop_when_all_evacuated` with a `custom` action `{engine_action: "stop_simulation"}` —
   inoperative (rules cannot stop a run) and incomplete (`missing_field:
   parameters["set_properties"]`) → **model unready** (blocks §3 step 6).
3. **Ref 3 (remove the rule; repair phrasing outside the two templates — D25)** → assistant
   claimed "Removed the stop rule" but the merge is **upsert-only by design**: the rule
   persisted. Misleading display message noted as a finding.
4. **Ref 4 (disable or fix it)** → rule disabled (`enabled: false`) — the correct user remedy —
   but `ValidateCompleteness` still blocked readiness on the disabled rule (over-strict).

No chat-reachable path to readiness remained without engine jargon → D24 fix-and-rerun: **U7**
(termination + collision_mode exposed to Level-1; disabled-rule issues degrade to warnings),
core `e5f23a1`. Post-U7 this very model reads `simulation_ready: true` (verified via API).

## Findings carried to the report

- U6/U6b live-verified: first prompt → valid rich draft in 8.4 s; no numeric/bool envelope failures.
- Level-1 seam gaps (pre-U7): termination and collision authoring — both asked for verbatim by
  the pre-registered prompt, both inexpressible → now fixed (U7).
- Merge safety (upsert-only, no delete) defeats LLM self-repair by removal, and the assistant's
  display message misreports the outcome.
- Fail-soft widget drop (turn 1) contradicted the display message ("widgets" plural, one materialized).
- The engine deficiencies discovered here should be evaluated as engineering results in the article's
  structural-validity discussion, not hidden.
