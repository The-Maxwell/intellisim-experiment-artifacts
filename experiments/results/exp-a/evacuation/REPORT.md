# EXP-A — Level-1 generation benchmark (evacuation) — REPORT

Protocol: `experiments/30-evacuation/31-generation-protocol.md`. Date: 2026-07-18.
Generation LLM: OpenAI gpt-4.1 (D3), driven through the real web UI via Playwright browser automation (D8).
**Clean pre-registered N=5 battery = attempts 5–9** on frozen core `feature/experiment-enablers`
@ `0e69b09` (U1–U8). Attempts 1–4 were pre-fix engine-enabler iterations (D24/D25/D26),
retained as evidence and reported in §4 — never counted toward the criteria.

## 1. Per-attempt results (clean battery)

| Attempt | Turn-1 score | Refinements | Outcome | time_to_model_s | time_to_runnable_s | total_time_s | Smoke evacuated/300 steps |
|---|---|---|---|---|---|---|---|
| 5 | 15/16 | 1 (door width, template 2, after smoke 1) | success | 81.5 | 508.7 | 611.5 | 91/100 by step 12 (then 9 wedged) |
| 6 | 15/16 | 0 | success | 75.6 | 141.8 | 292.5 | 25/100 (slow drain) |
| 7 | 15/16 | 0 | success | 94.8 | 166.1 | 253.2 | 18/100 (slow drain) |
| 8 | 15/16 | 0 | success | 72.3 | 147.7 | 232.4 | 24/100 (slow drain) |
| 9 | 13/16 | 0 | success | 87.8 | 157.9 | 289.9 | 11/100 (narrowest door) |

Stage medians (s): draft_ready 41.2 (min 36.1, max 45.4); time_to_model 81.5 (72.3–94.8);
time_to_runnable 157.9 (141.8–508.7); total 289.9 (232.4–611.5).
Draft fidelity: median 15/16 (min 13, max 15). Dialogue turns: median 1 (1–2).

## 2. Pre-registered criteria verdicts

| # | Criterion | Verdict |
|---|---|---|
| A1 | ≥4/5 attempts reach a valid runnable model within ≤6 refinement iterations | **PASS — 5/5** (refinements used: 1,0,0,0,0) |
| A2 | Median time-to-runnable ≤ 30 min | **PASS — 2.6 min** (max 8.5 min) |
| A3 | Reported: $ per model, tokens, iteration distribution | tokens/$ **not recoverable from the app**: per-message LLM usage is not persisted for model-generation chats (accounting gap logged as an engineering finding; run-level `Simulation.TokenUsage` covers only Level-2/3). Iterations: {0 refinements ×4, 1 ×1} |

Literature comparison (register keys; report side-by-side, design differences noted):
[EpidemIQs2025] ~20 min/$1.57 vs ~38.4 human-hours; [Modelica2025] 40–60% effort reduction;
[Fachada2025] success-rate template; methodology precedent [MDD-ABM2020]. IntelliSim evacuation:
median 2.6 min to a runnable simulation, 5/5 structural success — same order as EpidemIQs'
generation phase, on a UI-interactive (not batch) workflow. Full comparison table in Phase 4.

## 3. What every clean attempt authored unprompted (U7/U8 live evidence)

- `collision_mode: block` with filled wall segments and NO room-covering floor shape — 5/5;
- `termination {population, eq, 0, visitor}` — 5/5 (also pre-fix attempt 4: 6 consecutive);
- passable door as an **unfilled shape in a wall gap** + `position in` removal rule — 5/5;
- 100 visitors, random placement, goal-directed `move_toward` — 5/5;
- remaining/left tracking widgets — 5/5 present (semantics fully correct in 4/5; attempt 9's
  left-count source is broken — counts a property over live agents after removal).

## 4. Engineering findings (pre-fix attempts 1–4 + battery observations)

1. **U6/U6b (from attempts 1–2):** envelope type strictness killed whole drafts on one
   fractional/string token; fixed with tolerant scalars + fail-soft decode (core `b29a8c1`, `a62d30d`).
2. **U7 (attempt 3):** termination & collision were engine-present but not Level-1-authorable;
   the LLM invented an inoperative custom-action stop rule; merge is upsert-only (no delete) and
   its display message falsely claimed removal; disabled rules blocked readiness. Fixed (`e5f23a1`).
3. **U8 (attempt 4):** `fill` was visual-only (the LLM's unfilled door stayed solid — twice) and
   `position in` was a silent always-false no-op that validation missed. Fixed (`0e69b09`);
   attempt 4 also demonstrated the structural-vs-behavioral validation gap: a 15/16 draft with a
   0-evacuation run.
4. **Behavioral variance under one prompt:** smoke evacuation fractions 91/25/18/24/11 per 300
   steps across seeds/attempts — door-width quantization (1.0–4 m for the asked 1.2 m; grid
   granularity is the LLM's choice) and wall-edge touch-eviction (a ≤2-cell opening is
   effectively ≤1 cell) dominate flow; straggler wedging under the default collision `revert`
   policy prevents full egress. All three go to Phase-2 calibration (U5 `best_effort` +
   reference-model geometry freeze), which was always the plan (STATUS Phase-2 rows).
5. **Token-accounting gap:** parse-failed AND successful model-generation turns persist no
   per-message usage — A3's cost column is unrecoverable post-hoc from the app alone.

## 5. Reference-model candidate (protocol §6)

Best-scoring attempt: a tie at 15/16 → **attempt 7** is the freeze candidate (richest correct
architecture: declared `evacuated_count` global + increment-on-exit + fully-correct widgets), with
attempt 5's post-refinement geometry as the door-width donor. The as-built reference model (with
minimal manual edits, each listed) is recorded in `30-model-spec.md` §10 during the calibration
step, per protocol.

## 6. Deviations

- D24/D25/D26: three engine-enabler iterations before the clean battery (attempts 1–4 superseded).
- Stage stamps: `valid_save` = API-confirmed threshold-passing draft (UI Save deliberately not
  pressed — the front's model PUT does not round-trip `termination`, the documented footgun);
  attempt 5's `sim_generated` stamps the FINAL runnable sim (post-refinement), the pre-refinement
  sim's timing lives in its notes. UI-polling lag ≤ ~12 s on stage stamps (protocol §7 allows).
- Smoke runs used steps=300 at the default 100 ms step delay (protocol suggested ~50 steps
  suffice; the longer window doubles as calibration evidence).
