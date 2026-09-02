# EXP-E — Level-2 strategy study + N×F / A×F cost-model validation (protocol)

> **Purpose.** Empirically confirm the prior article's N×F / A×F LLM-call cost model [Pryshchepa-meta, Table 2] and measure the behavior/cost trade-off across the six-strategy continuum on the evacuation case — a headline contribution of the article.

**Requires:** U1 (per-run seed), U2 (early termination), U3 (export incl. `decision` column), U4; LLM provider connected (`GET /llms` lists the targets); EXP-C completed (its 30-rep `none` ensemble is the behavioral baseline).

**Related docs:** model [`30-model-spec.md`](30-model-spec.md) (V2 room variant + the A=2 variant defined below); strategy taxonomy & terms [`../../article/02-terminology.md`](../../article/02-terminology.md) (2×2: granularity individual|archetype × responsibility full-control|decision-only); statistics [`../../article/03-baselines-and-benchmarks.md`](../../article/03-baselines-and-benchmarks.md) §8; rules-only baseline [`33-sfpe-protocol.md`](33-sfpe-protocol.md); guardrail policy RUNBOOK §5.

**Deviations must be logged in `DECISIONS.md`** ([`../../DECISIONS.md`](../../DECISIONS.md)).

---

## 1. Setup (fixed for all conditions)

