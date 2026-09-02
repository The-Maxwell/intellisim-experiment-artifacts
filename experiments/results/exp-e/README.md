# EXP-E — The Strategy Study

**Question:** what do the LLM execution strategies actually cost (API calls, tokens, money,
wall-clock), and does the pre-registered N×F / A×F consultation-count model predict it?

**Setup:** the same evacuation scenario run under six conditions — `none` (pure rules),
`archetype_decision` with 1 and 2 archetypes, `individual_decision`, `hybrid` (10 individual
leaders + 90 archetype members, A = 11), and exploratory `archetype_full` — N = 100 agents,
decision frequency F = 5, four-option decision menu, 27 runs total. Decision arms ran on
gpt-4.1-mini, the exploratory full-control arm on gpt-4o. Protocol:
`../../protocols/30-evacuation/35-strategy-study-protocol.md`.

**Key results (article Table 3):**
- Cost model **confirmed: 4/4 core strategies within ±10%** of predicted LLM-call counts
  (ratios 0.99 / 0.92 / 1.04 / 1.04); the full-control arm runs +45% over prediction.
- Archetype vs individual decisions: **27.3× fewer API calls** (18.8 vs 512.4 per run),
  **2.4× cheaper** ($0.057 vs $0.135), 2.2× fewer tokens, 12× less wall-clock — one archetype
  call serves ≈ 40 population members while preserving behavioral spread.

**Contents:** `REPORT.md`, `stats.json` (verdicts + all Table 3 numbers), `budget.json`,
one folder per strategy (`run-30x/` with `export.csv.gz`, `metrics.json`, `run.json`),
`reference-model/` (5 exported model JSONs + `model-ids.json`; the `none` condition reuses the
frozen SFPE room model), `determinism/`, `figures/`.

**Article anchor:** Table 3, Fig. 2 (predicted vs measured calls; cost vs behavioral spread).
