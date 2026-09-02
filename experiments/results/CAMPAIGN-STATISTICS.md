# Campaign statistics — FINAL roll-up (Phase 4; EXP-B/C superseded by v2, D50)

> **Status: FINAL 2026-07-25, EXP-B and EXP-C rows updated 2026-08-03 to the v2 batteries**
> (D50/D51/D52: the U10 hydraulic engine `55a7a6b`; same seeds, same pre-registered criteria
> and bands — only the engine gained the speed–density + flow-limit mechanisms and the EXP-C
> model its hydraulic parameterization; v1 evidence retained under `results/exp-b/`,
> `results/exp-c/`, `results/exp-c-be/`). Single sheet of every pre-registered verdict, sample
> size and test statistic in the campaign, plus the total cost/token accounting. Sources are
> the committed `results/<exp>/REPORT.md` + `stats.json`/`metrics.json` files; this document
> adds no new computation except the totals in §4 (derivations shown). Statistical
> conventions: `article/03-baselines-and-benchmarks.md` §8 — ≥30 replications where feasible,
> mean ± 95% CI (t, df = n−1), KS + TOST with **pre-registered** margins, Benjamini–Hochberg
> within families, determinism gates. **No criterion was changed after execution** (RUNBOOK;
> deviations in `DECISIONS.md`).
> This public-archive copy is scoped to the article's two evaluated integration levels; the
> Level-3 analysis study is reported in a separate future article and its rows and spend are
> not included here.

## 1. Verdict ledger (all pre-registered criteria, in campaign order)

