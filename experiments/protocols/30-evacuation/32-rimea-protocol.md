# EXP-B — RiMEA verification battery (protocol)

> **Purpose.** Component-verify the evacuation model against the internationally recognized RiMEA test cases [RiMEA]: core Tests 1, 5, 6, 7, 10 (must pass) and stretch Tests 4, 12, 13. Pass bands from baselines §2 restated below in both seconds and steps.

**Requires:** U1 (seed control), U2 (early termination), U3 (export), **U4 (sub-cell speed — critical: grid rounding alone would consume the ±5% tolerance)**, U5 (stretch tests only).
**Related:** geometry/agents/rules per [`30-model-spec.md`](30-model-spec.md) variants V1/V3–V6 (+V7–V9 stretch); statistics per baselines §8; execution mechanics RUNBOOK; harness [`../../harness/20-harness-spec.md`](../../harness/20-harness-spec.md).
**Deviations must be logged in `DECISIONS.md`.** ⚠ RiMEA edition: criteria quoted from v3.0.0 pages; Phase-4 audit confirms v4.1.x (register row [RiMEA] is FLAGGED).

---

## 0. Replication semantics (applies to all tests)

Model stochasticity is **initialization-only** (model-spec §4): replication = **per-rep generation seeds** (fresh placement/property sampling via the harness duplicate+regenerate mode), not run seeds. Deterministic tests (fixed manual placement, no sampling) are run 3× as an integrity check — all runs must be byte-identical; the measured value is a single number checked against its band. Determinism gate (same seed twice → identical export) precedes every battery.

## 1. Test 1 — speed in corridor (V1) — CORE

- **Setup:** model-spec V1 (2×40 m corridor; 1 agent at (1,3), manual; speed 1.0 cell/step = 1.333 m/s; removal at X ≥ 101 ⇒ 40.0 m travelled).
- **Reps/seeds:** deterministic → 3 integrity reps (gen seeds 1101–1103), identical required.
- **Measured:** `T = removal_step × 0.3 s`.
- **Pass (pre-registered):** 26 s ≤ T ≤ 34 s (87–113 steps) [RiMEA]. Expected 100 steps = 30.0 s. Additionally report U4 fidelity: |realized speed − 1.333 m/s| ≤ 5%.
- **Outputs:** `results/exp-b/test-1/`.

## 2. Test 5 — reaction times (V3) — CORE

- **Setup:** V3 (8×5.2 m room, 10 agents, `reaction_left` ~ uniform int [34,333] steps ≈ U(10,100) s).
- **Reps/seeds:** 30 gen seeds **1501–1530** (delays + placement resampled per rep ⇒ 300 agent-observations).
- **Measured:** per agent, first-movement step `k̂` (first step with nonzero displacement in the export) vs assigned countdown `k` (from generated properties, captured in the model/sim snapshot).
- **Pass (pre-registered):** (a) mechanism fidelity — `k̂ = k` for ≥ 99% of the 300 observations (allow 1-step tolerance for phase-order effects; report exact); (b) distribution — pooled assigned delays consistent with uniform on [10.2, 99.9] s: KS goodness-of-fit p > 0.05 and histogram reported. Note the 0.3 s time quantization and the [10.2, 99.9] s realization of U(10,100) explicitly in the report.
- **Outputs:** `results/exp-b/test-5/`.

## 3. Test 6 — rounding a corner (V4) — CORE

- **Setup:** V4 (L-corridor 2 m wide, 20 agents, two-stage waypoint routing).
- **Reps/seeds:** 30 gen seeds **1601–1630** (placement varies).
- **Measured:** per rep, from the U3 export: (a) wall-penetration events = any agent-step position inside any wall rectangle (geometric post-check in the harness); (b) completion = all 20 removed at leg-B end.
- **Pass (pre-registered):** **0 penetration events across all 30 reps** [RiMEA] and 30/30 complete. Report U5 config used; any collision-revert freezes (agent stationary > 10 consecutive steps mid-route) reported as observations.
- **Outputs:** `results/exp-b/test-6/`.

## 4. Test 7 — demographic speed distribution (V5) — CORE

