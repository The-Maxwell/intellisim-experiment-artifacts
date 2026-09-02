# Key-numbers box — FILLED (article outline §6)

> **Status: FINAL for Phase 4 (2026-07-25).** Every cell below is filled from a committed
> `results/<exp>/REPORT.md` backed by raw data + manifest (RUNBOOK §3). The outline's
> `<TBD after EXP-…>` placeholders are now resolved. **Prose rounds to 2–3 significant digits;
> this file carries the precision.** Nothing here may be restated in the article without the
> provenance chain in the right-hand column.
> This public-archive copy is scoped to the article's two evaluated integration levels; the
> Level-3 analysis study is reported in a separate future article and its rows and spend are
> not included here.

## The box

| Headline number | Value | Source |
|---|---|---|
| Median NL→valid-model time (evacuation) | **81.5 s = 1.4 min** (range 72.3–94.8 s) | `exp-a/evacuation/REPORT.md` §1, `attempt-{5..9}/timings.json` (`prompt_sent`→`valid_save`) |
| Median NL→**runnable simulation** (criterion A2 metric) | **157.9 s = 2.6 min** (range 141.8–508.7 s; max 8.5 min) | same, `prompt_sent`→`sim_generated` |
| Generation structural success rate | **5/5 attempts** (A1 ≥4/5), refinement iterations 1,0,0,0,0 | `exp-a/evacuation/REPORT.md` §2 |
| Draft fidelity, turn 1 | median **15/16** (min 13, max 15) | `exp-a/evacuation/REPORT.md` §1 + per-attempt `scoring.md` |
| Cost per generated model (Level 1) | **≈ $0.013** per generation call (mean of 11 recorded calls: 2 818–3 035 prompt + 682–1 287 completion tok, mean 3 776 tok, gpt-4.1 list $2.00/$8.00 per 1M) | `exp-f/generation/attempt-{1..5}/chat-status.json`, `exp-g/generation/attempt-{1..5}/`, `exp-d/intellisim/generation/chat-transcript.json`; rates `[OpenAI-pricing]` |
| RiMEA core battery passes (v2, U10 engine) | **3/5 outright** (T1, T6, T7); T5 = PASS on delays (KS *p*=0.2185) / FAIL on mechanism (86.7% first-displacement vs ≥99%; walk-onset 93.0%); T10 = FAIL at 99.42% (686/690). **Stretch: T12 PASS (41.7 vs 12.1, ratio 3.45), T13 PASS, T4 reported (knee at ≈2 P/m²; full saturation still absent)** | `exp-b-v2/REPORT.md` + `exp-b-v2/test-*/REPORT.md` (v1 superseded: `exp-b/`) |
| SFPE closed-form verification (v2, U10 hydraulic mode) | **ALL FOUR PASS**: T_drain **84.6 s** [84.59, 84.63] in 72.6–98.3; F̂s **1.30** [1.300, 1.300] in 1.0–1.4 (1.2–1.3 target holds); v̂_free **1.24** [1.22, 1.26] in 1.19–1.34; T_total **85.6 s** [85.55, 85.71] in 73.5–99.5. Engine mechanisms (U10 speed–density coupling + exit service rate) with handbook parameters (flow 1.17 P/s, speed 1.15 m/s) — a verification that the implementation reproduces the closed form | `exp-c-v2/REPORT.md` + `metrics.json` (n=30; superseded v1 ×6.6/×8.7 FAILs: `exp-c/REPORT.md`) |
| Docking parity (primary metric, total egress time) | **TOST ±15%: PASS** (Δ = −35.15 s = −8.43%, 90% CI [−36.12, −34.18]); **KS: D = 1.00, p = 1.7×10⁻¹⁷ → reject**; verdict **partial docking with documented differences** | `exp-d/stats.json`, `exp-d/REPORT.md` (n=30+30) |
| Percolation midpoint offset Δp_mid (IntelliSim − NetLogo) | **0.0046** (IS 0.5909, NL 0.5956; both flank theory p_c = 0.5927) ≤ 0.02 → **PASS**; per-density KS non-rejections (BH) **17/17** | `exp-f/stats.json` (17 points × 30 reps × 2 tools) |
| SIR final-size deviation vs analytic | **magnitude 0/3 within ±0.15** (\|z−mean\| 0.46 / 0.71 / 0.49), **direction 3/3 PASS**; epiDEM docking KS non-reject **1/3**, TOST **0/3** → **quantitative docking not achieved** (D37) | `exp-g/stats.json` (3 points × 30 reps × 2 tools) |
| Archetype vs individual strategy cost ratio (measured) | **27.3× fewer API calls** (18.8 vs 512.4 per run), **2.4× cheaper** ($0.0569 vs $0.1352), **2.2× fewer tokens**; grouping factor **40.4 members/call** vs 0.96 | `exp-e/stats.json`, `exp-e/REPORT.md` |
| Cost model validation (the headline result) | **N×F / A×F confirmed: 4/4 core strategies within ±10%** of the attrition-corrected prediction (ratios 0.99 / 0.92 / 1.04 / 1.04); A2/A1 = 1.81 ≈ 2× | `exp-e/stats.json` verdicts C1/C3 |
| Campaign LLM spend (the two levels reported in the article) | **≈ $8.01 list price** (4 093 requests, 15.33M input / 156k output tok, 5 models) | engine accounting cross-checked against the vendor usage export (not included in this archive) |
| Metasystem artifacts retained (D20) | **60 chats, 61 models, 1 180 simulations, 1 098 runs** — nothing deleted, verified against the live database 2026-07-25 (0 ghosts) | `results/ARTIFACTS.md` summary counts (these supersede the pre-2026-07-25 figures 30/1 129/1 077 — registry bookkeeping gaps, no data loss; D44) |

