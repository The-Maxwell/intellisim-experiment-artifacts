# EXP-A — Level-1 generation benchmark (evacuation instance; procedure template for all scenarios)

> **Purpose.** Measure how fast, cheap, and reliably the metasystem turns a natural-language description into a valid, runnable evacuation model — through the **real web UI**, timed as a user experiences it (D8). This doc is also the **procedure template** reused by the wildfire ([`../40-wildfire/41-protocol.md`](../40-wildfire/41-protocol.md) Part 1) and epidemic ([`../50-epidemic/51-protocol.md`](../50-epidemic/51-protocol.md) Part 1) instances, which supply their own prompts + checklists.

**Requires:** running stack + provider (RUNBOOK §1), Playwright browser automation, generation LLM **gpt-4.1** (D3). No engine upgrades strictly required (U-series needed later for the experiment batteries, not for generation itself).
**Related:** [`30-model-spec.md`](30-model-spec.md) (reference the generated model must match); metrics comparators baselines §9; harness `timings.json` schema [`../../harness/20-harness-spec.md`](../../harness/20-harness-spec.md) §9.
**Deviations must be logged in `DECISIONS.md`.**

---

## 1. Design

- **Unit:** one *generation attempt* = one fresh chat/model from a clean slate (no reuse of prior context), driven through the UI.
- **N = 5 attempts** for the evacuation scenario (plus 5 wildfire + 5 epidemic in their protocols = 15 total campaign-wide).
- The attempt runs until the model passes the **fidelity checklist** at threshold and saves valid (422-free), or until the **iteration cap** (6 refinement turns) — whichever first.
- Everything is data: failed attempts, refinement counts, and misgenerations are *results*, not embarrassments (structural-validation evidence for the article).

## 2. Verbatim NL prompts (pre-registered)

**Initial prompt (evacuation / V2):**

> We need a simulation of an emergency evacuation of a single-storey exhibition hall. The hall is a square room approximately 15 by 15 meters, enclosed by walls, with one exit door 1.2 meters wide in the middle of the east wall. At the start of the simulation, 100 visitors are distributed randomly across the hall. From the very first moment, every visitor walks toward the exit door at a normal walking pace of about 1.3 meters per second and leaves the building through the door. People cannot walk through walls or through each other, so a crowd and a queue should form at the door. A visitor who passes through the door has left the building and must be removed from the simulation. The simulation should stop when everyone has left. Track over time how many people remain inside and how many have left.

**Refinement templates** (used verbatim with the blank filled; each use = 1 iteration):

1. *Missing element:* "The model is missing {element}. Please add it: {requirement restated in one sentence from the initial prompt}."
2. *Parameter fix:* "Please change {parameter} to exactly {value} (for example: door width exactly 1.2 meters; exactly 100 visitors; walking speed 1.3 m/s)."

Rules of engagement: no engine jargon in prompts (no mention of archetypes, rules, conditions, collision modes — the metasystem must translate domain language itself); no manual editor fixes during the attempt (manual edits only after the attempt is scored, when freezing the reference model); prompts in English (article language).

## 3. Procedure per attempt (Playwright-driven)

