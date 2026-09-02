# EXP-G Protocol — Spatial SIR generality, analytic anchor & epiDEM docking

> **Purpose (one line).** Demonstrate IntelliSim's *generality* by generating a spatial SIR model from natural language, checking its final size against the analytic SIR final-size relation [SIR-finalsize], and docking its epidemic curves statistically against NetLogo epiDEM Basic [NL-epiDEM].
>
> **Requires engine upgrades:** U1 (per-run seed → replication variation), U2 (early termination on `infected == 0`), U3 (bulk step export). See [`../../engine/10-engine-upgrades-spec.md`](../../engine/10-engine-upgrades-spec.md).
>
> **Related:** model spec [`./50-model-spec.md`](./50-model-spec.md) · generation procedure [`../30-evacuation/31-generation-protocol.md`](../30-evacuation/31-generation-protocol.md) (EXP-A) · numbers [`../../article/03-baselines-and-benchmarks.md`](../../article/03-baselines-and-benchmarks.md) §7, §8, §9 · harness [`../../harness/20-harness-spec.md`](../../harness/20-harness-spec.md) · execution [`../../RUNBOOK.md`](../../RUNBOOK.md).
>
> All runs use the `none` (rule-based) strategy. Every campaign entity is prefixed `exp-g-`. **Deviations must be logged in [`../../DECISIONS.md`](../../DECISIONS.md).**

---

## 0. Overview & pass criteria (pre-registered)

Two parts:
- **Part 1 — Generation (EXP-A instance):** 5 fresh Level-1 NL→model attempts through the real UI; measure speed/validity/fidelity.
- **Part 2 — Sweep + validation:** 3 transmissibility points (R₀ ≈ 1.5 / 2 / 3), 30 replications/point; validate against the analytic final-size relation and dock against epiDEM Basic.

**Pre-registered criteria:**

- **A. Analytic final-size check (SOFT — reported with discussion, not a hard gate).** For each point, using the empirically estimated R₀ (§6), compute the well-mixed analytic final size `z` solving `z = 1 − e^(−R₀·z)` numerically [SIR-finalsize]. PASS iff **(a) direction:** the analytic `z` lies **within or above** the observed final-size 95% CI (spatial + finite-N are expected to *depress* final size, so analytic ≥ observed), **AND (b) magnitude:** `|z − mean(observed final size)| ≤ 0.15 absolute`, **AND (c) monotonicity:** observed final size strictly increases across the low→med→high points (P2). This is deliberately soft because well-mixed theory is an idealisation; discuss any breach rather than silently failing.
- **B. epiDEM docking (distributional).** For each point, on the 30-vs-30 **final-size** distributions: two-sample **KS** (α = 0.05, fail-to-reject) **AND TOST equivalence** with margin **±0.05 absolute** on the fraction [baselines §8, D14]. Plus **peak height** and **peak time**: 95% CIs overlap between tools. Apply Benjamini–Hochberg across the EXP-G test family [baselines §8].

Analytic reference anchors (from [baselines §7]; recomputed exactly in the harness): R₀ = 1.5 → z ≈ 0.583; R₀ = 2.0 → z ≈ 0.797; R₀ = 3.0 → z ≈ 0.941.

Missing/again-to-verify numbers are `TODO(baselines):`; unregistered sources `TODO-VERIFY:`. No number here is invented.

---

## Part 1 — Level-1 generation (EXP-A instance)

Follow the **procedure, timing method, and metric definitions verbatim** from the evacuation generation protocol [`../30-evacuation/31-generation-protocol.md`](../30-evacuation/31-generation-protocol.md): 5 fresh attempts from clean chats, Playwright browser automation drives the real UI, per-stage timestamps + screenshots, structural-validity check, tokens/$ from the built-in accounting, comparison to the literature comparators [baselines §9] ([EpidemIQs2025] — itself an NL→epidemic-model pipeline, [Modelica2025], [Fachada2025], [MDD-ABM2020]). Only the **scenario-specific prompt and fidelity checklist** are given here.

### 1.1 Verbatim NL prompt (paste exactly, fresh chat, per attempt)

