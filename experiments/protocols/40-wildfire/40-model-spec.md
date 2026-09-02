# EXP-F Model Spec — Wildfire percolation (IntelliSim ⇄ NetLogo Fire)

> **Purpose (one line).** ODD specification of the IntelliSim forest-fire percolation model, docked to the canonical NetLogo Fire model [NL-Fire], for the wildfire generality study (EXP-F).
>
> **Requires engine upgrades:** U1 (per-run/placement seed control), U2 (early termination), U3 (bulk export). See [`../../engine/10-engine-upgrades-spec.md`](../../engine/10-engine-upgrades-spec.md).
>
> **Related:** protocol [`./41-protocol.md`](./41-protocol.md) · numbers/targets [`../../article/03-baselines-and-benchmarks.md`](../../article/03-baselines-and-benchmarks.md) §6 · citations [`../../article/04-citation-register.md`](../../article/04-citation-register.md) · terminology [`../../article/02-terminology.md`](../../article/02-terminology.md).
>
> **Note (public archive):** this is the pre-registration document, frozen before execution.
> Fields marked `TODO(as-built)` were closed out in the results report —
> see `results/exp-f/REPORT.md` and `results/exp-f/reference-model/`.
>
> Format follows the ODD protocol, 2020 update [ODD2020]; sub-elements that do not apply are marked **N/A** honestly. All runs use the `none` (rule-based) LLM strategy — this study validates the engine and the generated model, not LLM execution.

---

## 1. Purpose and patterns

**Purpose.** Reproduce the canonical site-percolation phase transition of forest-fire spread on a square lattice, as a *generality* demonstration that an IntelliSim-generated rule-only model behaves like an established third-party ABM. The reference model is NetLogo Fire (Wilensky 1997) [NL-Fire]; the theoretical anchor is the square-lattice site-percolation threshold **p_c ≈ 0.5927** (4-neighbour / von Neumann connectivity) [Percolation].

**Patterns used for validation** (pattern-oriented modelling, [Grimm2005]):

| # | Pattern | Quantity | Target |
|---|---|---|---|
| P1 | Sharp phase transition in burn-through | percolation probability P(reach right edge) vs density p | S-shaped curve crossing 0.5 in a narrow band near p_c ≈ 0.59 [Percolation], [NL-Fire] |
| P2 | Burned-fraction growth with density | mean final burned fraction vs p | monotone rise, steepest near p_c |
| P3 | Docking parity with NetLogo Fire | both curves from IntelliSim and NetLogo Fire | statistically indistinguishable per pre-registered criteria (see [`./41-protocol.md`](./41-protocol.md)) |

---

## 2. Entities, state variables, and scales

**Entities.** One agent archetype (`tree`) plus the environment. No mobile agents; no other agent types. Optional one static shape (`ignition_line`) only if the ignition-fallback path is used (see §7 R1).

### 2.1 Archetype `tree`

| Attribute | Value | Notes |
|---|---|---|
| Movement (`MoveType`) | **none / immobile** | trees never move |
| Footprint | **point** | one point per tree; `Collidable = false` |
| States (state machine) | `unburned`, `burning`, `burned` | `InitialState = unburned` |
| Property `burn_left` | number, integer, `min 0`, default **`T_burn` (default 1)**, mutable | countdown used by the burnout submodel (§7); see the ordering note in §3.2 |
| Property `color` | color, optional | conventional display property auto-stamped by the engine; not read by any rule. State-based colouring (green/red/black) is a display concern, not a state variable |

`T_burn` = number of steps a tree stays `burning` before becoming `burned`. Default **1** to match NetLogo Fire's one-tick burn; the Phase-1 completeness smoke (§3.2) may raise it — record the chosen value in §9 (as-built) and [`../../DECISIONS.md`](../../DECISIONS.md).

### 2.2 Environment