| Exp | Criterion (pre-registered) | n | Measured | Verdict |
|---|---|---|---|---|
| **A** | A1: ≥4/5 attempts reach a valid runnable model within ≤6 refinements | 5 attempts | 5/5; refinements 1,0,0,0,0 | **PASS** |
| A | A2: median time-to-runnable ≤ 30 min | 5 | 157.9 s = **2.6 min** (max 8.5 min) | **PASS** |
| A | A3: report $ / tokens / iteration distribution | 5 | iterations {0×4, 1×1}; **tokens/$ unrecoverable** (no per-message usage for model-gen chats) | reported, accounting gap |
| **B** (v2) | T1 corridor speed 26–34 s | 3 | 30.0–30.3 s; realized 1.3333 m/s (0.0% dev); 3/3 byte-identical | **PASS** |
| B (v2) | T5a mechanism ≥99% start at assigned time (±1 step) | 30 (300 agent-obs) | 86.7% raw (Wilson 82.4–90.1) / 93.0% walk-onset (coupling adds 1–2-step sub-cell start delays in standing knots) | **FAIL** (collision jostling of waiting agents — unchanged root cause) |
| B (v2) | T5b reaction delays uniform on [10.2, 99.9] s (KS p>0.05) | 300 | **p = 0.2185** | **PASS** |
| B (v2) | T6 zero wall penetrations, 30/30 complete | 30 | 0 penetrations; 30/30 `condition_met`; 0 freezes; egress 77–81 steps | **PASS** |
| B (v2) | T7a ≥95% of qualifying speeds within ±5% | 30 (212 qual.) | **100%** (212/212), max dev 1.33% | **PASS** |
| B (v2) | T7b realized histogram = assignment | 212 | exact | **PASS** |
| B (v2) | T10 100% reach assigned exit (690/690) | 30 (690 obs) | **686/690 = 99.42%** (Wilson 98.5–99.8); 0 cross-exit errors; 4 head-on deadlocks in 2/30 reps | **FAIL** (as registered) |
| B (v2) | T4 stretch: specific flow vs RiMEA reference points | 3 N × 10 seeds | rising branch ≈RiMEA to ~1.6 P/m²; **knee at ≈2 P/m²** (slope ÷3); full 1.2–1.48 plateau still absent | reported (no pass bar) |
| B (v2) | T12 stretch: congestion localizes upstream only | 10 | peak occupancy **41.7 vs 12.1** (ratio 3.45), non-overlapping, 10/10 | **PASS** (qualitative) |
| B (v2) | T13 stretch: two queues, stair-foot grows during inflow | 10 | door queue 39–45, stair foot 26–28, grows during inflow 10/10, then drains | **PASS** (qualitative) |
| **C** (v2) | 1: mean T_drain in 72.6–98.3 s | 30 | **84.61 s** [84.59, 84.63] (±10% band 76.9–94.0 also holds) | **PASS** |
| C (v2) | 2: mean F̂s in 1.0–1.4 P/(m·s) | 30 | **1.300** [1.300, 1.300] (1.2–1.3 target band holds) | **PASS** |
| C (v2) | 3: mean v̂_free in 1.19–1.34 m/s | 30 (10 reps ≥5 qualifying) | **1.242** path-sum [1.220, 1.264]; endpoint 1.115 [1.107, 1.124] | **PASS** |
| C (v2) | 4: mean T_total in 73.5–99.5 s | 30 | **85.63 s** [85.55, 85.71] | **PASS** |
| C (v2) | integrity: censoring, penetrations, determinism | 30 | 30/30 `condition_met`, 0 censored, 0 penetrations, determinism pair byte-identical | **PASS** |
| C v1 + C-be | superseded first battery (engine `525dca0`, no congestion mechanisms) + protocol-literal `best_effort` rerun (D30) | 30 + 30 | v1: T_drain 12.97 (×6.6), F̂s 11.34 (×8.7), v̂_free 1.398/1.344, T_total 13.64 → 4 FAIL; C-be physics unchanged, 3/30 wall-tunneling censored | superseded by v2 (D50); evidence retained |
| **D** | docking parity = KS fail-to-reject **AND** TOST ±15% | 30 + 30 | TOST **PASS** (Δ −35.15 s = −8.43%, 90% CI [−36.12, −34.18]); KS **reject** (D = 1.00, p = 1.7×10⁻¹⁷) | **partial docking** (documented differences) |
| D | relational check: 2×N same-direction sub-linear | 10 + 10 | IntelliSim ×1.092 vs NetLogo ×1.061 | **PASS** |
| D-E1 | extension: heterogeneous speeds raise spread + mean | 30 | egress SD 1.53 → **12.62 s** (F = 68), p95 **+72 s**, mean **+18.8%** | **3/3 PASS** |
| D-E2 | extension: `archetype_decision` LLM layer (4 exploratory expectations) | 3 (+3 ref) | per-agent SD 44.9 vs 19.9 s; across-rep SD 61.8 vs 0.71 s; mean 306.5 vs 166.5 s (+84%); label mix 67/20/6.4/6.3; 3/3 `condition_met` | **4/4 PASS** (capability demo, not parity — D40) |
| **E** | C1: measured consultations within ±10% of N×F / A×F (attrition-corrected) | 5 runs × 4 arms | ratios **0.99 / 0.92 / 1.04 / 1.04** | **PASS 4/4** |
| E | C2: archetype amortizes ≈1/N vs individual | 5 + 5 | grouping **40.4 members/call** vs 0.96; per-due 1.044 vs 56.93 | **PASS** |
| E | C3: A=2 costs ≈2× A=1 | 5 + 5 | **1.81×** | **PASS** |
| E | C4 (exploratory): runtime LLM participation changes behavior | 27 runs | distribution arms per-agent egress SD **6.35 / 6.21 / 5.75** vs none **3.28**; individual & full collapse to the rules optimum (3.25 / 3.24) | **supported** |
| E | C5: fallback rate | — | **unmeasurable** (engine exposes no fallback counter); proxied by 27/27 `condition_met` | not measurable |
| **F** | 1: \|Δp_mid\| ≤ 0.02 between tools | 17 × 30 × 2 | IS **0.5909** [0.589, 0.592] vs NL **0.5956** [0.5907, 0.5998] → **0.0046**; theory p_c 0.5927 | **PASS** |
| F | 2: ≥14/17 per-density KS non-rejections (BH) | 17 × 30 × 2 | **17/17** (max D 0.40 at p = 0.57, BH-adj p = 0.266) | **PASS** |
| F | secondary (non-gating): TOST ±0.05 per density | 17 | 6/17 equivalent (transition-window variance at n=30) | reported |
| F | integrity | 510 | 510/510 `condition_met`, steps 6–206 (mean 80.2), 400-cap never hit | **PASS** |
| **G** | §0.A soft: direction vs analytic z(R₀) | 3 × 30 | analytic z above every observed CI, 3/3 | **PASS** |
| G | §0.A soft: magnitude within ±0.15 of z | 3 × 30 | \|z−mean\| **0.46 / 0.71 / 0.49** | **FAIL 0/3** (spatial suppression) |
| G | §0.A soft: monotonicity in R₀ | 3 × 30 | lo/med tie (0.123 vs 0.115, Δ 0.008); hi higher | partial |
| G | §0.B: epiDEM docking (KS non-reject + TOST ±0.05 + parity) | 3 × 30 × 2 | KS non-reject **1/3** (med only), TOST **0/3**, parity **0/3** | **docking NOT achieved** (D37) |

**Tally over the 36 ledger rows (v2 state): 24 PASS, 3 FAIL, 1 not measurable, 8 reported-only /
partial / not-achieved / superseded.** (Counted mechanically from the table above: the PASS family
includes the two qualitative stretch passes and the three multi-part passes D-E1 3/3, D-E2 4/4,
E-C1 4/4; the FAIL family is B-T5a, B-T10 and G-magnitude.)