```
Create an agent-based model of a contagious disease spreading through a
population of people who move around an area.

There are 200 people in a 50 x 50 grid area, and the area wraps around at
the edges (a person who walks off one side reappears on the opposite
side). Every step, each person takes one step in a random direction.

Each person is either susceptible, infected, or recovered. At the start,
just 2 people are infected and everyone else is susceptible. When a
susceptible person is near at least one infected person (within a short
distance), they become infected with a fixed probability each step. An
infected person recovers after a fixed number of steps, and once
recovered they are immune - they cannot be infected again and cannot
infect anyone else.

The simulation should stop automatically when there are no infected
people left. I want to track how many people are susceptible, infected
and recovered at every step.
```

- Keep the prompt fixed across all 5 attempts; log any clarifying replies as dialogue iterations (per the EXP-A procedure).
- The concrete N/size/initial-infected make the model runnable; Part 2 calibration re-tunes r, β, T_r (and, if Phase-1 smoke dictates, N/size/initial-infected to match epiDEM) programmatically — Part 1 evaluates the generated *structure*.

### 1.2 Fidelity checklist

Use the 10-item checklist in [`./50-model-spec.md`](./50-model-spec.md) §8 (score = passed ÷ 10). Report per attempt with structural-validity pass rate, wall-clock/stage, dialogue iterations, tokens/$ (same table shape as evacuation EXP-A).

### 1.3 Reference-model freeze

Best attempt + minimal logged refinement → frozen EXP-G reference model; as-built into [`./50-model-spec.md`](./50-model-spec.md) §9; JSON snapshot to `results/exp-g/reference-model/`.

---

## Part 2 — Transmissibility sweep + validation

### 2.1 epiDEM Basic baseline & parameter matching (Phase-1 smoke first)

- **Model:** NetLogo Models Library → *epiDEM Basic* (Yang & Wilensky 2011) [NL-epiDEM], NetLogo 6.x [NetLogo]. Confirm exact model name/year and run a smoke pass via BehaviorSpace headless; store under `results/_smoke/` ([`../../RUNBOOK.md`](../../RUNBOOK.md) Phase-1).
- **Record epiDEM's defaults and semantics** (`TODO-VERIFY:` at authoring, resolved in smoke): population size, initial-infected count or %, world dimensions + **wrap on/off**, contact/infection definition (per-encounter "infection-chance"), recovery mechanism (average-recovery-time / duration), whether recovered are permanently immune, whether demographics (births/deaths) are off in Basic. These pin the IntelliSim matched settings ([`./50-model-spec.md`](./50-model-spec.md) §2, §5) and the mapping table (§4).

### 2.2 Choosing the 3 transmissibility points (calibration)

Bracket **R₀ ≈ 1.5 (low) / 2.0 (med) / 3.0 (high)** by tuning the IntelliSim disease parameters. **Pre-registered procedure:** fix the contact radius `r` at the epiDEM-matched value (§4; nominal `r = 1.5` = 8-neighbourhood, [`./50-model-spec.md`](./50-model-spec.md) §7.1) and **sweep the per-step hazard β** to hit each target R₀, using the R₀ measurement below to map β → R₀. (If β alone cannot reach R₀ ≈ 3 at the matched density, co-vary `r`; log the choice.)

### 2.3 Empirical R₀ estimation — BOTH methods, secondary-infection counting PRIMARY

**Method 1 (PRIMARY) — secondary-infection counting ("index tracing").** Measure the mean number of secondary infections produced by an index case in a fully-susceptible population.
- Calibration variant of the reference model: N persons all `susceptible` except **K = 10** `index` cases; add an enum property `role ∈ {index, normal}` (indexes = `index`, all others `normal`).
- Make secondaries **sterile** (non-transmitting) so only first-generation offspring are counted: change R2's infector clause to `count(neighbors within r where state == infected AND role == index) ≥ 1` — i.e. only index cases transmit. Secondaries (role `normal`) become infected but never infect. **Depends on property-filtered neighbour counting** — verify in Phase-1 ([`./50-model-spec.md`](./50-model-spec.md) §3.2); if only `state` filtering is supported, see fallback below.
- Run until all indexes recover (≈ `T_r` + margin steps). Empirical **R₀ = (total ever-infected − K) ÷ K**, averaged over ≥ 30 calibration reps (distinct U1 seeds). This directly realises the "mean secondary infections of the first index cases" definition.
- **Fallback if property-filtered counting is unavailable:** measure with a **single** index (K = 1) in a fully-susceptible field and count new infections during the first infectious window `[1, T_r]` (dominated by first-generation offspring); use Method 2 as the tie-breaker and **promote Method 2 to primary**, logging the switch in [`../../DECISIONS.md`](../../DECISIONS.md).