| Attribute | Value | Notes |
|---|---|---|
| Width × Height | **101 × 101 cells** (10 201 cells) | pre-registered; NetLogo Fire's shipped default world is 251 × 251 — we deviate for runtime and configure NetLogo to match 101 × 101 (differences table, [`./41-protocol.md`](./41-protocol.md)) |
| Torus | **OFF** | NetLogo Fire is non-toroidal; fire starts at the left edge and there is a physical right edge to reach |
| CollisionMode | **none** | trees are points; no physical crowding needed |
| Global properties | none | N/A |

**Scales.** Space is abstract lattice cells (no metric conversion — unlike the evacuation study, wildfire percolation is dimensionless in space). Time is abstract simulation steps; one step ≈ one fire "generation" (one ring of spread) subject to the phase-ordering verification in §3.2. No real-world time/length mapping is claimed.

---

## 3. Process overview and scheduling

### 3.1 Per-step schedule

Each step, the engine evaluates the rule set (§7) per agent in **priority-descending** order; conditions within a rule are AND-combined. The logical order of effects per step:

1. **Ignition seed** (step 0 only): trees in the leftmost column (x = 0) transition `unburned → burning` (rule R1).
2. **Spread**: any `unburned` tree with ≥ 1 `burning` tree within Euclidean radius 1.0 transitions `unburned → burning` (rule R2).
3. **Burn countdown**: each `burning` tree decrements `burn_left` (rule R3).
4. **Burnout**: each `burning` tree with `burn_left ≤ 0` transitions `burning → burned` (rule R4).
5. **Termination check** (U2): if the count of `burning` trees == 0, the run finishes early with `termination_reason = condition_met`; otherwise continue until `sim.Steps` (max-steps cap, §5).

### 3.2 Scheduling subtlety — same-step propagation & burnout ordering (pre-registered)

Whether a *just-ignited* tree can (a) ignite its neighbours in the **same** step, or (b) burn out in the same step before its neighbours see it, depends on the engine's phase ordering: whether state transitions are applied immediately (visible mid-step to later-evaluated agents) or deferred to end-of-step, and the per-agent rule evaluation order.

**Why this matters — and why it mostly does not for the headline metrics.** The two headline metrics (final **burned fraction** and **percolation**/right-edge reach) depend *only* on which trees ultimately burn — i.e. on lattice connectivity of the cluster touching the ignition column — **provided every burning tree ignites all of its unburned neighbours before it burns out** (the *completeness* condition). They are invariant to `T_burn` and to same-step-vs-deferred ordering. Only **duration** (step count) is sensitive to ordering and to `T_burn`.

**Pre-registered measurement convention.**
- We count fire "generations" by **step index**; nominal expectation is one ring of 4-neighbour spread per step.
- **Completeness gate (Phase-1 smoke, mandatory before EXP-F):** ignite a single interior tree in a fully-treed 101×101 field (density 1.0) and verify (i) the burned region grows as a diamond (4-neighbourhood) and (ii) **no** unburned tree ever remains adjacent to a burned tree at run end (completeness). If completeness fails (trees burning out before igniting neighbours), raise `T_burn` until it holds; record the resolved `T_burn`, the observed rings-per-step, and whether transitions are immediate or deferred in §9 (as-built) and [`../../DECISIONS.md`](../../DECISIONS.md).
- **NetLogo docking note:** NetLogo Fire spreads exactly one ring per tick and burns one tick. Any residual difference in burn duration / rings-per-step is documented in the protocol's differences table; it does not affect burned-fraction or percolation.

---

## 4. Design concepts

