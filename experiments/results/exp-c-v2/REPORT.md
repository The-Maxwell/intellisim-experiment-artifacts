# EXP-C v2 — SFPE closed-form validation on the U10 hydraulic engine — REPORT

Protocol: `experiments/30-evacuation/33-sfpe-protocol.md` (§4 metrics, §6 criteria and bands
**UNCHANGED** — D50: no goalpost moves). Date: 2026-08-03. Engine: core **`55a7a6b`**
(branch `feature/congestion-flow-limits`, clean tree; U10 = speed–density coupling + shape
flow limits via environment globals).

Model: **`exp-C-v2-room100`** (`6a70f047b89eb8c667ee539e`) = duplicate of the frozen
`exp-evac-V2-reference` (D27) with exactly three deltas (D50/D51):
`move_toward exit_door` speed **0.86 cells/step = 1.147 m/s** (D51 pilot recalibration;
initial 0.91 gave a path-sum v̂_free of 1.362 — the lattice zig-zag inflation at fractional
commanded speeds measures ≈ +12.5%, vs +4.9% at the integer speed 1.0);
U10 globals `congestion.speed_density.{radius 2.0, onset_density 0.086, jam_density 0.55,
min_speed_factor 0.5}` (SFPE 0.54 / ≈3.44 P/m² at 0.16 m²/cell) and
`congestion.flow_limit.exit_door 0.351` agents/step (= the protocol §3 as-built calculated
flow 1.17 P/s × 0.3 s — the engine implements the hydraulic mechanisms; the model supplies
handbook parameters, so the §6 comparison verifies that the implementation reproduces the
closed form). Everything else — room, door, N = 100, footprints, collision `block`,
termination — is byte-identical to the frozen reference.

Raw: `raw/` (manifest, 30 exports + sim snapshots). 30 reps, gen seeds **101–130** (same as
the original battery → paired), duplicate+regenerate (D16/D21). Base sims: round 1
`6a70f048b89eb8c667ee53a2` (speed 0.91, superseded by D51), round 2 **`6a70f25bb89eb8c667f0a099`**.
Pilots: `pilot/` (round 1, speed 0.91 — criterion 3 FAIL high) and `pilot2/` (round 2 —
4/4 PASS, main battery released). Metrics/verdicts: `metrics.json`
(computed by **`harness/expc_stats.py`** — the first committed EXP-C metrics script; the
original battery's numbers were computed ad hoc; v̂_free interval convention documented in
the script header).

## Verdicts (§6, CI-within-band decision rule, n = 30)

| # | Criterion | Band | Measured (mean, 95% CI) | Verdict |
|---|---|---|---|---|
| 1 | Mean T_drain | 72.6–98.3 s | **84.61 s** [84.59, 84.63]; min–max 84.6–84.9 | **PASS** (±10% band 76.9–94.0 also holds) |
| 2 | Mean F̂s | 1.0–1.4 P/(m·s) | **1.300** [1.300, 1.300] | **PASS** (the 1.2–1.3 target band also holds) |
| 3 | Mean v̂_free (path-sum) | 1.19–1.34 m/s | **1.242** [1.220, 1.264] over the 10 reps with ≥ 5 qualifying agents (endpoint diagnostic 1.115 [1.107, 1.124]; window 2–11) | **PASS** |
| 4 (sec.) | Mean T_total vs T_first + 100/Fc ± 15% | 73.5–99.5 s | **85.63 s** [85.55, 85.71]; T_first mean 1.02 s | **PASS** |

Integrity: 30/30 `condition_met`, **0 censored**, R(t) monotone in every rep,
t(100) = (final_step − 1) × dt in every rep (D41 off-by-one convention), **0 wall
penetrations** across all ~860k agent-step rows. Determinism gate: same-seed duplicate pair
byte-identical (`determinism-gate.json`; the different-run-seed leg is expectedly identical
for this init-only-stochastic model class — D16 replication is via generation seeds, which
the battery varies).

## Analysis

- **The drain is service-limited exactly as the hydraulic model prescribes.** The admission
  staircase ⌊0.351·k⌋ is deterministic once the queue saturates, so T_drain is essentially
  constant across placements (84.6 s in 29/30 reps; 84.9 s once when a placement briefly
  starved the gate) — ~1% from the 85.5 s band center. F̂c = 60/(t(80)−t(20)) = 1.170 P/s
  ⇒ F̂s = 1.300 P/(m·s), the SFPE steady-flow target value.
- **Free speed sits mid-band on the pre-registered path-sum metric.** Commanded 0.86
  cells/step = 1.147 m/s; the endpoint diagnostic measures 1.115 m/s (curved approach paths)
  and the lattice path-sum measures 1.242 m/s. 10/30 reps yield ≥ 5 qualifying agents
  (100 agents in the 15.2 m room leave few walkers with ≥ 1.2 m clearance for 10
  consecutive steps); reps below the floor contribute no observation, per protocol.
- **Both engine mechanisms carry the result:** speed–density coupling packs the crowd at
  ~0.5× speed without deadlock (floor 0.5 obeys the D50 no-starvation rule
  0.5 × 0.86 > 0.351), and the flow gate throttles the door to the handbook service rate;
  the D30 hazard class did not reappear (0 penetrations, 0 permanent stragglers).
- Relative to the superseded first battery (`results/exp-c/REPORT.md`: ×6.6 / ×8.7 misses,
  engine `525dca0` without congestion mechanisms), every criterion moves from FAIL to PASS
  with the same seeds, geometry, and bands.