| Item | Value | Notes |
|---|---|---|
| Model | V2 room variant per `30-model-spec.md`; sims named `exp-E-<strategy>[-A2]` | Same geometry/door as EXP-C |
| N | **100 agents (EXACT)** — the cost model's N | Verify in model JSON before running |
| Archetypes | **A = 1** primary; **A = 2 variant** (50/50 split, *behaviorally identical* archetypes — same properties, rules, menu; they differ only in archetype identity) for the A×F line | The A=2 variant isolates the cost effect of A; behavior expected unchanged |
| Steps cap | **300** with U2 early-stop (`population == 0`) | Cap may censor slow LLM runs — censored reps reported, kept in cost stats, flagged in behavior stats |
| DecisionFrequency F | **every 5 steps** → due-steps per run `D(T) = floor(T/5)`; at T = 300, D = 60 | Same F for every LLM condition |
| DecisionMenu | `{proceed_to_exit, wait_briefly, follow_crowd, seek_alternate_route}` | `seek_alternate_route` is a **no-op** in the single-exit room (documented; it measures the LLM's label choice anyway) |
| Label→action rules | One rule per label with a `decision` condition: proceed_to_exit → `move_toward` exit; wait_briefly → hold position this step; follow_crowd → `move_toward` local neighbor centroid; seek_alternate_route → no-op. Exact rule JSON in `30-model-spec.md` | Rules translate labels into actions |
| Archetype mode | `ArchetypeMode: distribution`, VariationStrength at **engine default** (record the effective value from the model JSON in the manifest) | Weighted label sampling per member, per-agent RNG |
| LLM target | **gpt-4.1-mini**; fallback **gpt-4o-mini** (per D3), set per run via `POST /simulations/:id/run {llm_execution_target}` | One target for the whole study; a mid-study switch = deviation |
| FallbackPolicy | Engine default (LLM failure → rules) | Fallbacks counted (§4.3) |
| Run seeds | **{301, 302, 303, 304, 305}** — the *same* 5 U1 run seeds in every condition | Placement is identical across **all** runs (frozen V2 world; run seeds never touch placement — D16). Rep-to-rep variation in LLM arms comes from LLM sampling nondeterminism + per-agent distribution RNG (`Seed^Step^agentID`, keyed by the run seed); the `none` arm is expected **byte-identical across its 5 reps** and doubles as a determinism control — the behavioral baseline remains EXP-C's 30-rep placement-varied ensemble |
| Concurrency | LLM runs strictly sequential (comparable latency, provider stability); `none` reps may parallelize ≤4 | |

## 2. Conditions

| Condition | Variant | Reps | Status |
|---|---|---|---|
| `none` (rules-only) | A=1 | 5 fresh reps (wall-clock/latency parity) — **behavioral baseline = the EXP-C 30-rep ensemble, reused** | Core |
| `archetype_decision` | A=1 | 5 | Core |
| `individual_decision` | A=1 | 5 | Core |
| `archetype_decision` | A=2 | 5 | Core (A×F line) |
| `hybrid` — 10% `individual_decision` "leaders" (10 agents) + 90% via `archetype_decision` | A=1 | 5 | **Stretch** |
| `archetype_full` | A=1 | 1–2 | **Optional exploratory** (full-control action sets; heavier completions) |

`individual_full` is excluded (cost ≫ budget; the decision-only column of the 2×2 plus `archetype_full` exploratory covers the continuum honestly — state this in the report).

## 3. Cost model and predictions

The prior article's model [Pryshchepa-meta, Table 2] counts **logical LLM consultations**: `individual_* = N × F`, `archetype_* = A × F`, where F = number of LLM-due steps. Two measured quantities per run:

- **Logical consultations** — per-agent (individual) or per-archetype (archetype) decision needs actually consulted; the quantity the model predicts.
- **API calls** — actual LLM requests; the engine may batch/group members per call. Report both + the grouping factor (= logical/API). The **±10% criterion applies to logical consultations**; API calls are an efficiency observation.

Predictions use the **actual** run length T (early-stop shortens runs): `D(T) = floor(T/5)`.

| Condition | Predicted logical consultations per run | At T = 300 (upper bound) |
|---|---|---|
| `none` | 0 | 0 |
| `archetype_decision` A=1 | 1 × D(T) | 60 |
| `archetype_decision` A=2 | 2 × D(T) | 120 |
| `individual_decision` | 100 × D(T) | 6 000 |
| `hybrid` (10 leaders) | 10 × D(T) + 1 × D(T) = 11 × D(T) | 660 |
| `archetype_full` A=1 | 1 × D(T) | 60 |

Worst-case study total (all conditions × reps, T = 300): 5×60 + 5×120 + 5×6000 + 5×660 + 2×60 = **34 320 consultations**, dominated by `individual_decision` (30 000).

## 4. Metrics

### 4.1 COST (per run, from the engine's per-run token accounting + logs; export with results)

- Logical consultations & API calls (measured) vs §3 prediction with actual T; grouping factor.
- Tokens: prompt / completion / **reasoning** (captured end-to-end), split per sub-purpose as the engine records it.
- $ cost = tokens × current provider pricing (`TODO-VERIFY: current OpenAI pricing for gpt-4.1-mini / gpt-4o-mini at execution date — record the rates used in the manifest`).
- Wall-clock: `active_duration_ms` per run; mean per-step latency = active duration ÷ final step; per-due-step LLM latency where derivable.

### 4.2 BEHAVIOR

- **Egress-time distribution** per condition: run-level T_total and per-agent egress times (removal step × 0.3 s from the export), compared against the EXP-C 30-rep `none` ensemble.
- **Decision-label distribution over time**: stacked label fractions per due-step, from the `decision` column of the U3 export.
- **Heterogeneity**: (a) within-run variance of per-agent egress times; (b) spatial dispersion = SD of agent positions (cells) at the step nearest 50% remaining.
- **Qualitative**: replay each pilot run; short narrative (queue shape, hesitation waves, bursts) in the report.

### 4.3 ROBUSTNESS

- LLM failure/fallback count from run warnings/logs; fallback rate = fallbacks ÷ logical consultations. **Run validity: rate < 5%**; a rep above 5% is rerun once (same seed) and, if still above, kept but flagged "degraded" (reported).

## 5. Pre-registered expectations

| # | Expectation | Test |
|---|---|---|
| 1 | Measured logical consultations within **±10%** of the §3 prediction (actual-T formula), every LLM run | Per-run check; all-runs-pass required |
| 2 | `archetype_decision` (A=1) consultation count ≈ **1/N** of `individual_decision` (ratio 0.01 ± 20% relative) | Ratio of per-run means |
| 3 | A=2 consultations ≈ **2×** A=1 (A×F linearity) | Ratio 2.0 ± 20% relative |
| 4 | **Behavioral hypotheses (exploratory, honestly labeled — n=5):** LLM strategies increase egress-time variance vs `none` (within-run per-agent variance and across-run T_total spread); direction only, α = 0.05 one-sided vs the EXP-C ensemble | Welch / Levene-type; report effect sizes + caveat per baselines §8 |
| 5 | Fallback rate < 5% per run (§4.3) | Count |

Criteria 1–3 carry the cost-model claim; criterion 4 is exploratory and must be labeled as such everywhere it is reported.

## 6. Budget guardrail (compute BEFORE running anything)

Fill this table before the pilot; the arithmetic template (planning token assumptions in brackets — replaced by pilot measurements):

`tokens_run ≈ consultations × (P_in + P_out)`, with planning assumptions **P_in ≈ [900] prompt tokens** (bounded per-agent context: properties, state, memory summary, ≤10 neighbors, env globals, shapes, PromptContext) and **P_out ≈ [80]** completion tokens for decision labels ([300] for `archetype_full`).

| Condition × reps | Consultations (T=300 bound) | Projected tokens | Projected $ |
|---|---|---|---|
| `archetype_decision` A=1 × 5 | 300 | ≈ 0.29 M | rate × tokens |
| `archetype_decision` A=2 × 5 | 600 | ≈ 0.59 M | " |
| `individual_decision` × 5 | 30 000 | ≈ 29.4 M | " |
| `hybrid` × 5 | 3 300 | ≈ 3.2 M | " |
| `archetype_full` × 2 | 120 | ≈ 0.14 M | " |
| **Total (bound)** | **34 320** | **≈ 33.7 M tokens** | " |

At mini-tier pricing this is single-digit-to-low-tens of dollars, dominated by `individual_decision` prompt tokens.

- **Hard cap:** **$15 total for EXP-E + EXP-D E2 combined — confirmed by the user 2026-07-22 (D32).**
- **Hard abort rule:** after the pilot (1 run per condition), recompute the projection from *measured* per-consultation tokens and verified pricing; **if projected study total > cap, STOP** — do not start the remaining reps; options (each a DECISIONS.md row): drop `hybrid`/`archetype_full`, reduce `individual_decision` to 3 reps, or raise F to every 10 steps.
- Also respect RUNBOOK §5: expected-calls computation noted before any battery.

## 7. Procedure

0. **Preconditions.** EXP-C done (baseline ensemble + frozen V2 model); A=2 variant authored + snapshotted; provider up with gpt-4.1-mini visible in `GET /llms`; determinism gate on the `none` sim (seed 301 twice → identical export).
1. **Fill §6** (call/token projection) → get the cap confirmed → commit the table.
2. **Pilot: exactly 1 run per condition** (seed 301). Inspect: decision labels present in export; label→action rules firing (rule_executions > 0 for menu rules); fallback rate; measured consultations vs prediction; per-consultation tokens; replay sanity. Recompute §6 from measured values; go/no-go per the abort rule.
3. **Remaining 4 reps per condition** (seeds 302–305), LLM runs sequential. After each run: pull U3 export, run metadata, token-usage breakdown, warnings → `results/exp-e/<strategy>[-A2]/run-<seed>/`.
4. `archetype_full` exploratory runs last (budget permitting).
5. Compute §4 metrics + §5 verdicts (harness); write `results/exp-e/REPORT.md`; manifest per RUNBOOK §3 (sim IDs, seeds, engine/harness commits, model JSONs incl. VariationStrength, LLM target + pricing used, dates).

## 8. Outputs

```
results/exp-e/none/run-<seed>/…                       (export.csv, run.json)
results/exp-e/archetype_decision/run-<seed>/…         (+ tokens.json, warnings.json)
results/exp-e/archetype_decision-A2/run-<seed>/…
results/exp-e/individual_decision/run-<seed>/…
results/exp-e/hybrid/run-<seed>/…                     (stretch)
results/exp-e/archetype_full/run-<seed>/…             (exploratory)
results/exp-e/raw/manifest.json
results/exp-e/figures/                                (egress distributions per condition; label-share-over-time; cost-vs-strategy bar incl. predicted-vs-measured; latency)
results/exp-e/REPORT.md
```

## 9. Deviations

Any change to conditions, F, menu, seeds, target model, rep counts, or the cap → dated row in [`../../DECISIONS.md`](../../DECISIONS.md) before continuing + 🔶 in `STATUS.md`. Moving a §5 expectation after seeing data is prohibited; failed expectations are reported as failed.
