# EXP-C — SFPE hydraulic closed-form validation (protocol)

> **Purpose.** Validate the IntelliSim evacuation model against the SFPE hydraulic hand-calculation [SFPE] — an *analytic* benchmark requiring no third-party simulator, hence the campaign's strongest adequacy lever.

**Requires:** U1 (per-run seed), U2 (early termination), U3 (bulk export), U4 (sub-cell speed fidelity), U5 (collision robustness config) — see [`../../engine/10-engine-upgrades-spec.md`](../../engine/10-engine-upgrades-spec.md). Rules-only (`none` strategy); **no LLM calls, no LLM cost**.

**Related docs:** model definition [`30-model-spec.md`](30-model-spec.md) (V2 room variant — authoritative for geometry/agents/rules); all formulas and constants from [`../../article/03-baselines-and-benchmarks.md`](../../article/03-baselines-and-benchmarks.md) §1 (units), §3 (SFPE), §4 (speeds), §8 (statistics); execution mechanics [`../../RUNBOOK.md`](../../RUNBOOK.md); baseline for EXP-E reuse [`35-strategy-study-protocol.md`](35-strategy-study-protocol.md).

**Deviations must be logged in `DECISIONS.md`** ([`../../DECISIONS.md`](../../DECISIONS.md)).

---

## 1. Rationale

The SFPE hydraulic model [SFPE] predicts flow-limited egress from first principles: specific flow through a level door saturates at `Fs,max ≈ 1.3 P/(m·s)`, effective width `We = W − 2×0.15 m` (doorway boundary layers), calculated flow `Fc = Fs,max × We`, flow-limited drain time `t_flow ≈ N / Fc`. If the *generated* IntelliSim model reproduces these numbers, adequacy is anchored to published engineering constants — immune to the data-leakage critique (an LLM cannot "parrot" emergent queue physics into the rule engine; the engine produces the dynamics). Baselines §3 gives the canonical worked example (N=100, 1.0 m door → ≈110 s); §3 of this protocol recomputes the expectation for the door widths actually realizable on the grid.

## 2. Setup

The simulation under test is the **V2 room variant** frozen in [`30-model-spec.md`](30-model-spec.md) (single room ≈15×15 m, N=100 agents, one door, `remove_agent` at the exit, `CollisionMode: block`). This protocol does not redefine the model; it fixes the run configuration:

| Item | Value | Notes |
|---|---|---|
| Model / simulation | V2 room variant per `30-model-spec.md`, sim named `exp-C-room100` | Naming per RUNBOOK §3 |
| Units | 1 cell = 0.4 m; 1 step = 0.3 s; 1 cell/step = 1.333 m/s | Baselines §1 (D11) |
| N | **100** agents (exact) | |
| Assigned walking speed | 1.0 cell/step = 1.333 m/s (per model spec) | Within SFPE/Weidmann free-speed band, see criterion 3 |
| Strategy | `none` (rules-only) | Deterministic given seed |
| Door width | **Pre-registered in `30-model-spec.md`** — 3-cell gap (1.2 m) or 2-cell gap (0.8 m); see §3 | Grid quantization: 0.4 m cells make the canonical 1.0 m door (2.5 cells) unrealizable |
| Termination (U2) | `population == 0` → `termination_reason = condition_met`; evacuation time = final step | |
| Steps cap | **900** (1.2 m door) / **1600** (0.8 m door) | ≈3× the flow-limited expectation; free under U2 early-stop |
| Collision (U5) | `stuck_policy: best_effort`, `max_iterations` = value tuned in Phase 1 (U5 acceptance) — **fixed before the pilot** and identical for all reps; record in manifest | Changing it after the pilot = deviation → DECISIONS.md |
| Step delay | `set_speed` 10–25 ms (headless) | RUNBOOK §5 |
| Concurrency | Sequential runs on one sim (1 run/sim); optional: ≤4 parallel duplicate sims, manifest records which sim served each rep | Duplicates copy the INITIAL world, so placement identity holds |

**Door-width quantization note.** Walls are closed rectangles (line shapes never collide); the exit is a gap in the wall. Gap widths come in 0.4 m increments: 2 cells = 0.8 m, 3 cells = 1.2 m. The **primary door choice is pre-registered in `30-model-spec.md`** (3 cells = 1.2 m) and must not be changed to fit results; if a switch is ever forced (e.g., U5 cannot stabilize the narrow door), log it in `DECISIONS.md` and use the other pre-registered band from §3 — both bands below are computed *before* any run.

**Replication semantics (D16).** V2 is stochastic at **initialization only** (random placement; no `random` conditions) — under a fixed world, repeated runs are identical regardless of U1 run seed. Replication therefore uses **per-rep generation seeds** via the harness duplicate+regenerate mode (each rep = fresh placement); U1 run-seed replication applies only to models with run-time RNG (see `30-model-spec.md` §4, DECISIONS D16).

## 3. Recomputed SFPE expectations (both realizable doors)