## Abstract-grade selections (§6 says the 150–200-word cap forces 2–3)

Recommended trio, one per research question, all PASS-flavored but honest:

1. **Creation speed (RQ2):** natural language → runnable emergency simulation in a median of
   **2.6 min** at **≈$0.013** per generated model, 5/5 attempts structurally valid.
2. **Cost model (RQ3):** the N×F / A×F consultation model is confirmed within **±10%** across
   four strategies; archetype grouping delivers the behavioral spread at **1/27 the API calls**
   of per-agent decisions.
3. **Adequacy (RQ1):** quantitative docking against a third-party NetLogo percolation model
   passes (**Δp_mid = 0.0046**, KS 17/17), and the SFPE hydraulic hand calculation is
   reproduced end to end (**all four bands PASS** on the U10 hydraulic engine, drain 84.6 s
   in 72.6–98.3 s).

## Numbers the article must NOT claim

- **SFPE is verification, not independent validation (v2).** All four criteria PASS, but the
  claim must be framed honestly: the engine implements the hydraulic mechanisms and the model
  supplies handbook parameters (service rate 1.17 P/s, walking speed 1.15 m/s), so the
  comparison verifies that the implementation reproduces the closed form — do NOT present it
  as an emergent, parameter-free prediction of the SFPE numbers. The old "×6.6 too fast"
  numbers belong to the superseded v1 engine and may be cited only as the prior state.
- **No distributional equivalence for EXP-D.** KS rejects (D=1.00); TOST establishes
  *mean* equivalence only. Baselines §8: "KS fail-to-reject alone is never equivalence" —
  and here KS does not even fail to reject.
- **No SIR quantitative parity.** 0/3 points equivalent; the divergence is traced to
  transmission construction + initial-seed mismatch (D37), not tuned away.
- **No EXP-A per-attempt token/$ figures.** The app persists no per-message usage for
  model-generation chats (A3 accounting gap). The ≈$0.013/model figure above comes from
  EXP-D/F/G generation calls, where chat-level usage *was* captured — cite it as such.
- **No RiMEA "5/5".** Three pass outright; T5 and T10 fail as pre-registered.
