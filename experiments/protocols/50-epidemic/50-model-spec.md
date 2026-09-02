# EXP-G Model Spec — Spatial SIR epidemic (IntelliSim ⇄ NetLogo epiDEM Basic)

> **Purpose (one line).** ODD specification of the IntelliSim spatial SIR model, docked to NetLogo epiDEM Basic [NL-epiDEM] and to the analytic SIR final-size relation [SIR-finalsize], for the epidemic generality study (EXP-G).
>
> **Requires engine upgrades:** U1 (per-run seed → trajectory variation), U2 (early termination on `infected == 0`), U3 (bulk export). See [`../../engine/10-engine-upgrades-spec.md`](../../engine/10-engine-upgrades-spec.md).
>
> **Related:** protocol [`./51-protocol.md`](./51-protocol.md) · numbers/targets [`../../article/03-baselines-and-benchmarks.md`](../../article/03-baselines-and-benchmarks.md) §7 · citations [`../../article/04-citation-register.md`](../../article/04-citation-register.md) · terminology [`../../article/02-terminology.md`](../../article/02-terminology.md).
>
> **Note (public archive):** this is the pre-registration document, frozen before execution.
> Fields marked `TODO(as-built)` were closed out in the results report —
> see `results/exp-g/REPORT.md` and `results/exp-g/reference-model/`.
>
> Format follows the ODD protocol, 2020 update [ODD2020]; inapplicable sub-elements are marked **N/A**. All runs use the `none` (rule-based) LLM strategy — this study validates the engine and the generated model, not LLM execution.

---

## 1. Purpose and patterns

**Purpose.** Reproduce the classic SIR epidemic dynamics of a spatially-embedded, mobile population as a *generality* demonstration that an IntelliSim-generated rule-only model matches both an analytic benchmark and an established third-party ABM. Reference ABM: NetLogo epiDEM Basic (Yang & Wilensky 2011) [NL-epiDEM]; analytic anchor: the SIR final-size relation [SIR-finalsize].

**Patterns used for validation** (pattern-oriented modelling, [Grimm2005]):

| # | Pattern | Quantity | Target |
|---|---|---|---|
| P1 | Single-peak epidemic curve | I(t) | rises then falls to 0 (outbreak then burnout) |
| P2 | Final size increases with transmissibility | recovered fraction at end vs R₀ | monotone increasing across the 3 sweep points |
| P3 | Analytic final-size proximity | final size vs `z` solving `ln(s∞)=R₀(s∞−1)` | observed ≤ analytic (spatial/finite-N depression), within a pre-registered band [`./51-protocol.md`](./51-protocol.md) |
| P4 | Docking parity with epiDEM Basic | I(t) peak height/time, final size | statistically indistinguishable per pre-registered criteria [`./51-protocol.md`](./51-protocol.md) |

---

## 2. Entities, state variables, and scales

**Entities.** One agent archetype (`person`) plus the environment. No shapes; no other agent types.

### 2.1 Archetype `person`

| Attribute | Value | Notes |
|---|---|---|
| Movement (`MoveType`) | **random walk** | `move` action, direction random each step |
| Speed | **1 cell/step** | one step in a random direction per step |
| Footprint | **point** | `Collidable = false` (CollisionMode none) |
| States (state machine) | `susceptible`, `infected`, `recovered` | `InitialState = susceptible` |
| Property `recovery_left` | number, integer, `min 0`, default **`T_r`**, mutable | recovery countdown (§7); starts at `T_r`, decremented only while `infected` |
| Property `color` | color, optional | display only; not read by rules |

**Recovery-timer design (pre-registered — countdown, not timestamp).** The engine may not support writing the *current step* into a property at the moment of infection (i.e. an `infected_at = step` timestamp). **Verify in Phase-1**; regardless, the pre-registered mechanism is a **countdown**: `recovery_left` defaults to `T_r` for all persons (susceptibles carry it unused), and rules decrement it once per step while `infected`, transitioning to `recovered` at ≤ 0 (§7). This needs no step-write capability. If the timestamp path is confirmed available it may be used as an equivalent alternative (logged), but the countdown is the design of record.

### 2.2 Environment

