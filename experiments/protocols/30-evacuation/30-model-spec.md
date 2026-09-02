# Evacuation model specification (ODD) — the deep case study

> **Purpose.** The reference building-evacuation model for EXP-A/B/C/D/E/H: one conceptual model with scenario variants V1–V6 (+ stretch V7–V9) parameterized per experiment. The primary path is Level-1 NL **generation** of this model (EXP-A, [`31-generation-protocol.md`](31-generation-protocol.md)) followed by minimal logged refinement; this spec is the reference the generated model must functionally match (basis of the fidelity checklist).

**Requires:** U2 (early termination), U4 (sub-cell speed fidelity), U5 (collision robustness) for congestion variants; U1/U3 for experiment execution — [`../../engine/10-engine-upgrades-spec.md`](../../engine/10-engine-upgrades-spec.md).
**Numbers source:** [`../../article/03-baselines-and-benchmarks.md`](../../article/03-baselines-and-benchmarks.md) §1–§4. **Deviations must be logged in `DECISIONS.md`.**

---

## 1. ODD — Purpose and patterns

**Purpose:** simulate pedestrian egress from simple single-storey geometries to (a) verify component behavior against RiMEA tests [RiMEA], (b) validate emergent door flow and total egress time against the SFPE hydraulic model [SFPE], (c) support docking (EXP-D) and LLM-strategy (EXP-E) studies.

**Patterns the model must reproduce** (pattern-oriented evaluation [Grimm2005]): (P1) assigned walking speeds are realized within ±5% in free flow; (P2) congestion forms at the exit and outflow is flow-limited ≈ Fs·We [SFPE]; (P3) congestion localizes at the upstream bottleneck (RiMEA T12 sense); (P4) no wall penetration.

## 2. ODD — Entities, state variables, and scales

| Entity | State variables |
|---|---|
| **Occupant** (agent archetype `person`, variant-specific subclasses) | position (integer cell, engine); assigned speed `walk_speed` (cells/step, immutable number property); `reaction_left` (number, countdown steps; V3 only); `target_exit` (enum; V6 only); state (`moving`; single-state machine unless variant needs more) |
| **Walls** (environment shapes) | static solid rectangles, 1 cell thick (`CollisionMode: block`) |
| **Exit** | a **gap** in a wall (no shape — engine has no passable-zone primitive; line shapes may mark it visually/for measurement only) |
| **Environment** | Width×Height cells; `Torus: false`; `CollisionMode: block` |

**Scales:** 1 cell = 0.4 m; 1 step = 0.3 s; 1 cell/step = 1.333 m/s (D11, baselines §1). Occupant footprint: **circle, radius 0.5 cell** (body diameter 0.4 m). Time horizon: variant-specific steps cap (≈3× expected egress), with U2 early stop at `population == 0`.

## 3. ODD — Process overview and scheduling

