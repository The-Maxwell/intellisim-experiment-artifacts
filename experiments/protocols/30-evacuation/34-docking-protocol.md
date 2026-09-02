# EXP-D — Docking against a third-party NetLogo evacuation model + extension study (protocol)

> **Purpose.** Establish adequacy by *model docking/alignment* [Axtell1996]: reproduce an established third-party evacuation ABM in IntelliSim and show **distributional equivalence** (Wilensky–Rand replication level 2 [WilenskyRand2007]) on egress outcomes; then demonstrate metasystem-unique extensions beyond the baseline.

**Requires:** U1–U4 (U5 recommended if the target geometry produces dense doorway crowding); NetLogo 6.x headless + BehaviorSpace; harness NetLogo runner ([`../../harness/20-harness-spec.md`](../../harness/20-harness-spec.md)); confirmed docking target (Phase-1 item, RUNBOOK §4).

**Related docs:** statistics & margins [`../../article/03-baselines-and-benchmarks.md`](../../article/03-baselines-and-benchmarks.md) §8 and DECISIONS **D13/D14**; Level-1 generation mechanics [`31-generation-protocol.md`](31-generation-protocol.md); DecisionMenu reuse [`35-strategy-study-protocol.md`](35-strategy-study-protocol.md); units convention baselines §1 (D11).

**Deviations must be logged in `DECISIONS.md`** ([`../../DECISIONS.md`](../../DECISIONS.md)).

---

## 1. Baseline target and fallback chain (per D13)

| Priority | Target | Status gate |
|---|---|---|
| Primary | **NetLogo evacuation model, arXiv:1303.4695** [NL-Evac] | Phase-1 task: fetch the paper, locate runnable code, confirm behavior/outputs. `TODO-VERIFY: NL-Evac authors, code availability, exact model behavior` (register row is FLAGGED) |
| Fallback | A **CoMSES**-archived, ODD-documented room-evacuation model [CoMSES] | Pick during Phase 1/3 if primary code is unavailable; selection criteria: archived runnable NetLogo code + ODD + egress-time output + ≤ moderate rule complexity |
| Last resort | Vadere/JuPedSim published reference curves [Vadere] | Reference-curve comparison only (no code docking); downgrades EXP-D claims — log in DECISIONS.md |

The target decision is recorded as a `DECISIONS.md` row; a copy of the baseline model file(s) goes to `results/exp-d/baseline-model/` **before** any runs.

### 1.1 Target fact sheet (fill once the target is confirmed → `results/exp-d/baseline-model/FACTSHEET.md`)

This protocol is written target-agnostic; every `⟨…⟩` below is resolved by the fact sheet, and the filled sheet is the single source for §3–§4 parameters.

| Field | Value (to fill) |
|---|---|
| Name / authors / year / source key | ⟨…⟩ [NL-Evac] or [CoMSES] |
| Exact version / URL / license / local copy path | ⟨…⟩ |
| ODD description available? | ⟨y/n; where⟩ |
| Space: world size (patches), patch physical size (if declared), wrapping | ⟨…⟩ |
| Time: tick semantics; declared tick↔seconds mapping (if any) | ⟨…⟩ |
| Agents: N, placement, attributes (speed distribution, radius/footprint) | ⟨…⟩ |
| Behavior rules (movement, exit choice, agent–agent interaction) — summary | ⟨…⟩ |
| Exit(s): count, position, width (patches / m) | ⟨…⟩ |
| Termination + egress-time definition used by the model | ⟨…⟩ |
| Stochastic elements + seed control | ⟨…⟩ |
| Parameter table: every slider/global with the value fixed for EXP-D | ⟨table⟩ |
| Published results to reproduce (numbers/figures, if any) | ⟨…⟩ |

## 2. Design overview

1. Run the baseline in NetLogo headless → egress-time distribution + remaining-occupants time series.
2. Reproduce the **same conceptual model** in IntelliSim (generation-first).
3. Match parameterization; document unavoidable representational differences.
4. Equal-size seeded ensembles on both sides.
5. Statistics: KS + TOST (+ stretch energy test). Pass = **docking parity**.
6. **Extension study**: two metasystem-unique enhancements of the docked model.

## 3. Procedure — docking

### 3.1 Baseline ensemble (NetLogo)