| Attribute | Value | Notes |
|---|---|---|
| Width × Height | **~50 × 50 cells** | pre-registered nominal; final value = density-matched to epiDEM defaults, recorded in Phase-1 smoke (§5) |
| Torus | **ON** | epiDEM's world wraps; a person leaving one edge reappears opposite. **Verify epiDEM default** in Phase-1; if epiDEM does not wrap, set torus OFF to match and add a differences-table row [`./51-protocol.md`](./51-protocol.md) |
| CollisionMode | **none** | persons are points; no physical crowding |
| Global properties | none | N/A |

**Scales.** Space is abstract cells; time is abstract steps. Unlike evacuation, **no metric length/time mapping is claimed** — SIR dynamics are compared in dimensionless terms (R₀, fractions, step-indexed curves). N = **200** persons nominal; initial infected = **2** nominal (both density-/default-matched to epiDEM in Phase-1, §5).

---

## 3. Process overview and scheduling

### 3.1 Per-step schedule

Each step, rules (§7) are evaluated per agent in priority-descending order; conditions AND-combined. Logical order of effects:

1. **Move**: every person takes one random-direction step (speed 1), wrapping at the torus edges (rule R1). S, I, and R all move (matches epiDEM).
2. **Infection**: each `susceptible` with ≥ 1 `infected` within radius `r` becomes `infected` with probability `β` (rule R2, seeded `random` gate).
3. **Recovery countdown**: each `infected` decrements `recovery_left` (rule R3).
4. **Recovery**: each `infected` with `recovery_left ≤ 0` becomes `recovered` (rule R4).
5. **Termination check** (U2): if count of `infected` == 0 → finish early (`termination_reason = condition_met`); else continue to `sim.Steps` cap.

### 3.2 Infection probability semantics (pre-registered — CRITICAL)

The engine's `random` condition is a **single probability gate per rule evaluation** (seeded RNG). Combined with `count(infected within r) ≥ 1`, this means:

> **The effective per-step probability that a susceptible with *any* infected neighbours becomes infected is exactly `β`, independent of how many infected neighbours it has.**

Epidemiological meaning: this is a **per-step, per-susceptible infection hazard** conditioned on ≥ 1 local infected contact — *not* a per-contact Bernoulli trial. It is a saturating/frequency-independent local hazard (one-or-many infected neighbours give the same β). This is the pre-registered construction.

- **Contrast with a per-contact model:** if one wanted per-neighbour Bernoulli infection (probability `1 − (1−q)^k` for `k` infected neighbours, per-contact `q`), that requires a different construction (e.g. k independent evaluations, or a `custom` condition) — **not** used here. This difference vs epiDEM's per-encounter "infection-chance" is declared in the protocol's differences table [`./51-protocol.md`](./51-protocol.md).
- **Neighbour-count filtering** (`count ... where state == infected`) is the same primitive the wildfire model relies on; **verify in Phase-1** exactly how the count/proximity condition filters counted neighbours (by `state`, by archetype, or by a target selector) and record it in §9.

### 3.3 Same-step ordering subtlety (pre-registered convention)

As in the wildfire model, whether a *just-infected* person can (a) transmit in the **same** step, or (b) begin its recovery countdown / recover the same step, depends on engine phase ordering (immediate vs deferred transitions; per-agent order). Pre-registered convention:

- Count infection "generations" by **step index**.
- The countdown design (default `recovery_left = T_r`, decrement while infected) makes the infectious period ≈ `T_r` steps **modulo** one step of ordering slack; the exact realised mean infectious period is **measured in Phase-2 calibration** and recorded in §9 (as-built).
- Verify during Phase-1 smoke whether transitions are immediate or deferred; record it. This ordering also affects the empirical R₀ measurement (see [`./51-protocol.md`](./51-protocol.md)), so it must be pinned before calibration.

---

## 4. Design concepts

| Concept | This model |
|---|---|
| Basic principles | Spatial SIR: mobile agents, local stochastic transmission, timed recovery with immunity [SIR-finalsize], [NL-epiDEM] |
| Emergence | Epidemic curve (P1), final size (P2/P3) emerge from local contact rules, not imposed |
| Adaptation / Objectives / Learning / Prediction | **N/A** — no decision-making, goals, learning, or foresight (rules-only, `none` strategy) |
| Sensing | A person senses the `state` of persons within radius `r` (count/proximity condition, edge-to-edge; torus-wrapped — verify §7.1) |
| Interaction | Infection: an `infected` neighbour raises a `susceptible`'s per-step hazard to β (§3.2). Agent–agent only |
| Stochasticity | Random movement direction; the infection `random` gate (β); initial-infected selection; (any placement randomness). All seeded → reproducible under fixed seed (U1) |
| Collectives | **N/A** — no represented groups/networks (contacts are purely spatial) |
| Observation | Per-step S/I/R populations (U3 export + `results/series`). Derived per run: peak I height, peak I time (step), final size = recovered fraction at termination |