| Concept | This model |
|---|---|
| Basic principles | Site percolation on a square lattice; deterministic nearest-neighbour spread [Percolation], [NL-Fire] |
| Emergence | Phase transition (P1) and burned-fraction curve (P2) emerge from local ignition rules — not imposed |
| Adaptation / Objectives / Learning / Prediction | **N/A** — trees have no decision-making, goals, learning, or foresight (rules-only, `none` strategy) |
| Sensing | A tree senses the `state` of trees within radius 1.0 (via the `count`/`proximity` condition, edge-to-edge; for point footprints this is centre-to-centre) |
| Interaction | Ignition: a `burning` tree causes state change in `unburned` neighbours. Agent–agent only; no agent–environment feedback |
| Stochasticity | **Placement only** — which cells hold trees is randomised per replication (§5). Fire spread itself is fully deterministic (no `random` gate). This is the key contrast with the epidemic model, whose spread is stochastic |
| Collectives | **N/A** — the fire front is emergent, not represented as an entity |
| Observation | Per-step population by state (U3 export + `results/series`): counts of unburned/burning/burned. Derived per run: final burned fraction, right-edge-reached boolean, duration (final step). See §2 patterns |

---

## 5. Initialization

| Item | Value | Notes |
|---|---|---|
| World | 101 × 101, torus off, collision none | §2.2 |
| Tree count | **N_trees = round(p · W · H) = round(p · 10 201)**, round-half-up | density p set per sweep point (§ protocol). Worked values below |
| Placement | **[primary] uniform** over the grid, fixed count N_trees; **[fallback] harness-generated manual** positions (one tree per sampled cell) | see §5.1 |
| Initial state | all trees `unburned`; `burn_left = T_burn` | left column ignited at step 0 by R1, not at init |
| Igniter | none as an entity (primary); optional `ignition_line` shape (fallback R1, §7) | |
| `sim.Steps` (max-steps cap) | **400** | safe headroom; runs terminate early via U2 when burning == 0. A 101-wide 4-neighbour front needs ≥ ~101 steps; irregular clusters extend it — 400 is generous. Confirm in pilot |
| Seed | per-replication placement seed (see §5.1); no rule-level RNG to seed | |

**Worked tree counts** (N_trees = round(p · 10 201), round-half-up):

| p | p·10201 | N_trees | | p | p·10201 | N_trees |
|---|---|---|---|---|---|---|
| 0.40 | 4080.4 | **4080** | | 0.60 | 6120.6 | **6121** |
| 0.45 | 4590.45 | **4590** | | 0.61 | 6222.6 | **6223** |
| 0.50 | 5100.5 | **5101** | | 0.62 | 6324.6 | **6325** |
| 0.55 | 5610.6 | **5611** | | 0.63 | 6426.6 | **6427** |
| 0.56 | 5712.6 | **5713** | | 0.64 | 6528.6 | **6529** |
| 0.57 | 5814.6 | **5815** | | 0.65 | 6630.7 | **6631** |
| 0.58 | 5916.6 | **5917** | | 0.70 | 7140.7 | **7141** |
| 0.59 | 6018.6 | **6019** | | 0.75 | 7650.75 | **7651** |
| | | | | 0.80 | 8160.8 | **8161** |

### 5.1 Placement mechanism & per-replication variation (pre-registered)

Because fire spread is **deterministic**, all replication-to-replication variance in EXP-F comes from **tree placement** — not from a run-level RNG. This interacts with U1: U1's per-run seed keeps generated placement fixed (U1 acceptance #3), so re-running one sim with different U1 seeds would yield **identical** wildfire trajectories. Therefore each replication must be a **fresh placement**.