The v1 failure cluster closed on one side and stands on the other. **The four SFPE criteria,
failed at ×6.6/×8.7 on the v1 engine, all PASS on the U10 hydraulic engine** (D50: speed–density
coupling + exit service rate as engine mechanisms, handbook values as model parameters — the
closed-form comparison is now a verification that the implementation reproduces the hand
calculation, with the queue physics measured, not assumed). **The two remaining RiMEA misses,
T5a and T10, keep their single root cause — no lateral collision avoidance** (jostling of
waiting agents; head-on deadlock) — declared out of scope for the U10 upgrade in D50. EXP-G's
magnitude breach and failed docking trace to one declared micro-mechanism difference
(per-encounter vs per-step transmission hazard, plus an initial-seed mismatch). **Every failure
was pre-registered, reproduced, and root-caused; none was discovered post hoc and none was
re-tuned away — and the SFPE fix changed the engine's mechanisms, never the criteria.**

## 2. Replication and determinism

| Experiment | Replications | Determinism gate |
|---|---|---|
| EXP-B T1 (v2) | 3 (same world) | 3/3 byte-identical exports (SHA-256/16 `3adc0c0f749fef8f`; v1: `81c247b1e7299c5f`) |
| EXP-B T5/T6/T7/T10 (v2) | 30 each | manifest-tracked (engine commit + gen seeds, same seed lists as v1) |
| EXP-B T4 / T12 / T13 (v2) | 30 (3 N × 10) / 10 / 10 | manifest-tracked |
| EXP-C v2 | 30 + 3+3 pilots | same-seed duplicate pair byte-identical (`exp-c-v2/determinism-gate.json`, SHA-256 `e480a874…`); v1 gate: seed 101 twice → `851d500e…` |
| EXP-D | 30 IntelliSim + 30 NetLogo; 10 + 10 relational | duplicate+PUT-seed flow (U1), manifest per rep |
| EXP-D E1 / E2 | 30 / 3 (+3 same-scale reference) | gen seeds 601–630 / 651–653 + 671–673 |
| EXP-E | 27 (6 conditions) | `none` arm byte-identical |
| EXP-F | 510 IntelliSim + 510 NetLogo (17 × 30) | β-point pair byte-identical |
| EXP-G | 90 IntelliSim + 90 NetLogo (3 × 30) | β 0.18 seed 8888 → SHA `af764008…` |

**Engine commits (pinned in every manifest):** EXP-A `0e69b09` · EXP-B/C v1 `525dca0` ·
EXP-D/E/F/G `6bb5bd9` (U9 startup fix, D36 — touches no engine physics) ·
**EXP-B/C v2 `55a7a6b`** (U10 congestion via environment globals, D50; branch
`feature/congestion-flow-limits`).

## 3. Third-party baselines used

| Baseline | Version | Runs | Role |
|---|---|---|---|
| NetLogo **Fire** | NetLogo 7.0.0 | 510 (17 × 30) | EXP-F docking (percolation) |
| NetLogo **epiDEM Basic** | NetLogo 7.0.0 | 90 (3 × 30) + calibration scan | EXP-G docking (SIR) |
| **CoMSES BNE evacuation ABM** (Wang/Ge/Comber 2023, DOI 10.25937/8bf3-h968) | v2.0.0, NetLogo 6.2.2 | 30 + 10 relational + route probe | EXP-D docking (shortest-route mode) |
| RiMEA guideline v3.0.0 | published bands | — | EXP-B pass criteria |
| SFPE hydraulic hand-calculation | closed form | — | EXP-C pass bands |
| Analytic SIR final size | closed form | — | EXP-G §0.A anchor |

## 4. Cost and token accounting (the two integration levels reported in the article)

**Scope and source.** Cost accounting covers the two integration levels reported in the article.
List price is computed from the per-model token counts at the campaign rates and cross-checked
against the vendor usage export (window 2026-06-13 → 2026-07-24, Chat Completions; the exports
themselves are not part of this public archive); the gpt-4.1-mini line reconciles to the token,
gpt-4o output is under-counted ~24% by the engine — quote engine token counts where exact,
vendor-derived figures otherwise. Report **list price** as the reproducible cost.

| Metric | Value |
|---|---|
| Provider API requests | **4 093** |
| Input tokens | **15 327 153** (66 048 cached) |
| Output tokens | **155 829** |
| Distinct LLM models used | **5** (gpt-4.1, gpt-4.1-mini, gpt-4.1-nano, gpt-4o, gpt-4o-mini) |
| **Total list price** | **≈ $8.01** |