Per engine step: (1) rule evaluation per agent in priority order (first satisfied rule set fires per the engine's priority/cooldown semantics); (2) movement integration (U4 sub-cell accumulator); (3) collision resolution (block mode, U5 config); (4) removals applied; (5) state/statistics persisted. All variants run strategy `none` (rules-only) except EXP-E, which swaps the LLM strategy on the same V2 model.

## 4. ODD — Design concepts

- **Basic principles:** goal-directed straight-line locomotion + hard-body exclusion; flow limitation emerges from collision physics at the door — it is **not** scripted.
- **Emergence:** queue/arch at the exit, flow-limited drain time, congestion localization.
- **Adaptation/objectives:** fixed objective (reach assigned exit); no utility maximization. **Learning/prediction:** none (rules-only). In EXP-E, decision-only LLM strategies add adaptive label choice (see [`35-strategy-study-protocol.md`](35-strategy-study-protocol.md)).
- **Sensing:** none needed for movement (targets are coordinates); collision is physical, not sensed.
- **Interaction:** indirect, via body exclusion (no social forces — stated limitation).
- **Stochasticity:** **initialization only** — random placement and property sampling (reaction delays, speed-class assignment) from the generation seed. Movement/collision are deterministic. ⇒ **Replication = per-rep generation seeds** (distinct placements), not run seeds; models with no `random` conditions produce identical runs under a fixed world. (Run-seed variation via U1 applies only where run-time RNG exists.)
- **Collectives:** none. **Observation:** per-step population, `agents_removed` counter, per-agent positions (steps export U3); widgets: population line chart, `sim_metric` monitor (`agents_removed`), agent table.

## 5. ODD — Initialization

Variant tables in §8. Placement `random` (uniform in the start region) unless stated `manual`. Property init: `walk_speed` per variant (fixed or class-assigned); `reaction_left` sampled uniform integer (V3). Counts fixed (`CountMode: fixed`).

## 6. ODD — Input data

None (no external time series). All parameters from this spec; benchmark constants from baselines.

## 7. ODD — Submodels (rules)

Reference rule set (V2 shown; variant deltas in §8). Exact engine encoding recorded in the as-built section after EXP-A.

| # | Rule | AppliesTo | Conditions (AND) | Actions | Priority | Notes |
|---|---|---|---|---|---|---|
| R1 | exit-reached | person | `position` X ≥ 39 | `remove_agent` | 100 | "Evacuated" primitive; VERIFY at build: single-axis `gte` on the position condition (the `in_range` X-or-Y quirk does not apply to single-axis compares) |
| R2 | walk-to-exit | person | — (always; or state `moving`) | `move_toward` target `"39,19"`, speed = `walk_speed` value | 50 | Straight line to door center; VERIFY at build whether action speed can read a property — if not, speed is baked per archetype (speed-class archetypes) |
| R0 | reaction-countdown (V3 only) | person | `property` reaction_left > 0 | `modify_property` reaction_left −1 | 90 | Countdown avoids per-agent step-vs-property comparison, which the engine lacks |
| R2′ | gated walk (V3) | person | `property` reaction_left ≤ 0 | as R2 | 50 | Replaces R2 |
| R3a/R3b | corner navigation (V4) | person | `position` in leg A (single-axis compares; use `composite` AND — never `in_range` on position, which is X-or-Y) | `move_toward` waypoint / final exit | 60/50 | Two-stage waypoint routing (no pathfinding in engine) |
| R4 | assigned exit (V6) | per-archetype | — | `move_toward` own exit; removal rule near own exit only | 100/50 | Two archetypes with distinct targets |

**Exit-detection design:** removal triggers on a coordinate threshold in the door gap (past the wall plane). Walls are closed rectangles; the gap is the only reachable crossing, so the threshold is unambiguous. Alternative (`distance` < 1.5 cells to a door-center point) is the fallback if single-axis position compares prove unavailable — decide at build, record in as-built.

## 8. Scenario variants

Common: `Torus: false`, `CollisionMode: block`, walls 1 cell thick, U2 termination `population == 0`, strategy `none`.

### V1 — RiMEA T1 corridor (speed fidelity)
| Item | Value |
|---|---|
| Env | 103 × 7 cells; walls y=0 and y=6 (full length) and x=0; east end open |
| Interior | corridor 5 cells (2.0 m) wide × x ∈ [1,102] |
| Agents | 1; **manual** placement at (1,3); `walk_speed` = 1.0 cell/step (1.333 m/s ≈ RiMEA 1.33) |
| Rules | R2 target `"102,3"`; R1 removal at X ≥ 101 (distance travelled = 100 cells = 40 m) |
| Expected | 100 steps = 30.0 s; pass band 26–34 s = 87–113 steps [RiMEA] |
| Stochasticity | none — deterministic single measurement |

### V2 — SFPE room (EXP-C reference; also EXP-E base and EXP-D extension base)
| Item | Value |
|---|---|
| Env | 40 × 40 cells |
| Interior | x,y ∈ [1,38] → 38×38 cells = **15.2 × 15.2 m = 231 m²** |
| Door | **3-cell gap (1.2 m), pre-registered primary** — east wall x=39, y ∈ [18,20]; fallback 2 cells (0.8 m) only via a DECISIONS row (bands for both pre-computed in [`33-sfpe-protocol.md`](33-sfpe-protocol.md) §3) |
| Agents | 100 `person`; random placement over interior; `walk_speed` = 1.0 cell/step; **no reaction delays** (t_pre = 0) |
| Rules | R1 (X ≥ 39), R2 (target `"39,19"`) |
| Initial density | 100 / 231 m² ≈ **0.43 P/m²** < 0.54 → early phase is a valid SFPE free-speed probe |
| Steps cap | 900 (3-cell door) |

### V3 — RiMEA T5 reaction-time room
| Item | Value |
|---|---|
| Env | 22 × 15; interior 20×13 cells = 8.0 × 5.2 m (RiMEA: 8×5 m; 0.2 m quantization noted) |
| Door | 3-cell gap east wall, centered (T5 tests reaction times, not flow; 1 m→1.2 m quantization noted in report) |
| Agents | 10; random placement; `walk_speed` 1.0; `reaction_left` ~ **uniform integer [34, 333] steps** = 10.2–99.9 s ≈ U(10 s, 100 s) [RiMEA]; sampled at generation |
| Rules | R0 + R2′ + R1 |
| Pass basis | each agent's first displacement occurs exactly when its countdown hits 0; assigned delays uniform |

### V4 — RiMEA T6 corner
| Item | Value |
|---|---|
| Geometry | L-corridor, 2 m (5 cells) wide; horizontal leg ~12 m then left turn, vertical leg ~12 m upward; `TODO(baselines): exact T6 leg dimensions from [RiMEA] during Phase 1` (pass criterion — zero wall penetration — is dimension-insensitive) |
| Agents | 20; random placement in the first 4 m of leg A; `walk_speed` 1.0 |
| Rules | R3a (leg A → waypoint at inner-corner center), R3b (→ exit at far end of leg B), R1 (removal at leg-B end) |
| Pass basis | post-hoc from U3 export: no agent position ever inside a wall rectangle; all 20 removed |

### V5 — RiMEA T7 demographic speeds
| Item | Value |
|---|---|
| Env | corridor 10 cells (4 m) wide × 103 long (V1 stretched); agents spaced to avoid interaction |
| Agents | 50 = **5 speed-class archetypes × 10** (speed-class-as-archetype is the pre-registered mechanism for heterogeneous speeds); class speeds = RiMEA Table-1 class means — `TODO(baselines): pull exact Table-1 rows from [RiMEA] in Phase 1` (young ≈1.5–1.6 → elderly ≈1.0–1.2 m/s per baselines §4); cells/step = v_m/s ÷ 1.3333 |
| Pass basis | each agent's realized free-flow speed (displacement over steps 2–51) within ±5% of its class speed; realized histogram = assigned distribution |

### V6 — RiMEA T10 assigned exits
| Item | Value |
|---|---|
| Env | hall ~20 × 10 m with two 3-cell exits: west wall gap (Exit A) and east wall gap (Exit B) — simplified realization of T10's intent (directed exit choice, no route search) |
| Agents | 23 in two archetypes: 12 → Exit A, 11 → Exit B (assignment counts `TODO(baselines): confirm T10 room-assignment split from [RiMEA]`) |
| Rules | R4 per archetype (opposite targets + removal thresholds on opposite walls) |
| Pass basis | 100% of each archetype removed at its own wall (last recorded position side) |

### Stretch variants (designed at execution, sketches)
- **V7 (T12 bottleneck):** Room 1 (150 agents) → door → corridor → Room 2 → exit; metric = occupancy time series in two measurement zones (positions from export); expect congestion only upstream.
- **V8 (T13 stair-analog):** corridor → "stair" zone modeled as a low-speed region — mechanism: zone-gated rule swaps movement speed (e.g., 0.55 cells/step ≈ 0.73 m/s [SFPE] stair k) while agent is inside the zone (`barrier`/position condition on a marker); expect growing queue at stair foot.
- **V9 (T4 flow):** 4.0 m (10-cell) opening, upstream feeding crowd; measure specific flow vs density in a defined measurement rectangle (per [`32-rimea-protocol.md`](32-rimea-protocol.md)).

## 9. Generation vs authoring & fidelity checklist basis

Primary path: **Level-1 generation** of V2 from the NL prompt in [`31-generation-protocol.md`](31-generation-protocol.md), then minimal manual refinement (every edit logged in the as-built section). Other variants derive from the frozen V2 by documented manual edits (geometry/agents/rules deltas above) — variant derivation is engineering, not a generation experiment. The EXP-A **fidelity checklist** (scored 0–2 per item) instantiates §7–§8: walls+door geometry; occupant archetype with speed; (variant) reaction mechanism; move-toward-exit behavior; exit removal; termination; collision enabled; correct counts.

## 10. As-built (frozen 2026-07-18, D27)

**Model:** `exp-evac-V2-reference`, id `6a5bb24f06d0910a77424b0c` (duplicate of EXP-A attempt 7
`6a5ba4f235e9bbebcf40392c` + the manual edits below, each applied via one API PUT). Snapshot:
`results/exp-a/evacuation/reference/model.json`. **Engine:** core `feature/experiment-enablers`
@ `525dca0` (= battery engine `0e69b09` + two calibration fixes: `c29b71b` at_shape boundary
rounding, `525dca0` shape aim point). **U5 config:** engine defaults (revert, 4 iterations) —
calibration pilot 2 finished cleanly with zero stragglers, no tuning needed.

**Manual edits from attempt 7 (complete list):**
1. name/description; agent uid `visitor` → `person` (rules/termination/widgets re-pointed).
2. Environment 30×30 → **40×40**; shapes rebuilt to §8 V2: walls `wall_north (0,0,40×1)`,
   `wall_south (0,39,40×1)`, `wall_west (0,1,1×38)`, `wall_east_upper (39,1,1×17)`,
   `wall_east_lower (39,21,1×18)` (all `fill:true`), door `exit_door (39,18,1×3, fill:false)`
   — the U8 passable-shape realization of the spec's "gap in the wall" (the passable-zone
   primitive exists as of U8; §2's "no shape" note is superseded), plus `interior
   (1,1,38×38, fill:false, visible:false)` as the placement region marker.
3. `person`: count 100, placement **`at_shape` → `interior`** (realizes "random over interior";
   plain `random` samples the whole world incl. wall cells), **footprint circle r=0.5** (§2).
4. `move_toward` speed → **1.0** (cell/step; action-speed literal — property-driven action speed
   is unavailable, resolving §7 R2's VERIFY: per-archetype baked speeds, as anticipated).
5. Kept from attempt 7: rules `move_towards_exit_door` (property `has_exited` eq false →
   move_toward `exit_door`) and `exit_when_at_door` (**`position in exit_door`** + has_exited
   false → set has_exited + increment global `evacuated_count` + remove_agent) — resolving §7
   R1's VERIFY: single-axis position compares do NOT exist; the U8 `position in`-shape condition
   is the exit-detection mechanism (removal on ENTERING the door plane, not past it);
   termination `population == 0 (person)`; widgets (population + evacuated monitors, line chart).

**Calibration facts (pilots `exp-CAL-v2-pilot` seed 434201 pre-fix, `exp-CAL-v2-pilot2` same
seed post-fix; `results/_calibration/REPORT.md`):**
- Two engine defects found & fixed (D27): at_shape float→int rounding placed 6/100 agents one
  cell outside the region (into walls — unrecoverable under revert); `move_toward` aimed at a
  rectangle's top-left ANCHOR (all 100 agents converged on the door's wall-touching corner row
  → total gridlock at 81 remaining).
- Post-fix pilot 2: **full egress in 46 steps (13.8 s), `termination_reason: condition_met`**
  (U2 live on the reference model), monotone drain, zero stragglers.
- P1 speed: crowd median endpoint speed 1.008 cells/step (commanded 1.0); free-flow ±5%
  verification belongs to V1/V5 (isolated agents). Path-length measures on integer positions
  overestimate (rounding zigzag) — use endpoint displacement.
- **P2 door flow: 2.27 agents/step = 7.6 P/s ≈ 6.5× SFPE's 1.17 P/s** (Fs·We = 1.3×0.9).
  Flow IS door-limited and constant-rate (qualitative P2 holds), but the lattice crowd has no
  speed–density coupling and removal-on-entry has zero doorway dwell → the EXP-C ±10–15%
  absolute band is expected to fail; report per the pre-registered risk clause (qualitative
  congestion + honest quantitative deviation). Decision deferred to EXP-C execution.
- Footprint circle r=0.5: no instability; effective door = rows 19–20 (row 18 overlaps the
  upper wall for an r=0.5 body) ≈ 0.8 m — the discrete analog of SFPE's We = 0.9 m.
