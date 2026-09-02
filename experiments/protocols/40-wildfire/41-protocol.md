# EXP-F Protocol — Wildfire percolation generality & NetLogo Fire docking

> **Purpose (one line).** Demonstrate IntelliSim's *generality* by generating a forest-fire percolation model from natural language and docking its density-sweep behaviour statistically against the canonical NetLogo Fire model [NL-Fire], locating the same phase transition near p_c ≈ 0.59 [Percolation].
>
> **Requires engine upgrades:** U1 (per-run/placement seed control), U2 (early termination on `burning == 0`), U3 (bulk step export). See [`../../engine/10-engine-upgrades-spec.md`](../../engine/10-engine-upgrades-spec.md).
>
> **Related:** model spec [`./40-model-spec.md`](./40-model-spec.md) · generation procedure [`../30-evacuation/31-generation-protocol.md`](../30-evacuation/31-generation-protocol.md) (EXP-A) · numbers [`../../article/03-baselines-and-benchmarks.md`](../../article/03-baselines-and-benchmarks.md) §6, §8, §9 · statistics §8 · harness [`../../harness/20-harness-spec.md`](../../harness/20-harness-spec.md) · execution [`../../RUNBOOK.md`](../../RUNBOOK.md).
>
> All runs use the `none` (rule-based) strategy. Every campaign entity is prefixed `exp-f-`. **Deviations must be logged in [`../../DECISIONS.md`](../../DECISIONS.md).**

---

## 0. Overview & pass criteria (pre-registered)

Two parts:
- **Part 1 — Generation (EXP-A instance):** 5 fresh Level-1 NL→model attempts through the real UI; measure speed/validity/fidelity.
- **Part 2 — Sweep + docking:** 17-point density sweep, 30 replications/point, run identically in IntelliSim and NetLogo Fire; compare percolation transition and burned-fraction curves.

**Pre-registered PASS criteria for the docking claim (Part 2):**

1. **Transition-midpoint agreement:** `|p_mid(IntelliSim) − p_mid(NetLogo)| ≤ 0.02`, where `p_mid` = the density at which percolation probability = 0.5, estimated per tool by logistic fit (primary) or linear interpolation (fallback) — see §5.
2. **Distributional docking of burned fraction:** across the 17 sweep points, the **KS non-rejection rate ≥ 80%** (i.e. ≥ 14 of 17 points fail to reject the two-sample KS null at α = 0.05 **after Benjamini–Hochberg correction** within the EXP-F family) [baselines §8].

**Secondary (report, not gating):**
- Both tools locate the transition within a narrow band around the theoretical p_c ≈ 0.5927 [Percolation]; absolute proximity to p_c is *not* required (finite-size effects shift the L = 101 crossing — see §7 caveat), only tool-vs-tool agreement (criterion 1) is.
- TOST equivalence on per-point burned-fraction means with margin **±0.05 absolute** on the fraction [baselines §8, D14] — reported per point; a supporting equivalence line, not a gate.

Missing/again-to-verify numbers are marked `TODO(baselines):`; unregistered sources `TODO-VERIFY:`. No number here is invented.

---

## Part 1 — Level-1 generation (EXP-A instance)

Follow the **procedure, timing method, and metric definitions verbatim** from the evacuation generation protocol [`../30-evacuation/31-generation-protocol.md`](../30-evacuation/31-generation-protocol.md): 5 fresh attempts from clean chats, Playwright browser automation drives the real UI (new chat → paste NL prompt → generate model → build simulation), per-stage timestamps + screenshots, structural-validity check, token/$ from the built-in accounting, comparison against the literature comparators in [baselines §9] ([EpidemIQs2025], [Modelica2025], [Fachada2025], [MDD-ABM2020]). Only the **scenario-specific prompt and fidelity checklist** are given here.

### 1.1 Verbatim NL prompt (paste exactly, fresh chat, per attempt)

```
Create an agent-based model of a forest fire on a square grid.

The forest is a 101 x 101 grid of cells. Each cell may contain a tree.
About 60% of the cells contain a tree (this density is a parameter I will
vary later). Trees do not move.

At the very start, every tree along the left edge of the forest catches
fire. Fire then spreads from a burning tree to the unburned trees
immediately next to it - the four trees directly up, down, left and right
(not diagonally). A tree that is on fire burns for one step and then
becomes burned-out (ash); a burned-out tree cannot catch fire again and
cannot spread fire.

The simulation should stop automatically when there are no burning trees
left. I want to be able to read off, at the end, the fraction of trees
that burned and whether the fire reached the right edge of the forest.
```