**Method 2 (CROSS-CHECK) — early exponential growth.** From the main-sweep runs, fit `ln I(t) ≈ ln I(0) + g·t` over the early exponential phase (while `S/N > ~0.9`); infer **R₀ = 1 + g·T_r** (discrete-SIR relation with mean infectious period `T_r` as the generation-interval proxy; state this caveat). Report per point.

**Reconciliation.** Use Method 1's value as the registered R₀ for the analytic check (A). Report Method 2 alongside; if the two disagree by more than an absolute 0.3 in R₀, investigate and log in [`../../DECISIONS.md`](../../DECISIONS.md). Record final (r, β, T_r) → R₀ per point in [`./50-model-spec.md`](./50-model-spec.md) §9.

### 2.4 Metrics per (tool, point) over 30 reps

| Metric | Definition | Aggregation |
|---|---|---|
| Final size | recovered fraction at termination = R(end)/N | **mean ± 95% CI** (t / BCa bootstrap [baselines §8]) |
| Peak height | max_t I(t) (as fraction of N) | mean ± 95% CI |
| Peak time | argmax_t I(t) (step) | mean ± 95% CI |
| I(t) curve | infected count per step | mean curve + spaghetti (figures) |

---

## 3. IntelliSim execution

1. From the frozen reference model, produce one `exp-g-<point>` simulation per transmissibility point with the calibrated (r, β, T_r), matched N/world/initial-infected, `Steps = 2000`, `termination = population(state==infected) == 0` (U2), strategy `none`.
2. **30 replications = 30 distinct U1 run-seeds** on that simulation ([`./50-model-spec.md`](./50-model-spec.md) §5.1 — the natural U1 use case; epidemic stochasticity comes from movement + infection gate).
3. `set_speed = 10 ms/step` headless; respect ≤ 4 concurrent runs (1 run/sim).
4. Export via U3; compute per-run metrics; write to `results/exp-g/intellisim/point-<lo|med|hi>/rep-<nn>.<csv|jsonl>` + `manifest.json` (sim IDs, seeds, engine commit, model snapshot, date).
5. **Determinism gate** before the batch: same U1 seed twice → byte-identical series [baselines §8].

---

## 4. epiDEM ↔ IntelliSim parameter mapping (finalise in Phase-1 smoke)

| epiDEM Basic control | IntelliSim parameter | Mapping approach |
|---|---|---|
| infection-chance (per-encounter %) | `β` (per-step hazard) + radius `r` | **not 1:1** — different transmission construction ([`./50-model-spec.md`](./50-model-spec.md) §3.2); calibrate both tools to the **same empirical R₀** per point |
| average-recovery-time / recovery mechanism | `T_r` (recovery countdown steps) | match mean infectious period |
| movement (wiggle/forward) | `move(random, speed 1)` | match mean displacement per step |
| number-of-people | `N` (= 200 nominal) | equal after Phase-1 match |
| initial infected (count or %) | 2 infected (or matched %) | equal after Phase-1 match |
| world size + wrap | ~50×50, torus ON | match epiDEM (verify wrap) |

Exact epiDEM control names are `TODO-VERIFY:` until the Phase-1 smoke; record resolved names + values in [`./50-model-spec.md`](./50-model-spec.md) §9 and here.

---

## 5. Analysis

1. **Curves.** Per tool per point: I(t) spaghetti (30 reps) + mean curve.
2. **Analytic check (A).** Per point, solve `z = 1 − e^(−R₀·z)` numerically (e.g. scipy `brentq` on `f(z) = 1 − e^(−R₀ z) − z`, `z ∈ (0,1)`) using Method-1 R₀; compare to observed final-size mean ± CI; evaluate direction + ±0.15 magnitude + monotonicity (§0.A). Discuss the spatial/finite-N depression [baselines §7].
3. **Docking (B).** Per point: KS + TOST(±0.05) on final size; CI overlap on peak height + peak time; BH-correct across the family. Report per-point verdicts.
4. All statistics in the Python harness (scipy) [D12]; every number traces to `results/exp-g/`.

---

## 6. Differences table (IntelliSim vs epiDEM Basic) — pre-declared, finalise in Phase 1