- **Setup:** V5 (50 agents = 5 speed-class archetypes × 10; class speeds from RiMEA Table 1 — `TODO(baselines)` resolved in Phase 1 and recorded here + DECISIONS before running).
- **Reps/seeds:** 30 gen seeds **1701–1730** (placement varies; class counts fixed).
- **Measured:** per agent, realized free-flow speed = displacement over steps 2–51 ÷ 15 s (agents spaced; interactions absent by design — verify min pairwise distance ≥ 3 cells over the window, else drop the agent-observation and report count).
- **Pass (pre-registered):** (a) ≥ 95% of agent-observations within ±5% of their class speed [RiMEA tolerance]; (b) realized 5-class histogram matches assignment exactly (10/class among qualifying observations).
- **Outputs:** `results/exp-b/test-7/`.

## 5. Test 10 — assigned exits (V6) — CORE

- **Setup:** V6 (23 agents: 12 → Exit A, 11 → Exit B; per-archetype targets and removal walls).
- **Reps/seeds:** 30 gen seeds **2001–2030**.
- **Measured:** per agent, removal side (last recorded position's wall) vs assignment.
- **Pass (pre-registered):** **100% correct assignment in every rep** (690/690 agent-observations) [RiMEA].
- **Outputs:** `results/exp-b/test-10/`.

## 6. Stretch tests (report whatever is achieved; failure ≠ campaign failure)

### Test 4 — specific flow / fundamental diagram (V9)
Setup per model-spec V9 (10-cell = 4.0 m opening; upstream holding area feeding the opening; assigned speed 1.10 m/s ≈ 0.825 cells/step; density varied by feeding-crowd size N ∈ {50, 150, 300}). Measurement rectangle: 4 m × 2 m immediately upstream of the opening; per step, density D = agents-in-rect ÷ 8 m²; specific flow Fs = crossings/s ÷ 4 m (crossing = first step past the opening plane), aggregated in D-bins of 0.25 P/m². 10 gen seeds per N (**401–430**). **Target (stretch):** binned Fs rises with D toward ≈1.2–1.48 P/(m·s) near ~2 P/m² [RiMEA]; report the measured curve vs the RiMEA reference points (baselines §2) with no hard pass bar — push-out collision physics is expected to distort the high-density branch (documented limitation; U5 config recorded).

### Test 12 — bottleneck congestion localization (V7)
150 agents, Room 1 → corridor → Room 2 → exit; 10 gen seeds (**1201–1210**). Metric: occupancy time series in two measurement zones (upstream of Room-1 door; upstream of Room-2 exit). **Pass (qualitative, per RiMEA "documentary"):** peak zone-1 occupancy ≫ peak zone-2 (report ratio; expect sustained queue only upstream).

### Test 13 — congestion before a "stair" (V8)
150 agents; stair-analog = low-speed zone (0.55 cells/step ≈ 0.73 m/s stair-speed class [SFPE]); 10 gen seeds (**1301–1310**). **Pass (qualitative):** two queues form (room exit, stair foot) and the stair-foot queue grows over time while inflow continues [RiMEA].

## 7. Statistical treatment & reporting

- Distributional criteria: CI-within-band rule as in EXP-C §6 where a mean is banded; proportion criteria (Tests 5/6/7/10) are exact counts reported with Wilson 95% intervals.
- Every test: per-rep table, verdict vs its pre-registered criterion, figures (T1 time vs band; T5 delay histogram + assigned-vs-realized scatter; T6 trajectory plot with walls; T7 realized-speed histogram by class; T10 outcome matrix; stretch curves).
- **Summary table template** (fills article Table T2):

| Test | Criterion | Result | Verdict |
|---|---|---|---|
| 1 | 26–34 s | `<TBD>` | `<TBD>` |
| 5 | mechanism ≥99% & uniform delays | `<TBD>` | `<TBD>` |
| 6 | 0 penetrations, 30/30 complete | `<TBD>` | `<TBD>` |
| 7 | ≥95% within ±5%; histogram exact | `<TBD>` | `<TBD>` |
| 10 | 100% assigned exits | `<TBD>` | `<TBD>` |
| 4 / 12 / 13 (stretch) | see §6 | `<TBD>` | `<TBD>` |

## 8. Scope statement (for the article's limitations)

Tests **2, 3, 8, 9, 11, 14, 15** are out of scope on this engine (3D stairs/multi-floor geometry, route-choice search) — declared openly per baselines §2; the core battery + SFPE (EXP-C) + docking (EXP-D) carry the adequacy claim.

## 9. Outputs

`results/exp-b/test-<n>/{raw/, figures/, REPORT.md}` + battery-level `results/exp-b/REPORT.md` (summary table above, U-config manifest, deviations).