---

## 5. Initialization

| Item | Value | Notes |
|---|---|---|
| World | ~50 × 50, torus ON, collision none | density-/default-matched to epiDEM in Phase-1 (§2.2) |
| Population N | **200** nominal | matched to epiDEM defaults in Phase-1; record exact mapping |
| Placement | uniform random over the grid | positions randomised per replication seed (U1) |
| Initial states | **2** persons `infected`, remaining `susceptible` | epiDEM may express this as an initial infected **%** — take epiDEM's default in Phase-1 and record the exact count/percentage mapping |
| `recovery_left` | `T_r` for all persons | only decremented while infected (§2.1) |
| `sim.Steps` (max-steps cap) | **2000** | generous headroom; runs terminate early via U2 at `infected == 0`. Confirm typical burnout well under this in the pilot |
| Seed | per-replication run seed (U1) | drives movement, infection gate, initial-infected/placement selection |

**epiDEM-matching values (`N`, world size, initial infected, contact radius r, β, T_r) are finalised in Phase-1 smoke and recorded in §9 + [`../../DECISIONS.md`](../../DECISIONS.md).** The three transmissibility points (β/r) are chosen in calibration (see [`./51-protocol.md`](./51-protocol.md)).

### 5.1 Per-replication variation (pre-registered)

Unlike wildfire, the epidemic has **rule-level stochasticity** (random movement + infection gate), so U1's per-run seed genuinely produces distinct trajectories from a fixed initial model (U1 acceptance #1). Therefore **30 replications = 30 distinct U1 run-seeds** on one simulation per parameter point — the natural U1 use case. (Preferably the seed also re-randomises initial-infected identity and placement; if U1 keeps those fixed, movement + infection stochasticity still yield trajectory spread — acceptable, noted as a minor difference and recorded in §9.)

---

## 6. Input data

**N/A.** No external epidemiological time-series or contact-network data; the population and disease parameters are generated from N, initial-infected, r, β, T_r.

---

## 7. Submodels — exact rule table

All rules `AppliesTo = [person]`. Conditions AND-combined. `r` and `β` fixed per parameter point (calibrated, [`./51-protocol.md`](./51-protocol.md)); `T_r` fixed per model. Priorities descending.

| Rule | Priority | Conditions (AND) | Action | Once/Cooldown | Purpose |
|---|---|---|---|---|---|
| **R1** move | 100 | *(always applies)* | `move(random, speed 1)` | — | random walk (S/I/R all move) |
| **R2** infect | 50 | `state == susceptible` **AND** `count(neighbors within r where state == infected) ≥ 1` **AND** `random(p = β)` | `transition → infected` | — | local stochastic transmission (§3.2) |
| **R3** recover-countdown | 30 | `state == infected` | `modify_property recovery_left −= 1` | — | age the infection |
| **R4** recover | 20 | `state == infected` **AND** `property recovery_left ≤ 0` | `transition → recovered` | — | recover + gain immunity after `T_r` steps |

**Termination (U2, after persist phase):** `population(state == infected) == 0` → finish early, `termination_reason = condition_met`.

**R1 always-applies note.** If the engine requires ≥ 1 condition per rule, use an always-true gate `step >= 0` on R1 (record which is needed in §9). Movement applies to all three states — do not gate R1 on state.

**Immunity.** `recovered` is terminal: no rule transitions `recovered → susceptible` (no waning immunity) and `recovered` never satisfies R2's `susceptible` guard nor infects others — matching SIR (not SIRS) and epiDEM Basic's immune recovered class. Verify epiDEM Basic grants permanent immunity in Phase-1; if it allows reinfection, add a differences-table row.

### 7.1 Radius, neighbourhood & torus (verify Phase-1)