| Aspect | epiDEM Basic | IntelliSim | Expected effect / handling |
|---|---|---|---|
| Movement model | epiDEM wiggle/forward heading | grid random-direction, 1 cell/step | match mean displacement; residual difference is a declared row |
| Contact / transmission | per-encounter infection-chance (per-contact) | per-step hazard β given ≥1 infected in radius r (§3.2) | different construction; **calibrated to equal empirical R₀** — the dock is at equal R₀, not equal micro-parameter |
| Multi-neighbour infection | per-contact, scales with contacts | frequency-independent (β regardless of neighbour count) | declared; part of the transmission-construction difference |
| Demographics | none (Basic) | none | equivalent |
| Immunity | permanent (verify) | permanent (SIR, no waning) | match; row if epiDEM differs |
| World wrap | verify default | torus ON (matched) | row if epiDEM does not wrap |

Every finalised row appears in the results REPORT; any change to a pre-registered choice → [`../../DECISIONS.md`](../../DECISIONS.md).

---

## 7. Pilot first (mandatory)

Before the full batches, run a **3-rep pilot per point** (9 IntelliSim + 9 epiDEM runs) plus a small R₀-measurement pilot:
- confirm single-peak curves (P1) and burnout (infected → 0) well under the 2000-step cap;
- confirm final size rises low→med→high (P2 monotonicity);
- confirm the sterile-secondary R₀ config behaves (or trigger the fallback);
- measure per-run `t_run` to finalise the runtime estimate (§8);
- sanity-check the epiDEM mapping and reporters.
Only then launch the full sweep.

---

## 8. Runtime estimate (arithmetic)

**Run counts.** Main sweep: 3 points × 30 reps = **90 runs per tool** (180 total). R₀ calibration: for `C` candidate β-configs per point (expect `C ≈ 3–5`) × 3 points × 30 short reps ≈ **270–450 short calibration runs** (each ~`T_r`+margin steps). Pilot: 9 runs/tool.

**IntelliSim wall-clock.** Small model (N = 200, ~50×50). A run is `S` steps until burnout (S ≤ 2000 cap; typically a few hundred). At `set_speed = 10 ms/step`, step-delay floor `S × 10 ms` (400 steps → 4 s) + light per-step compute (200 agents) — pilot measures `t_run` (expect ~2–6 s). With ≤ 4 concurrent:

```
main sweep ≈ ceil(90/4) × t_run = 23 waves × t_run
  t_run ≈ 4 s → ~1.5 min ;  t_run ≈ 6 s → ~2.3 min
calibration (short runs, ~40 steps → ~0.4 s each) ≈ ceil(450/4) × ~1 s = 113 waves × ~1 s ≈ ~2 min
```

So the entire IntelliSim side of EXP-G is on the order of **a few minutes to ~15 min** including calibration — far cheaper than EXP-F. epiDEM BehaviorSpace headless: 90 short runs in < 2 min. The pilot's measured `t_run` replaces the illustrative plug-ins.

---

## 9. Outputs

```
results/exp-g/
  reference-model/           frozen model JSON + generation log (Part 1)
  intellisim/point-<lo|med|hi>/  rep-<nn>.{csv|jsonl} + manifest.json
  netlogo/                   epiDEM BehaviorSpace XML + table.csv + smoke notes
  analytic/                  final-size solver outputs (R₀ → z) + inputs
  calibration/               R₀-measurement raw (index-tracing + growth-rate fits)
  analysis/                  KS/TOST tables, CI overlaps, R₀ reconciliation
  figures/
    exp-g-It-spaghetti-<point>.*   I(t) spaghetti + mean, per tool per point
    exp-g-finalsize-vs-R0.*        observed final size (both tools) + analytic curve z(R₀)
  REPORT.md                  verdicts vs §0.A/§0.B + differences + deviations
```

Raw data for every reported number preserved under `results/exp-g/**` with `manifest.json` ([`../../RUNBOOK.md`](../../RUNBOOK.md) §3). **Deviations must be logged in [`../../DECISIONS.md`](../../DECISIONS.md).**

---

## Citations used

[NL-epiDEM], [SIR-finalsize], [NetLogo], [Grimm2005], [EpidemIQs2025], [Modelica2025], [Fachada2025], [MDD-ABM2020] — all registered in [`../../article/04-citation-register.md`](../../article/04-citation-register.md); statistics/pre-registration per [D12], [D14] and [baselines §8].