- BehaviorSpace experiment `exp-d-baseline`: **50 repetitions target, 30 minimum** (baselines §8; pre-register the count in the manifest before running), parameters fixed per fact sheet, `random-seed` per rep = **20001…20050** (recorded), metrics **every tick**: remaining occupants (`count turtles` or the model's equivalent), plus the model's own egress indicator. Stop condition: the model's own termination (all agents out) with a generous tick cap.
- Run headless per RUNBOOK §4 Phase 1: `netlogo-headless.bat --model ⟨file⟩ --experiment exp-d-baseline --table results/exp-d/baseline/raw/behaviorspace.csv`.
- Derive per-rep **egress time** = first tick where remaining occupants = 0, converted to seconds via the fact-sheet tick mapping (see §3.3 if none is declared).
- **Pilot-first:** 3 reps, inspect curves and egress times for sanity, then the full set.

### 3.2 IntelliSim reproduction

- **Path A (pre-registered default, scientifically interesting):** Level-1 NL generation. Compose a *neutral ODD-style description* of the baseline model from the fact sheet (geometry, N, speeds, rules, exit, termination — no IntelliSim jargon, no benchmark numbers) and use it as the NL prompt in a fresh chat, following [`31-generation-protocol.md`](31-generation-protocol.md) mechanics (strong Level-1 model per D3). Then **minimal manual refinement**: every edit logged (field, old→new, why). Save the prompt, full dialogue transcript, and pre/post-edit model JSON.
- **Path B (fallback):** manual authoring of the same conceptual model — only if Path A fails structural validity after **3 fresh generation attempts**; the switch is a `DECISIONS.md` row. All authoring steps logged.
- The report must state which path was used and include the edit log. Model/sim naming: `exp-D-<target-short-name>`.

### 3.3 Parameter matching and differences table

- **Units:** IntelliSim uses the campaign convention (1 cell = 0.4 m, 1 step = 0.3 s; baselines §1). Map the baseline via its declared patch/tick meaning; **if the baseline declares none**, adopt the speed-anchored mapping: set the conversion so the baseline's free walking speed equals the IntelliSim assigned speed in m/s, and record this choice in the differences table + `DECISIONS.md`.
- **Equalize exactly:** N; room/world geometry (cells = patches × patch-size ÷ 0.4 m, rounded — rounding documented); assigned speeds (m/s); door width (nearest realizable 0.4 m multiple — quantization documented); termination condition (all agents out).
- **Differences table (mandatory in REPORT.md)** — rows at minimum: space discretization (patches/continuous vs integer cell grid + U4 sub-cell remainder); collision physics (baseline's patch-exclusion/none vs geometric block + push-out); speed integration per tick vs per step; exit mechanics (die-on-patch vs `remove_agent` rule); exit-choice logic; RNG structure (global vs per-agent seeded); tick↔step duration mapping. For each: expected effect on outputs (none / bias direction).

### 3.4 IntelliSim ensemble

- Same rep count as §3.1 (30–50), **generation seeds 201…250** (pre-registered) via the harness duplicate+regenerate mode — the docked model, like V2, is stochastic at initialization only (placement), so per-rep placement resampling mirrors the NetLogo baseline's per-run random setup; U1 run-seed replication applies only if the reproduced model carries run-time RNG (`random` conditions), decided at §3.2 and logged (D16). U2 termination `population == 0`, U3 export per rep. Sequential runs (or ≤4 parallel duplicate sims, manifest-tracked). Determinism gate first (same generation seed twice → identical export).
- **Pilot-first:** 3 reps; check full drain, monotone cumulative egress, egress-time order of magnitude vs baseline pilot; then the full set.

### 3.5 Statistics (harness)

| Test | Spec | Pre-registered outcome |
|---|---|---|
| Two-sample **KS** on egress-time distributions | α = 0.05 (`scipy.stats.ks_2samp`) | Fail-to-reject supports parity |
| Means ± 95% CI | both sides; t-based (BCa if skewed) | Reported |
| **TOST** equivalence on mean egress time | margin **±15% of the baseline mean** (per D14); two one-sided Welch tests, each at α = 0.05 (equivalently: 90% CI of the difference within the margin) | **Pass required for parity** |
| Remaining-occupants curves | overlay + pointwise mean ± CI envelope (curves resampled to a common normalized time grid, 100 points) | Figure + descriptive |
| Stretch [Fachada2025] | PCA on the resampled remaining-occupants series (both ensembles pooled), multivariate **energy test** on the leading components explaining ≥90% variance, Benjamini–Hochberg across the EXP-D family | Reported; not required for parity |

**Docking parity (pre-registered pass) = KS fail-to-reject AND TOST pass.**

**Partial docking (pre-registered fallback outcome):** if parity fails but divergence is attributable to documented representational differences (§3.3), report **"partial docking with documented differences"** — still a publishable relational-alignment result per [Axtell1996]. Support it with a *relational check*: change one shared parameter on both sides (pre-registered: double N), 10 reps/side, and show the response has the same direction and comparable relative magnitude. Never re-tune IntelliSim parameters post-hoc to force parity; any calibration iteration must be declared, applied symmetrically where possible, and logged in `DECISIONS.md`.

## 4. Extension study — beyond-baseline capability demonstration

Run **after** docking concludes (parity or partial). Base model = the docked IntelliSim model, unchanged except the listed delta. Framing (mandatory in all write-ups): these are **capability demonstrations of the metasystem, NOT validated realism claims** — no empirical human data is claimed to be matched ([Larooij2025] armor; cf. `../../article/01-related-work.md` §5).

### E1 — Heterogeneous demographic speeds (rules-only)

- Delta: replace the uniform speed with a pre-registered demographic mix per baselines §4 (RiMEA Table 1 / Weidmann-based): **20% at 1.6 m/s (1.2 cells/step), 60% at 1.33 m/s (1.0), 20% at 1.1 m/s (0.825)** — realized as per-agent speed property (or 3 archetypes; record which).
- 30 reps, generation seeds 601–630 (placement resampling per D16 — rules-only delta has no run-time RNG). Same metrics as §3.4.
- **Pre-registered expectations (directional hypotheses, one-sided Welch/F at α = 0.05, exploratory label):** (a) egress-time distribution **wider** (SD ↑ vs docked homogeneous ensemble); (b) **slower tail** (95th percentile of per-agent egress times ↑); (c) mean total egress time ≥ docked.

### E2 — Adaptive LLM decisions (`archetype_decision`)

- Delta: attach the EXP-E DecisionMenu ({proceed_to_exit, wait_briefly, follow_crowd, seek_alternate_route}; label→action rules per [`35-strategy-study-protocol.md`](35-strategy-study-protocol.md) §3) with strategy `archetype_decision`, DecisionFrequency = every 5 steps, `ArchetypeMode: distribution` (VariationStrength at engine default), LLM target **gpt-4.1-mini** (fallback gpt-4o-mini) per D3, run request `{llm_execution_target}`.
- **5 reps** (LLM-budgeted per baselines §8), run seeds 651–655. Cost projected with the EXP-E guardrail method **before** running and counted against the EXP-E cap ([`35-strategy-study-protocol.md`](35-strategy-study-protocol.md) §6).
- Outputs: qualitative replay narrative (hesitation, re-routing, bursty outflow); decision-label time series; egress distribution vs docked baseline; **measured cost** (logical consultations, API calls, tokens incl. reasoning, $, wall-clock) from the engine's token accounting.
- **Pre-registered expectations (exploratory):** egress-time variance ↑ and mean ≥ docked rules-only; non-degenerate decision-label mix (no single label >90% overall); LLM fallback rate <5% of consultations.

## 5. Outputs

```
results/exp-d/baseline-model/                 (target copy + FACTSHEET.md)
results/exp-d/baseline/raw/                   (BehaviorSpace CSVs, seeds)  + figures/
results/exp-d/intellisim/raw/                 (U3 exports, run metadata, manifest.json, gen transcript + model JSONs) + figures/
results/exp-d/extension/e1/…  e2/…            (raw + figures per extension)
results/exp-d/REPORT.md                       (fact sheet ref, path A/B + edit log, parameter map, differences table, stats, verdicts vs §3.5/§4, deviations)
```

Manifests per RUNBOOK §3 on both sides (sim IDs / NetLogo model hash, seeds, engine + harness commits, model JSON snapshot, dates).

## 6. Risks & pre-agreed responses

| Risk | Response |
|---|---|
| Primary target code unavailable | Fallback chain §1 (CoMSES pick, else Vadere reference curves); `DECISIONS.md` row |
| Representational mismatch too large for parity | Report **partial docking with documented differences** + relational check (§3.5) — pre-registered as an acceptable, publishable outcome [Axtell1996] |
| No declared tick/patch physical mapping | Speed-anchored mapping (§3.3); logged deviation |
| Level-1 generation cannot produce a valid model | Path B manual authoring after 3 attempts; logged — this is itself a reportable Level-1 datum |
| E2 projected cost exceeds cap | Trim reps (5→3) or F (5→10) per EXP-E guardrail; logged |

## 7. Deviations

Any departure from the pre-registered targets, rep counts, seeds, margins, or extension expectations → dated row in [`../../DECISIONS.md`](../../DECISIONS.md) before continuing + 🔶 in `STATUS.md`.