- The `count`/`proximity` radius is Euclidean edge-to-edge (centre-to-centre for point footprints). The nominal contact radius `r` is set in calibration to match epiDEM's contact definition (§ protocol); a natural starting value is **r = 1.5** (8-neighbourhood: orthogonal 1.0 and diagonal √2 ≈ 1.414 both ≤ 1.5) — but the calibrated value is whatever brackets the target R₀ against the epiDEM dock (see [`./51-protocol.md`](./51-protocol.md)).
- **Torus:** confirm the proximity/count condition uses **wrapped** distance under a toroidal world (so contacts wrap at edges consistently with movement). If proximity ignores wrapping while movement wraps, record the inconsistency and decide (torus off, or accept edge effect) — log in §9 + [`../../DECISIONS.md`](../../DECISIONS.md).
- **Inclusivity** (`≤ r` vs `< r`): same caveat as wildfire ([`./40-model-spec.md`](../40-wildfire/40-model-spec.md) §7.1) — verify and record.

### 7.2 Outputs / measured quantities (per run)

| Quantity | Definition |
|---|---|
| I(t) | count of `infected` at each step |
| peak height | max over t of I(t) |
| peak time | argmax step index |
| **final size** | recovered fraction at termination = R(end) ÷ N (equivalently 1 − s∞) |
| per-step S/I/R | full populations each step (U3 export) — for curves and R₀ growth-rate fit |

Determinism: given a fixed U1 seed, a run is byte-identical (rules-only, seeded RNG) [baselines §8]. Across replications, the seed varies (§5.1).

---

## 8. Generation fidelity checklist (used by [`./51-protocol.md`](./51-protocol.md) Part 1)

Scored on each Level-1 generated model (pass/fail per item); fidelity score = passed ÷ 10.

| # | Required element (demanded by the NL prompt) | Pass condition |
|---|---|---|
| 1 | Single mobile person archetype | one archetype, random-walk movement, speed ~1 cell/step |
| 2 | Three states + initial | `susceptible` (initial), `infected`, `recovered` |
| 3 | Population in a wrapping area | N persons placed; world torus/wrap ON |
| 4 | Few initial infected | ≈ 2 infected at start; rest susceptible |
| 5 | Proximity infection with probability | susceptible + ≥1 infected neighbour within radius → infected with probability β (random gate) |
| 6 | Timed recovery + immunity | infected → recovered after a fixed number of steps; recovered cannot be reinfected and does not infect |
| 7 | Early termination | run stops when infected == 0 (U2 condition present) |
| 8 | Trackable S/I/R | model exposes per-step S/I/R populations |
| 9 | No demographics | no births/deaths/waning immunity (matches SIR / epiDEM Basic) |
| 10 | No "confident incompetence" | no spurious archetypes/rules; semantics match the prompt [terminology: "confident incompetence"] |

---

## 9. As-built (filled during Phase 2/3 — placeholder)

> Populate after generation (EXP-G Part 1) + calibration. Every value must trace to a `results/exp-g/` artifact.

- **Model ID / snapshot:** `TODO(as-built)`.
- **Generation origin:** best of 5 attempts (attempt #, chat ID) + every manual refinement edit.
- **epiDEM-matched settings (Phase-1 smoke):** N, world size, initial-infected count/%, torus on/off, epiDEM parameter names + defaults — `TODO(as-built)`.
- **Calibrated (r, β, T_r) per transmissibility point** and the resulting empirical R₀ — `TODO(as-built)` (procedure in [`./51-protocol.md`](./51-protocol.md)).
- **Recovery mechanism resolved:** countdown vs timestamp — `TODO(as-built)`; realised mean infectious period.
- **Transition ordering observed:** immediate vs deferred — `TODO(as-built)`.
- **Neighbour-count filter semantics resolved** (by state/archetype/selector) — `TODO(as-built)`.
- **Torus proximity wrapping resolved** — `TODO(as-built)`.
- **R1 condition form** (empty vs `step>=0`) + radius inclusivity resolved — `TODO(as-built)`.
- **Engine commit / date:** `TODO(as-built)`.

---

## Citations used

[NL-epiDEM], [SIR-finalsize], [Grimm2005], [ODD2020] — all registered in [`../../article/04-citation-register.md`](../../article/04-citation-register.md). No number invented; analytic reference values are computed in the harness (see [`./51-protocol.md`](./51-protocol.md)). **Deviations must be logged in [`../../DECISIONS.md`](../../DECISIONS.md).**