0. Preconditions: stack healthy (RUNBOOK §1 checks), provider connected (`GET /llms` lists gpt-4.1), Playwright at http://localhost:3000, logged in as dev-user.
1. **Create model from NL**: new model with the initial message (generation target gpt-4.1) — timestamp **`prompt_sent`** at submit.
2. Wait for async generation to complete (SSE-driven UI state) — timestamp **`draft_ready`**.
3. **Inspect** the generated model against the fidelity checklist (§4): score silently, screenshot key tabs (environment canvas, agents, rules).
4. If deficiencies and iterations < 6: send one refinement message; back to 2 (each turn recorded).
5. When checklist threshold met: save; confirm 422-free — timestamp **`valid_save`**.
6. **Create simulation** from the model; run generation (seeded) — timestamp **`sim_generated`**.
7. **Smoke run**: start; confirm agents move toward the door and removals occur (~50 steps is enough) — timestamp **`smoke_run_done`**. Stop.
8. Export artifacts (see §6) and write `timings.json` (harness schema: stages, dialogue_turns, tokens {prompt, completion, reasoning, total} from the app's token accounting, cost estimate, notes).

Naming: `exp-A-evac-attempt-<n>` for chats/models/sims (RUNBOOK §3).

## 4. Fidelity checklist (evacuation; score 0–2 each, max 16)

| # | Element | 2 | 1 | 0 |
|---|---|---|---|---|
| 1 | Walls + single 1.2 m east door geometry | correct | door present but wrong width/side | missing/no walls |
| 2 | Occupant archetype with walking speed ≈1.3 m/s | correct | speed absent/implausible | no occupant archetype |
| 3 | Count = 100, random placement | both | one of two | neither |
| 4 | Move-toward-exit behavior | goal-directed to door | movement exists but not goal-directed | no movement |
| 5 | Exit removal ("left the building") | removal at door | evacuated flag only | nothing |
| 6 | Termination when empty | present | wrong condition | absent |
| 7 | Collision/impenetrability enabled | block + bodies | partial | none |
| 8 | Tracking of remaining/left counts | widget/series present | derivable only | absent |

**Valid-model threshold:** total ≥ 13 **and** no item scored 0 **and** saves 422-free. (Item 6 depends on U2 existing at attempt time; if U2 not yet merged, item 6 is scored on intent — e.g., a stated stop condition — and noted.)

## 5. Metrics & pre-registered success criteria

Per attempt: stage durations (prompt→draft, draft→valid, total-to-runnable = `sim_generated` − `prompt_sent`), dialogue turns (initial + refinements), tokens (prompt/completion/reasoning) and $ estimate, fidelity score trajectory per iteration, structural validity (422 count), final checklist score. Aggregate: median + min–max over 5 attempts; success rate.

| # | Criterion (pre-registered) |
|---|---|
| A1 | ≥ 4/5 attempts reach a valid runnable model within ≤ 6 refinement iterations |
| A2 | Median time-to-runnable ≤ 30 min |
| A3 | (reported, no bar) median $ per model; token totals; iterations distribution |

Comparison table rows (report side-by-side, honestly noting design differences): [EpidemIQs2025] ~20 min / ~$1.57 vs ~38.4 human-hours; [Modelica2025] 40–60% effort reduction; [Fachada2025] success-rate reporting template; methodology precedent [MDD-ABM2020]. Optional secondary baseline (D6): author-timed manual build of V2 in the IntelliSim editor (and optionally NetLogo), same checklist bar — if performed, report as illustrative n=1.

## 6. Outputs

```
results/exp-a/evacuation/attempt-<n>/
  timings.json          (harness schema §9)
  model.json            (saved model snapshot via API)
  chat.md               (full dialogue transcript, copied verbatim)
  screenshots/          (per-stage UI captures — also article figure candidates, F4)
  scoring.md            (fidelity checklist per iteration)
results/exp-a/evacuation/REPORT.md   (per-attempt table, aggregates, criteria verdicts, literature comparison)
```

The **frozen reference model** = best-scoring attempt + minimal manual refinement (every edit listed) → recorded in [`30-model-spec.md`](30-model-spec.md) §10 as-built; its JSON snapshot is the base for all EXP-B/C/D/E work.

## 7. Abort & validity notes

- Abort an attempt (and don't count it against A1; log it) only for infrastructure failure (provider down, stack crash) — never for poor generation quality.
- Timing validity: stage timestamps come from UI-visible state transitions (submit click; generation-complete indicator; save toast; run start), captured at Playwright action time; systematic UI-polling lag (≤ a few seconds) is negligible at minute scale — state this in the report.
- LLM nondeterminism across attempts is the *point* of N=5 (spread reported, not hidden).