- Keep the prompt fixed across all 5 attempts (fidelity is a property of the metasystem, not of prompt tuning). Minor clarifying replies are allowed and **must be logged** per the EXP-A procedure (each reply counts as a dialogue iteration).
- The concrete 60% yields a runnable model; Part 2 reconfigures the tree count per density point programmatically (§4.1) — the generated *structure* is what Part 1 evaluates.

### 1.2 Fidelity checklist

Use the 10-item checklist in [`./40-model-spec.md`](./40-model-spec.md) §8 (fidelity score = passed ÷ 10). Record per attempt; report mean ± range over the 5 attempts alongside structural-validity pass rate, wall-clock per stage, dialogue-iteration count, and tokens/$ (same table shape as the evacuation EXP-A results).

### 1.3 Reference-model freeze

Pick the best attempt, apply **minimal** manual refinement (log every edit), and freeze it as the EXP-F reference model. Its as-built details fill [`./40-model-spec.md`](./40-model-spec.md) §9; the model JSON snapshot goes to `results/exp-f/reference-model/`.

---

## Part 2 — Density sweep + NetLogo docking

### 2.1 The sweep (exact 17-point density list — pre-registered)

```
p ∈ { 0.40, 0.45, 0.50,
      0.55, 0.56, 0.57, 0.58, 0.59, 0.60, 0.61, 0.62, 0.63, 0.64, 0.65,
      0.70, 0.75, 0.80 }
```