Per-level split (list price, dominant lines):

| Level | Where | Requests | List $ |
|---|---|---|---|
| Level 1 — model generation | EXP-A/D/F/G generation (gpt-4.1, 36% cached) | 119 | 0.57 |
| Level 2 — simulation execution | EXP-E (3 168 req) + EXP-D E2 (259 req), gpt-4.1-mini | 3 427 | 6.04 |
| Level 2 — full-control arm | EXP-E `archetype_full` + earlier exploration (gpt-4o) | 525 | 1.41 |
| misc (nano / 4o-mini probes) | capability + smoke checks | 22 | ~0.00 |

**Cost per unit of scientific output (for the article's cost paragraph):**

- **≈$0.013 per generated model** (Level 1, mean of 11 recorded generation calls).
- **≈$0.057 per LLM-driven simulation run** at N=100 with archetype grouping ($0.135 per-agent).
- **$2.025** for the entire six-condition strategy study (EXP-E, 27 runs; corrected 2026-08-16
  from the $1.803 engine estimate, which priced only the decision purpose of the gpt-4o arm —
  now matches the billing cross-check's ≈$2.02 at list) — the result that confirms the
  N×F / A×F cost model — against a pre-registered $15 cap (D32).
- **$0.93** for EXP-D E2 after the D40 feasibility reconfiguration (user cap $5).
- **Rules-only execution costs $0 in LLM spend — 1 072 of the campaign's 1 098 runs** (DB-verified:
  only 26 runs ever had an LLM in the loop, EXP-E 22 + EXP-D E2 4). The large rules-only batteries
  are EXP-F 534, EXP-B 204, EXP-G 149, EXP-D 88, EXP-C + EXP-C-be 68. Once a model is generated, the
  engine executes it with no LLM in the loop; runtime LLM spend is incurred only by the strategies
  that request it. (An earlier edition of this line said "869 of 1 077", counting only four
  experiments' main batteries against an inflated denominator — see the note in §5.)

**Engine-vs-vendor reconciliation (an independent validation of the platform's own accounting):**

| Model | Agreement |
|---|---|
| gpt-4.1-mini (EXP-E + EXP-D E2) | **EXACT to the token** — 3 427 req / 14 669 155 in / 105 096 out |
| gpt-4o (EXP-E full-control) | output under-counted ~24% |

Consequence for the article: quote engine token counts where the reconciliation is exact
(gpt-4.1-mini), and vendor-derived figures for the gpt-4o line.

## 5. Metasystem artifacts (D20 — nothing deleted, ever)

| Entity | Count |
|---|---|
| Chats | 60 |
| Models | 61 |
| Simulations | 1 180 |
| Runs | 1 098 |

Run outcomes: **1 075 finished · 15 stopped · 8 failed**; `condition_met` 1 002 · `max_steps` 73 ·
none-recorded 23. Every entity is listed by name + metasystem ID in `results/ARTIFACTS.md`,
including failed and superseded generation attempts. This inventory backs the article's
reproducibility statement (outline §4.5) — the statement itself is drafted at the end of
`results/ARTIFACTS.md`.

> **These counts are DB-verified and supersede the figures published here before 2026-07-25
> (30 chats / 1 129 sims / 1 077 runs).** The Phase-4 finalization reconciled the registry against
> the live metasystem and found registry-bookkeeping gaps, not data loss: 30 companion chats and 51
> simulations that existed and ran but were never registered (the EXP-G R₀ calibration's 50 per-rep
> duplicates + 1 EXP-F sweep duplicate lost to an append race), plus 44 wrong run cells (30
> over-claims from rows registered before their run executed, 14 blanks for runs that happened).
> The old 1 077 was additionally inflated by 13 never-run duplication bases. **No measured result
> changed** — every reported number traces to `results/**` evidence files, none of which were
> touched. The reconciliation also confirmed D20 with zero exceptions: 0 ghost rows in any table.

## 6. What this evidence base supports, in one paragraph

An LLM-driven metasystem produced runnable emergency ABMs from natural language in minutes at
cent-scale cost (EXP-A), and those generated models were then held to third-party standards:
component-level pedestrian verification passes where the engine has the mechanism and fails
where it does not (EXP-B), a closed-form hydraulic band fails by a quantified and root-caused
factor (EXP-C), mean-level docking against a peer-reviewed NetLogo evacuation model passes while
distributional docking does not (EXP-D), a second domain docks quantitatively end-to-end (EXP-F,
percolation), a third domain reproduces qualitative structure but not quantitative parity
(EXP-G, SIR), and the six-strategy runtime-participation continuum's cost model is confirmed
within ±10% with a measured 27× cost spread (EXP-E).