Formulas from baselines §3: `We = W − 2×0.15 m`; `Fc = 1.3 P/(m·s) × We`; `t_flow ≈ N / Fc` with N = 100. Arithmetic shown in full; the canonical 1.0 m worked example (We 0.70 m, Fc ≈ 0.91 P/s, ≈110 s ≈ 367 steps) is kept for reference only — it is not realizable on this grid.

| Quantity | Door = 1.2 m (3 cells) | Door = 0.8 m (2 cells) |
|---|---|---|
| Effective width We = W − 0.30 m | 1.2 − 0.30 = **0.90 m** | 0.8 − 0.30 = **0.50 m** |
| Calculated flow Fc = 1.3 × We | 1.3 × 0.90 = **1.17 P/s** | 1.3 × 0.50 = **0.65 P/s** |
| Flow-limited time t_flow = 100 / Fc | 100 / 1.17 = **85.5 s** (≈ 285 steps) | 100 / 0.65 = **153.8 s** (≈ 513 steps) |
| ±15% pass band on t_flow | **72.6 – 98.3 s** (≈ 242 – 328 steps) | **130.8 – 176.9 s** (≈ 436 – 590 steps) |

Seconds are canonical; step equivalents (÷0.3 s) are informative. Note: the measured drain window spans N−1 = 99 inter-removal intervals, so its strict expectation is 99/Fc (84.6 s / 152.3 s) — within 1% of N/Fc; we pre-register the band on **N/Fc** for consistency with the baselines §3 method and note the <1% definitional slack is far inside ±15%.

## 4. Time accounting and metric definitions

Decomposition: `t_total = t_pre + t_walk(first agent) + t_drain`, with **pre-movement time t_pre = 0** in this configuration (all agents move from step 1; no reaction delays in V2).