- **[Primary] engine uniform placement, distinct placement seed per replication.** 30 replications = 30 sims (or 30 model duplicates), each generated/initialised with a distinct placement seed so the engine draws N_trees cells independently. Uniform placement may place >1 tree in a cell (occupancy > 1): **measure realized per-cell occupancy in Phase-1 calibration** and record it; document any occupancy > 1 as a differences-table row vs the strict one-tree-per-cell NetLogo lattice ([`./41-protocol.md`](./41-protocol.md)).
- **[Fallback] harness-generated manual placement.** The harness samples N_trees **distinct** cells uniformly at random with a harness RNG seeded per replication, then creates each sim with those manual positions (exactly one tree per cell → true lattice, no multiplicity, byte-for-byte reproducible from the harness seed). Use this if (i) changing the seed does not re-randomise engine placement, or (ii) occupancy > 1 materially shifts p_mid vs NetLogo.
- **Phase-1 verification (mandatory):** confirm whether engine placement is re-derived from the (sim or run) seed. Record the resolved mechanism in §9 and [`../../DECISIONS.md`](../../DECISIONS.md). The fallback is the cleaner NetLogo dock and doubles as a fidelity improvement, so switching to it is a pre-approved, logged decision (not a re-litigation).

---

## 6. Input data

**N/A.** The model uses no external time-series or GIS input; the forest is generated procedurally from density p and a placement seed.

---

## 7. Submodels — exact rule table

All rules `AppliesTo = [tree]`. Conditions are AND-combined. `r = 1.0` (Euclidean, edge-to-edge; see §7.1). Priorities are descending.

| Rule | Priority | Conditions (AND) | Action | Once/Cooldown | Purpose |
|---|---|---|---|---|---|
| **R1** ignite-seed | 100 | `step == 0` **AND** `position: x == 0` | `transition → burning` | ExecuteOnce | ignite the leftmost tree column at t=0 |
| **R2** spread | 50 | `state == unburned` **AND** `count(neighbors within r=1.0 where state == burning) ≥ 1` | `transition → burning` | — | 4-neighbour ignition |
| **R3** burn-countdown | 20 | `state == burning` | `modify_property burn_left −= 1` | — | age the fire (only relevant if `T_burn > 1`) |
| **R4** burnout | 10 | `state == burning` **AND** `property burn_left ≤ 0` | `transition → burned` | — | extinguish after `T_burn` steps |

**Termination (U2, evaluated after the persist phase each step):** `population(state == burning) == 0` → finish early, `termination_reason = condition_met`. (Reuses the U2 `population` primitive; see [`../../engine/10-engine-upgrades-spec.md`](../../engine/10-engine-upgrades-spec.md) U2.)

**R1 ignition — primary vs fallback.** Primary uses the `position` condition to select the x = 0 column. **Phase-1 verification:** confirm the `position` condition supports a coordinate equality/threshold (`x == 0`, or `x <= 0`). If not, use the **fallback**: add a static rectangular shape `ignition_line` (1 cell wide, full height, at x = 0) and set R1 conditions to `step == 0` AND `proximity to shape "ignition_line" within radius 0.5` → `transition → burning`. Both ignite exactly the trees whose cell touches the left edge (matching NetLogo Fire, which ignites all left-column trees). Record the chosen path in §9.

**With `T_burn = 1`** rules R3/R4 collapse to "a burning tree becomes burned the step after ignition" — subject to the §3.2 completeness gate. If the gate forces `T_burn ≥ 2`, R3 provides the countdown.

### 7.1 Neighbourhood mapping (radius → neighbourhood) — explicit

The `count`/`proximity` radius is Euclidean, edge-to-edge; for point footprints on integer cells this is centre-to-centre distance in cells:

| Radius r | Orthogonal (dist 1.0) | Diagonal (dist √2 ≈ 1.414) | Effective neighbourhood |
|---|---|---|---|
| **1.0** | included (≤ 1.0) | excluded | **4-neighbourhood (von Neumann)** ✓ matches NetLogo Fire |
| 1.5 | included | included | 8-neighbourhood (Moore) |

**We use r = 1.0 → 4-neighbourhood**, matching NetLogo Fire's spread and the p_c ≈ 0.5927 anchor (which is the site threshold for 4-connectivity) [Percolation]. **Inclusivity caveat (verify Phase-1):** this assumes the radius test is inclusive (`distance ≤ r`). If it is strict (`< r`), the orthogonal neighbour at exactly 1.0 is excluded — use `r = 1.01` instead. Record in §9. Note: under uniform placement, two trees sharing a cell are at distance 0 ≤ r and count as mutual neighbours (expected; part of the occupancy-multiplicity deviation).