17 points: coarse step 0.05 over 0.40–0.55 and 0.65–0.80, refined to step 0.01 across the transition band 0.55–0.65 (realises [baselines §6]'s "refine 0.55–0.65 with step 0.01"). **30 replications per point per tool.**

### 2.2 Metrics per (tool, p)

| Metric | Definition | Aggregation over 30 reps |
|---|---|---|
| Burned fraction | burned trees ÷ N_trees (per run) | **mean ± 95% CI** (t-based; bootstrap BCa if n<30/skewed [baselines §8]) |
| Percolation probability | fraction of reps whose fire reached the right edge (x = 100) | proportion + Wilson 95% CI |
| Duration | final step at U2 termination | mean ± 95% CI (diagnostic only) |

---

## 3. NetLogo Fire baseline (docking reference)

- **Model:** NetLogo Models Library → *Fire* (Wilensky 1997) [NL-Fire], run under NetLogo 6.x [NetLogo]. Confirm availability + record exact library citation string during Phase-1 smoke (`results/_smoke/`, per [`../../RUNBOOK.md`](../../RUNBOOK.md) Phase-1).
- **World match:** set the NetLogo world to **101 × 101** (e.g. `min-pxcor −50 … max-pxcor 50`, same y) to match IntelliSim, deviating from the shipped 251 × 251 default. Verify the density slider is a **percentage of patches that are trees**; map sweep p → slider value = 100·p (e.g. p = 0.59 → density 59). Record the exact slider name/semantics in the differences table.
- **Semantics to confirm (Phase-1 smoke), record in as-built/differences:** fire ignites the **entire left column** of trees at setup; spreads to **4 neighbours**; a burning patch burns **one tick** then becomes ember/burned; the model's built-in "percent burned" monitor = burned ÷ initial trees.
- **BehaviorSpace headless.** Define an experiment `exp-f-fire` that varies `density` over `{40 45 50 55 56 57 58 59 60 61 62 63 64 65 70 75 80}`, **30 repetitions**, with table output. Metrics to report each run: final "percent burned" (→ burned fraction) and a right-edge-reached reporter (add a small reporter: `any? patches with [pxcor = max-pxcor and (pcolor = red or shade-of? pcolor red or burned?)]` — finalise the exact reporter against the model's variable names during smoke; record it). Run headless:

```
netlogo-headless.bat --model Fire.nlogo --experiment exp-f-fire --table results/exp-f/netlogo/table.csv
```

Store the BehaviorSpace XML and raw table under `results/exp-f/netlogo/`. `TODO-VERIFY:` exact reporter for right-edge reach and the model's burned-patch predicate (set during Phase-1 smoke; log in DECISIONS.md).

---

## 4. IntelliSim execution

### 4.1 Per-density configuration

From the frozen reference model (Part 1), the harness produces one runnable configuration per density point:

1. Duplicate the reference model (or edit the placement) so the tree count = `round(p · 10 201)` (worked values in [`./40-model-spec.md`](./40-model-spec.md) §5).
2. Create an `exp-f-p<val>` simulation from it, `Steps = 400`, `termination = population(state==burning) == 0` (U2), strategy `none`.
3. For 30 replications, use the pre-registered placement-variation mechanism ([`./40-model-spec.md`](./40-model-spec.md) §5.1): **[primary]** engine uniform placement with a distinct placement seed per replication; **[fallback]** harness-generated manual placement (distinct cells, harness RNG per rep). U1's per-run seed alone would keep placement fixed → identical trajectories, so it is **not** the variation source for wildfire (record the resolved mechanism per §5.1 verification).
4. Run headless with `set_speed` at **10 ms/step** (headless-appropriate per [`../../RUNBOOK.md`](../../RUNBOOK.md) §5), honouring the engine cap of ≤ 4 concurrent runs (1 run/sim).
5. Export every run via U3 (`GET /simulations/:id/steps/export`), compute burned fraction + right-edge reach, write to `results/exp-f/intellisim/p-<val>/rep-<nn>.<csv|jsonl>` + `manifest.json` (sim IDs, seeds, engine commit, model snapshot, date — no manifest ⇒ result does not exist, per [`../../RUNBOOK.md`](../../RUNBOOK.md) §3).

### 4.2 Determinism gate (before the full batch)

Per [baselines §8]: re-run one fixed placement twice → byte-identical step series (rules-only). This confirms spread determinism before spending the ensemble budget.

---

## 5. Analysis

1. **Curves.** For each tool, plot (a) percolation probability vs p and (b) mean burned fraction ± 95% CI vs p (17 points).
2. **Transition midpoint p_mid.** Per tool, fit a logistic `P(p) = 1 / (1 + exp(−a·(p − p_mid)))` to the 17 (p, percolation-probability) points by nonlinear least squares; `p_mid` is the inflection. **Fallback** (if the fit is ill-conditioned): linear interpolation between the two adjacent sweep points that bracket P = 0.5. Report `p_mid` ± SE (bootstrap over reps) per tool. Pre-register logistic-primary, linear-fallback.
3. **Criterion 1:** compute `|p_mid(IntelliSim) − p_mid(NetLogo)|`; PASS iff ≤ 0.02.
4. **Criterion 2:** at each of the 17 points, two-sample KS on the 30-vs-30 burned-fraction distributions (α = 0.05); apply Benjamini–Hochberg across the 17 p-values; PASS iff ≥ 14/17 fail to reject. Report the max-divergence point.
5. **TOST (secondary):** per point, TOST on burned-fraction means, margin ±0.05 absolute [baselines §8]; report the pass count.
6. **Theoretical anchor (secondary):** overlay p_c ≈ 0.5927 [Percolation]; discuss finite-size shift honestly (§7).

Statistics implemented in the Python harness (scipy) [D12]; every figure/number traces to `results/exp-f/` raw files.

---

## 6. Differences table (IntelliSim vs NetLogo Fire) — pre-declared, finalise in Phase 1

| Aspect | NetLogo Fire | IntelliSim | Expected effect / handling |
|---|---|---|---|
| World size | default 251×251 | **101×101** (both configured to 101×101 for the dock) | shared finite-size effects; NetLogo reconfigured to match, so not a confound between tools |
| Neighbourhood | 4-neighbour (von Neumann) | radius 1.0 Euclidean ⇒ 4-neighbourhood ([`./40-model-spec.md`](./40-model-spec.md) §7.1) | equivalent by construction |
| Placement multiplicity | exactly 1 tree per patch | uniform placement may put >1 tree/cell (primary); manual fallback = 1/cell | measure occupancy; if it shifts p_mid, switch to manual fallback (logged) |
| Burn / tick semantics | burns 1 tick, 1 ring/tick | `T_burn` (default 1) + phase ordering per [`./40-model-spec.md`](./40-model-spec.md) §3.2 | affects **duration only**, not burned fraction / percolation |
| Ignition | entire left column at setup | R1 at step 0 on x=0 column | equivalent |
| Torus | off | off | equivalent |
| Spread stochasticity | deterministic | deterministic | equivalent |

Every finalised row must be reflected in the results REPORT and, if it changes a pre-registered choice, in [`../../DECISIONS.md`](../../DECISIONS.md).

---

## 7. Finite-size caveat (honest)

Percolation "spanning" (reaching the right edge) has a size-dependent crossing: at finite L = 101 the P = 0.5 point is shifted/rounded relative to the infinite-lattice p_c ≈ 0.5927 [Percolation]. **Both tools share this effect identically** (same world size, same connectivity), so criterion 1 (tool-vs-tool `p_mid` agreement ≤ 0.02) is robust to it; only the *secondary* absolute-proximity-to-p_c observation is affected. State this in the results write-up; do not treat any residual offset from 0.5927 as a docking failure.

---

## 8. Pilot first (mandatory)

Before the full 510-run batch per tool, run a **3-rep × 3-density pilot** at p ∈ {0.50, 0.59, 0.70} in both tools (9 runs/tool):
- confirm the completeness gate + determinism gate pass ([`./40-model-spec.md`](./40-model-spec.md) §3.2, §4.2);
- confirm burned fraction rises across 0.50→0.59→0.70 and percolation appears near 0.59;
- **measure per-run wall-clock `t_run`** to finalise the runtime estimate (§9);
- sanity-check the NetLogo reporters and the density→slider mapping.
Only then launch the full sweep.

---

## 9. Runtime estimate (arithmetic)

**Run counts.** 17 points × 30 reps = **510 runs per tool**; 1020 total (both tools), plus 9-run pilot per tool.

**IntelliSim wall-clock.** Each run is `S` steps (S ≤ 400 cap; typically ~100–200 near p_c — a 4-neighbour front crosses 101 columns in ≥ ~101 steps). At `set_speed = 10 ms/step`, the step-delay floor is `S × 10 ms` (e.g. 150 steps → 1.5 s), plus per-step engine compute over ~4 000–8 200 trees (proximity queries) — the pilot measures the combined per-run time `t_run`. With the engine cap of ≤ 4 concurrent runs (1 run/sim), effective parallelism `P ≤ 4`:

```
wall-clock(IntelliSim) ≈ ceil(510 / P) × t_run
  P = 4:  ceil(510/4) = 128 waves;  t_run ≈  8 s → ~17 min ;  t_run ≈ 15 s → ~32 min
  P = 1 (serial worst case):        510 runs;  t_run ≈  8 s → ~68 min ; ≈ 15 s → ~2.1 h
```

So the IntelliSim side is roughly **15–40 min** if per-step compute is spatial-indexed and `t_run` ≈ 8–15 s; the pilot's measured `t_run` replaces these illustrative plug-ins. **If the pilot shows per-step compute is prohibitive** (e.g. naive O(N²) neighbour scans → many seconds/step at ~6 000 agents), the pre-approved fallback is to reduce the world to **61×61** (3 721 cells) for both tools and re-baseline; log in [`../../DECISIONS.md`](../../DECISIONS.md).

**NetLogo wall-clock.** BehaviorSpace headless is native and multi-threaded; 510 short runs typically complete in a few minutes — measured in the Phase-1 smoke.

---

## 10. Outputs

```
results/exp-f/
  reference-model/          frozen model JSON + generation log (Part 1)
  intellisim/p-<val>/        rep-<nn>.{csv|jsonl} + manifest.json  (17 dirs)
  netlogo/                   BehaviorSpace XML + table.csv + smoke notes
  analysis/                  merged curves, p_mid fits, KS/TOST tables (.csv)
  figures/
    exp-f-scurve-overlay.*        percolation probability vs p, both tools + p_c line
    exp-f-burnedfraction-vs-p.*   mean ± 95% CI burned fraction vs p, both tools
  REPORT.md                  verdicts vs §0 criteria + differences table + deviations
```

Raw data for every reported number is preserved under `results/exp-f/**/raw` with a `manifest.json` ([`../../RUNBOOK.md`](../../RUNBOOK.md) §3). **Deviations must be logged in [`../../DECISIONS.md`](../../DECISIONS.md).**

---

## Citations used

[NL-Fire], [Percolation], [NetLogo], [Grimm2005], [EpidemIQs2025], [Modelica2025], [Fachada2025], [MDD-ABM2020] — all registered in [`../../article/04-citation-register.md`](../../article/04-citation-register.md); statistics/pre-registration per [D12], [D14] and [baselines §8].