All metrics computed from the U3 export (`GET /simulations/:id/steps/export?format=csv`) per rep. Let `R(t)` = cumulative removals at step `t` = the `agents_removed` statistics counter on the environment row of step `t` (cross-check: `N − count(agent rows at step t)`; any mismatch fails the rep's integrity check). Let `t(k)` = 0.3 s × (first step where `R ≥ k`) — the removal time of the k-th agent.

| Metric | Definition (exact) | Compared against |
|---|---|---|
| **T_first** | `t(1)` — walk time of the first agent to exit | Reported only (placement-dependent; ≈ nearest-agent distance ÷ 1.333 m/s) |
| **T_total** | `t(100)` — total egress time (= U2 final step × 0.3 s; assert equal) | Secondary check vs `T_first + 100/Fc` |
| **T_drain** | `T_total − T_first` — queue-drain (flow-limited) component | **Primary criterion 1**: band in §3 |
| **F̂c** (steady flow) | `60 / (t(80) − t(20))` P/s — the central 60% of removals (21st…80th), which under steady flow is the central ≈60% of the drain window; robust to start-up and tail | — |
| **F̂s** (specific flow) | `F̂c / We` P/(m·s) | **Criterion 2** |
| **v̂_free** (free speed) | Over steps 2–11: for every agent whose nearest-neighbor distance is ≥ 3 cells (1.2 m) at every step of the window, speed = Σ per-step Euclidean displacement (cells) × 0.4 m ÷ (10 × 0.3 s). Report the mean over qualifying agents; require ≥5 qualifying agents, else extend the window to steps 2–21 (log). Initial density ≈ 100/231 m² ≈ 0.43 P/m² < 0.54 P/m² (interior 38×38 cells = 15.2×15.2 m per model spec), i.e. the SFPE unimpeded regime, so the early phase is a valid free-speed probe | **Criterion 3** |
| Integrity checks | `R(t)` monotone non-decreasing; `termination_reason = condition_met`; no agent inside a wall at final step (U5 acceptance re-assert) | Rep validity |

**Censoring rule (pre-registered):** a rep ending with `termination_reason = max_steps` (room did not drain by the cap) is a *censored* rep — its T values are lower bounds, excluded from means but counted. **If >2 of 30 reps are censored, criterion 1 is recorded FAIL** (do not silently raise the cap or retune U5; investigate, log in `DECISIONS.md`).

## 5. Procedure

0. **Preconditions.** U1–U5 merged and E2E-verified; V2 model frozen (model JSON snapshot saved); determinism gate per baselines §8: same generation seed twice → byte-identical exports (hash compare). Stack + auth per RUNBOOK §1–2.
1. **Pilot — 3 reps** (generation seeds **11, 12, 13**; duplicate+regenerate per §2 replication semantics). Inspect: full drain (`condition_met`), R(t) monotone, no wall penetration, v̂_free plausibly ≈1.33 m/s, T_drain within ~2× of the §3 band center. Any failure → fix root cause, log deviation, rerun pilot. **Do not start the main battery until the pilot is clean.**
2. **Main ensemble — 30 reps**, generation seeds **101–130** (pre-registered; JS-safe small integers). Each rep: duplicate the frozen sim → regenerate with the rep's generation seed (fresh placement; LLM-free deterministic generation asserted) → run → wait for `run.completed` (SSE/poll) → U3 export CSV + run-metadata JSON (effective seeds, final step, `termination_reason`, `active_duration_ms`) → store under `results/exp-c/raw/run-<seed>.{csv,json}`.
3. **Compute metrics** per §4 for every rep (harness, [`../../harness/20-harness-spec.md`](../../harness/20-harness-spec.md)); write per-rep table + aggregate stats to `results/exp-c/REPORT.md`.
4. **Manifest** (`results/exp-c/raw/manifest.json`, RUNBOOK §3): sim ID(s), model JSON snapshot, all seeds, engine commit, harness commit, U5 config, door width, steps cap, units convention, dates. No manifest → the result does not exist.
5. Update `STATUS.md`; commit raw data + report.

## 6. Pre-registered pass criteria

| # | Criterion | Band | Source |
|---|---|---|---|
| 1 | Mean **T_drain** within **±15%** of the recomputed hand-calc for the pre-registered door (§3): 72.6–98.3 s (1.2 m) or 130.8–176.9 s (0.8 m) | ±15% | [SFPE]; margin per D14. Baselines §3 states ±10–15%; this protocol fixes **15%** as the pass bound and additionally reports whether ±10% also holds |
| 2 | Mean steady specific flow **F̂s** within **1.0–1.4 P/(m·s)**; target band 1.2–1.3 reported against | 1.0–1.4 pass; 1.2–1.3 target | [SFPE]. Baselines §3 states the 1.2–1.3 steady-flow target; this protocol pre-registers the wider 1.0–1.4 as the pass bound and reports whether the 1.2–1.3 target band also holds |
| 3 | Mean free speed **v̂_free** within **1.19–1.34 m/s** | — | [SFPE] design value 1.19; [Weidmann1993] mean 1.34 |
| 4 (secondary) | Mean **T_total** within ±15% of `mean(T_first) + 100/Fc` | ±15% | Accounting check that walk time is the only extra term |

**Decision rule:** a criterion **passes iff the 95% CI of the mean lies entirely within its band** (CI-within-band rule). Point-inside/CI-straddling = "inconclusive — report as not passed" (no goalpost moves; a deviation row may propose follow-up work).

## 7. Statistical treatment

- n = 30 (t-based 95% CI, df = 29); per baselines §8 use bootstrap BCa instead if the distribution is visibly skewed (report which was used).
- Report for each metric: mean, SD, 95% CI, min/max, and the **full per-rep table** in `REPORT.md`; histogram of T_drain and of per-rep F̂s in `results/exp-c/figures/`.
- Figures: (a) 30 overlaid cumulative-egress curves R(t) + ensemble mean; (b) T_drain histogram with the §3 band shaded; (c) F̂s per rep vs the 1.0–1.4 and 1.2–1.3 bands; (d) v̂_free distribution vs 1.19–1.34 band.
- Determinism evidence (seed-101-twice hash match) recorded in `REPORT.md`.
- Rules-only runs are deterministic given seed, so the 30-rep spread is *initial-placement variation only* (per-rep generation seeds, §2 replication semantics) — state this in the report (it is a feature: [Larooij2025] nondeterminism armor).

## 8. Sensitivity annex — N-scaling (OPTIONAL, stretch)

Flow-limited egress should scale ≈ `N / Fc`. Vary **N ∈ {50, 100, 150}** (three sims generated from the same model with only initialization count changed; log any other diffs), **10 reps each** for N=50 and N=150 (run seeds 501–510 / 511–520; N=100 reuses §5). Expected T_drain (door 1.2 m): 50/1.17 = 42.7 s; 100/1.17 = 85.5 s; 150/1.17 = 128.2 s (door 0.8 m: 76.9 / 153.8 / 230.8 s — raise the steps cap to 1600 for N=150). **Stretch criterion:** linear regression of mean T_drain on N has R² ≥ 0.98 and slope within ±15% of 1/Fc. Outcome reported either way; classified stretch — failure does not affect §6.

## 9. Outputs

```
results/exp-c/raw/manifest.json               (mandatory; see §5.4)
results/exp-c/raw/run-<seed>.csv|.json        (U3 export + run metadata, every rep incl. pilot)
results/exp-c/figures/*.png
results/exp-c/REPORT.md                       (protocol ref, deviations, per-rep table, verdicts vs §6)
results/exp-c/sensitivity/…                   (annex, if run)
```

The 30-rep `none` ensemble is reused as the EXP-E behavioral baseline ([`35-strategy-study-protocol.md`](35-strategy-study-protocol.md)). **Never delete** any campaign sims/models — absolute retention per RUNBOOK §3 / D20; all created entities registered in `results/ARTIFACTS.md`.

## 10. Deviations

Any departure from §2–§8 (door switch, U5 retune, censoring-rule trigger, band edits) → dated row in [`../../DECISIONS.md`](../../DECISIONS.md) *before* continuing, plus a 🔶 status in `STATUS.md`.