### 7.2 Outputs / measured quantities (per run)

| Quantity | Definition |
|---|---|
| **burned fraction** | (count of `burned` trees at run end) ÷ N_trees |
| **percolation (reached right edge)** | boolean: any tree at column x = W−1 = 100 ends `burned` (or `burning`) |
| **duration** | final step index at termination (U2) |
| per-step state populations | counts of unburned/burning/burned each step (U3 export) — for diagnostics and figures |

Determinism: given a fixed placement, a run is fully reproducible (no rule-level RNG). Across replications, only placement varies (§5.1).

---

## 8. Generation fidelity checklist (used by [`./41-protocol.md`](./41-protocol.md) Part 1)

Scored on each Level-1 generated model (pass/fail per item); the fidelity score = items passed ÷ 10. This is the scenario-specific checklist referenced by the generation protocol.

| # | Required element (demanded by the NL prompt) | Pass condition |
|---|---|---|
| 1 | Single static tree archetype | exactly one archetype, `MoveType` none/immobile, point footprint |
| 2 | Three states + initial | `unburned` (initial), `burning`, `burned` (or clearly equivalent) |
| 3 | Density-parameterised placement | trees placed at requested density; count ≈ round(p·W·H) |
| 4 | Left-edge ignition at start | a rule/initialisation igniting the x = 0 column at step 0 |
| 5 | Nearest-neighbour spread | unburned + ≥1 burning neighbour (4-neighbourhood / small radius) → burning |
| 6 | Burnout | burning → burned after ~1 step; burned does not re-ignite |
| 7 | Early termination | run stops when no burning trees remain (U2 condition present) |
| 8 | Reportable outputs | model exposes state populations enabling burned-fraction + right-edge computation |
| 9 | World/settings | 101×101 (or as prompted), CollisionMode none, non-torus |
| 10 | No "confident incompetence" | no spurious extra archetypes/rules/movement; semantics match the prompt [terminology: "confident incompetence"] |

---

## 9. As-built (filled during Phase 2/3 — placeholder)

> Populate after the reference model is generated (EXP-F Part 1) and calibrated. Until then this section is a template; every filled value must trace to a `results/exp-f/` artifact.

- **Model ID / snapshot:** `TODO(as-built)` — MongoDB model ID + JSON snapshot path under `results/exp-f/`.
- **Generation origin:** best of 5 attempts (attempt #, chat ID) + list of every manual refinement edit.
- **Resolved `T_burn`:** `TODO(as-built)` (default 1; raised iff completeness gate failed) + completeness-smoke evidence path.
- **Transition ordering observed:** immediate vs deferred; rings-per-step measured — `TODO(as-built)`.
- **Placement mechanism resolved:** uniform (seeded) vs harness-manual — `TODO(as-built)`; realized per-cell occupancy histogram path.
- **Radius inclusivity resolved:** `r = 1.0` vs `1.01` — `TODO(as-built)`.
- **R1 ignition path resolved:** `position x==0` vs `ignition_line` shape — `TODO(as-built)`.
- **NetLogo Fire burn/tick semantics confirmed (Phase-1 smoke):** `TODO(as-built)` — record whether it burns exactly one tick, spreads one ring/tick, and its default density-slider→fraction mapping.
- **Engine commit / date:** `TODO(as-built)`.

---

## Citations used

[NL-Fire], [Percolation], [Grimm2005], [ODD2020] — all registered in [`../../article/04-citation-register.md`](../../article/04-citation-register.md). No number in this doc is invented; density-derived counts are shown with arithmetic (§5). **Deviations must be logged in [`../../DECISIONS.md`](../../DECISIONS.md).**
