# Metasystem Artifact Registry — everything created during the experiments

> **Rule (D20, RUNBOOK §3):** every entity created in the IntelliSim metasystem during the campaign — chats, models, simulations (incl. per-rep duplicates), runs, analyses, **including failed or rejected generation attempts** — is logged here and is **never deleted** for the campaign's whole duration through publication. Update this file in the same work item that creates the entity (the harness appends rows automatically for entities it creates; Playwright/manual sessions add theirs by hand). This registry is part of the final documentation: it states, by name, what was created in the metasystem to produce the article's evidence.

Naming convention: `exp-<EXPID>-…` prefix (RUNBOOK §3). Status values: `active` (in use / will be reused), `final` (frozen evidence, referenced by a REPORT), `superseded` (kept, but replaced by a later attempt — say by what).

> **FINALIZED 2026-07-25 (Phase 4).** Every table below has been reconciled against the live
> metasystem database and closes exactly: **60 chats · 61 models · 1 180 simulations · 1 098 runs ·
> 12 analyses**, with **zero ghosts** (nothing created was ever deleted — D20 holds with no
> exceptions). See [Summary counts](#summary-counts--final-verified-against-the-live-metasystem-database-2026-07-25)
> for the verification method, the 51 late-registered simulations, the 44 corrected run cells, and
> the reproducibility statement drafted from these numbers. The `Runs` column means *runs executed*;
> a cell reading `none (…)` records a simulation that exists but never ran.

## Chats

| Date | Experiment | Name | Metasystem ID | Purpose / provenance | Status |
|---|---|---|---|---|---|
| 2026-07-18 | exp-A (evacuation) | exp-A-evac-attempt-1 | 6a5b8c0ac1ff0f92f913d9f2 | companion chat of model exp-A-evac-attempt-1 (gpt-4.1); 3 turns, ALL generation-failed at envelope parse (pre-U6 defect, D24) | superseded |
| 2026-07-18 | exp-A (evacuation) | exp-A-evac-attempt-2 | 6a5b91b030a185760e6eeac4 | companion chat of model exp-A-evac-attempt-2 (gpt-4.1); 1 turn, generation-failed at envelope parse (string-into-bool, pre-U6b defect, D24) | superseded |
| 2026-07-18 | exp-A (evacuation) | exp-A-evac-attempt-3 | 6a5b955188475a807a81e24f | companion chat of model exp-A-evac-attempt-3 (gpt-4.1); 5 turns — turn 1 valid rich draft (U6/U6b verified), stop-condition refinement exposed pre-U7 seam gaps (D25) | superseded |
| 2026-07-18 | exp-A (evacuation) | exp-A-evac-attempt-4 | 6a5b9aded9507bd82351438b | companion chat of model exp-A-evac-attempt-4 (gpt-4.1); 3 turns — turn 1 scored 15/16 (U7 verified), refinements hit the pre-U8 passable-door dead end (D26) | superseded |
| 2026-07-18 | exp-A (evacuation) | exp-A-evac-attempt-5 | 6a5ba01135e9bbebcf3f4741 | companion chat of model exp-A-evac-attempt-5 (gpt-4.1); 2 turns — clean battery #1, SUCCESS | final |
| 2026-07-18 | exp-A (evacuation) | exp-A-evac-attempt-6 | 6a5ba33f35e9bbebcf3fd8b0 | companion chat of model exp-A-evac-attempt-6 (gpt-4.1); 1 turn — clean battery #2, SUCCESS zero refinements | final |
| 2026-07-18 | exp-A (evacuation) | exp-A-evac-attempt-7 | 6a5ba4f235e9bbebcf40392d | companion chat of model exp-A-evac-attempt-7 (gpt-4.1); 1 turn — clean battery #3, SUCCESS zero refinements | final |
| 2026-07-18 | exp-A (evacuation) | exp-A-evac-attempt-8 | 6a5ba69c35e9bbebcf40a1e5 | companion chat of model exp-A-evac-attempt-8 (gpt-4.1); 1 turn — clean battery #4, SUCCESS zero refinements | final |
| 2026-07-18 | exp-A (evacuation) | exp-A-evac-attempt-9 | 6a5ba82035e9bbebcf4103a8 | companion chat of model exp-A-evac-attempt-9 (gpt-4.1); 1 turn — clean battery #5, SUCCESS zero refinements | final |
| 2026-07-18 | exp-evac reference | exp-evac-V2-reference | 6a5bb24f06d0910a77424b0d | companion chat cloned by model duplication (unused — reference model is hand-frozen, D27) | active |
| 2026-07-18 | exp-B1 (RiMEA T1) | exp-B1-corridor | 6a5bb6dec44d001ef3a30eeb | companion chat cloned by model duplication (unused) | active |
| 2026-07-18 | exp-B5 (RiMEA T5) | exp-B5-reaction-room | 6a5bb7e5c44d001ef3a31739 | companion chat cloned by model duplication (unused) | active |
| 2026-07-18 | exp-B6 (RiMEA T6) | exp-B6-corner | 6a5bb936c44d001ef3a52516 | companion chat cloned by model duplication (unused) | active |
| 2026-07-18 | exp-B7 (RiMEA T7) | exp-B7-speeds | 6a5bb9f2c44d001ef3a6093e | companion chat cloned by model duplication (unused) | active |
| 2026-07-18 | exp-B10 (RiMEA T10) | exp-B10-exits | 6a5bbb7bc44d001ef3ab5f91 | companion chat cloned by model duplication (unused) | active |
| 2026-07-18 | exp-C (SFPE, best_effort rerun) | exp-C-be-room100 | 6a5bc174c44d001ef3ad7884 | companion chat cloned by model duplication (unused) | active |
| 2026-07-18 | exp-B12 (RiMEA T12 stretch) | exp-B12-bottleneck | 6a5bc236c44d001ef3af6849 | companion chat cloned by model duplication (unused) | active |
| 2026-07-18 | exp-B13 (RiMEA T13 stretch) | exp-B13-stair | 6a5bc2e9c44d001ef3b2557f | companion chat cloned by model duplication (unused) | active |
| 2026-07-18 | exp-B4 (RiMEA T4 stretch) | exp-B4-flow | 6a5bc3b6c44d001ef3b60fb3 | companion chat cloned by model duplication (unused) | active |
| 2026-07-21 | EXP-D | exp-D-bne-corridor (companion) | 6a5fb7898318dd0f491888b9 | Path A turn-1 generation chat (gpt-4.1), prompt in results/exp-d/intellisim/generation/prompt.md | active |
| 2026-07-22 | EXP-F | exp-F-fire-attempt-1 (companion) | 6a60fe7cff82d466bfada46d | Part-1 attempt 1 (gpt-4.1, D33) | active |
| 2026-07-22 | EXP-F | exp-F-fire-attempt-2 (companion) | 6a60ff5cff82d466bfb4bdc0 | Part-1 attempt 2 (gpt-4.1, D33) | active |
| 2026-07-22 | EXP-F | exp-F-fire-attempt-3 (companion) | 6a60ff9fff82d466bfb7005e | Part-1 attempt 3 (gpt-4.1, D33) | active |
| 2026-07-22 | EXP-F | exp-F-fire-attempt-4 (companion) | 6a60ffe2ff82d466bfb898c5 | Part-1 attempt 4 (gpt-4.1, D33) | active |
| 2026-07-22 | EXP-F | exp-F-fire-attempt-5 (companion) | 6a61003aff82d466bfbbb9e7 | Part-1 attempt 5 (gpt-4.1, D33) | active |
| 2026-07-22 | EXP-G | exp-G-sir-attempt-1 (companion) | 6a610df2ff82d466bf1af205 | Part-1 attempt 1 (gpt-4.1, D33) | active |
| 2026-07-22 | EXP-G | exp-G-sir-attempt-2 (companion) | 6a610e23ff82d466bf1cc3ff | Part-1 attempt 2 (gpt-4.1, D33) | active |
| 2026-07-22 | EXP-G | exp-G-sir-attempt-3 (companion) | 6a610e3eff82d466bf1d8fdf | Part-1 attempt 3 (gpt-4.1, D33) | active |
| 2026-07-22 | EXP-G | exp-G-sir-attempt-4 (companion) | 6a610e59ff82d466bf1e346f | Part-1 attempt 4 (gpt-4.1, D33) | active |
| 2026-07-22 | EXP-G | exp-G-sir-attempt-5 (companion) | 6a610e6dff82d466bf1f09be | Part-1 attempt 5 (gpt-4.1, D33) | active |
| 2026-07-21 | EXP-D | exp-D-bne-corridor-n600 (companion) | 6a5fbda78318dd0f492f61f4 | companion chat cloned with model `exp-D-bne-corridor-n600` by model duplication (unused) | active |
| 2026-07-21 | EXP-D | exp-D-E1-heterospeed (companion) | 6a5fbdf38318dd0f49308d39 | companion chat cloned with model `exp-D-E1-heterospeed` by model duplication (unused) | active |
| 2026-07-22 | EXP-F | exp-F-fire-reference (companion) | 6a610132ff82d466bfc3c953 | companion chat cloned with model `exp-F-fire-reference` by model duplication (unused) | active |
| 2026-07-22 | EXP-F | exp-F-completeness-gate (companion) | 6a6101f0ff82d466bfc892a2 | companion chat cloned with model `exp-F-completeness-gate` by model duplication (unused) | active |
| 2026-07-22 | EXP-F | exp-F-fire-reference-61 (companion) | 6a61096cff82d466bffc5106 | companion chat of model `exp-F-fire-reference-61` | active |
| 2026-07-22 | EXP-G | exp-G-sir-reference (companion) | 6a610f08ff82d466bf2307b8 | companion chat cloned with model `exp-G-sir-reference` by model duplication (unused) | active |
| 2026-07-22 | EXP-G | exp-G-calib-b0.05-model (companion) | 6a610f62ff82d466bf26134c | companion chat cloned with model `exp-G-calib-b0.05-model` by model duplication (unused) | active |
| 2026-07-22 | EXP-G | exp-G-calib-b0.1-model (companion) | 6a610f6eff82d466bf26a14f | companion chat cloned with model `exp-G-calib-b0.1-model` by model duplication (unused) | active |
| 2026-07-22 | EXP-G | exp-G-calib-b0.15-model (companion) | 6a610f7cff82d466bf2774ff | companion chat cloned with model `exp-G-calib-b0.15-model` by model duplication (unused) | active |
| 2026-07-22 | EXP-G | exp-G-calib-b0.2-model (companion) | 6a610fa7ff82d466bf298bad | companion chat cloned with model `exp-G-calib-b0.2-model` by model duplication (unused) | active |
| 2026-07-22 | EXP-G | exp-G-calib-b0.3-model (companion) | 6a610fbcff82d466bf2a9d31 | companion chat cloned with model `exp-G-calib-b0.3-model` by model duplication (unused) | active |
| 2026-07-22 | EXP-G | exp-G-calib-b0.5-model (companion) | 6a610fddff82d466bf2c8de3 | companion chat cloned with model `exp-G-calib-b0.5-model` by model duplication (unused) | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.08-model (companion) | 6a611043ff82d466bf316676 | companion chat cloned with model `exp-G-r0-b0.08-model` by model duplication (unused) | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.12-model (companion) | 6a6110ffff82d466bf390b06 | companion chat cloned with model `exp-G-r0-b0.12-model` by model duplication (unused) | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.18-model (companion) | 6a611193ff82d466bf409273 | companion chat cloned with model `exp-G-r0-b0.18-model` by model duplication (unused) | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.25-model (companion) | 6a61123dff82d466bf484591 | companion chat cloned with model `exp-G-r0-b0.25-model` by model duplication (unused) | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.35-model (companion) | 6a6112edff82d466bf5034ee | companion chat cloned with model `exp-G-r0-b0.35-model` by model duplication (unused) | active |
| 2026-07-22 | EXP-G | exp-G-lo-b0.145-model (companion) | 6a61141eff82d466bf598dfa | companion chat cloned with model `exp-G-lo-b0.145-model` by model duplication (unused) | active |
| 2026-07-24 | EXP-G | exp-G-lo-b0.145-model (companion) | 6a636b144ccaa6983aa6eae4 | companion chat cloned with model `exp-G-lo-b0.145-model` by model duplication (unused) | active |
| 2026-07-24 | EXP-G | exp-G-med-b0.18-model (companion) | 6a636be44ccaa6983aafedd1 | companion chat cloned with model `exp-G-med-b0.18-model` by model duplication (unused) | active |
| 2026-07-24 | EXP-G | exp-G-hi-b0.35-model (companion) | 6a636cb44ccaa6983ab8668e | companion chat cloned with model `exp-G-hi-b0.35-model` by model duplication (unused) | active |
| 2026-07-24 | EXP-G | exp-G-determinism-base-model (companion) | 6a637ad14ccaa6983ac7c453 | companion chat cloned with model `exp-G-determinism-base-model` by model duplication (unused) | active |
| 2026-07-24 | EXP-E | exp-E-decision (companion) | 6a637f334ccaa6983ac7ea0a | companion chat of model `exp-E-decision` | active |
| 2026-07-24 | EXP-E | exp-E-individual (companion) | 6a637f334ccaa6983ac7ea0e | companion chat of model `exp-E-individual` | active |
| 2026-07-24 | EXP-E | exp-E-A2 (orphan, superseded) (companion) | 6a637f334ccaa6983ac7ea12 | companion chat of model `exp-E-A2 (orphan, superseded)` | active |
| 2026-07-24 | EXP-E | exp-E-A2 (companion) | 6a637f794ccaa6983ac7ea16 | companion chat of model `exp-E-A2` | active |
| 2026-07-24 | EXP-E | exp-E-hybrid (companion) | 6a6384aa4ccaa6983ac8a6bd | companion chat of model `exp-E-hybrid` | active |
| 2026-07-24 | EXP-E | exp-E-archetype_full (companion) | 6a638f404ccaa6983ac92d28 | companion chat of model `exp-E-archetype_full` | active |
| 2026-07-24 | EXP-D | exp-D-E2-decision (companion) | 6a63aa764ccaa6983ac98338 | companion chat of model `exp-D-E2-decision` | active |
| 2026-07-24 | EXP-D | exp-D-E2-ref-rules-n60 (companion) | 6a63b1824ccaa6983acc495e | companion chat of model `exp-D-E2-ref-rules-n60` | active |
| 2026-08-03 | EXP-C-v2 | exp-C-v2-room100 (companion) | 6a70f047b89eb8c667ee539f | cloned by model duplicate of 6a5bb24f06d0910a77424b0c | active |

## Models

| Date | Experiment | Name | Metasystem ID | Provenance (generation attempt #, source chat, duplicate-of, manual edits?) | Status |
|---|---|---|---|---|---|
| 2026-07-18 | exp-smoke | exp-smoke-walker | 6a5b850bc1ff0f92f913d268 | hand-built by harness smoke_setup (rules-only random walkers) | active |
| 2026-07-18 | exp-A (evacuation) | exp-A-evac-attempt-1 | 6a5b8c0ac1ff0f92f913d9f1 | created via UI "New model with LLM" (attempt 1, gpt-4.1, spatial); EMPTY draft — all 3 generation turns parse-failed (pre-U6 evidence, D24); evidence in `exp-a/evacuation/attempt-1/` | superseded |
| 2026-07-18 | exp-A (evacuation) | exp-A-evac-attempt-2 | 6a5b91b030a185760e6eeac3 | created via UI "New model with LLM" (attempt 2, gpt-4.1, spatial); EMPTY draft — turn 1 parse-failed on string-into-bool (pre-U6b evidence, D24); evidence in `exp-a/evacuation/attempt-2/` | superseded |
| 2026-07-18 | exp-A (evacuation) | exp-A-evac-attempt-3 | 6a5b955188475a807a81e24e | created via UI "New model with LLM" (attempt 3, gpt-4.1, spatial); VALID rich draft turn 1 (30×30 @ 0.5 m/cell, walls+door, 100 visitors, 4→5 rules, 2 widgets) — attempt cut pre-U7 (D25); evidence in `exp-a/evacuation/attempt-3/` | superseded |
| 2026-07-18 | exp-A (evacuation) | exp-A-evac-attempt-4 | 6a5b9aded9507bd82351438a | created via UI "New model with LLM" (attempt 4, gpt-4.1, spatial); turn-1 draft 15/16 incl. LLM-authored collision block + termination (U7 verified live); cut pre-U8 (D26); evidence in `exp-a/evacuation/attempt-4/` | superseded |
| 2026-07-18 | exp-A (evacuation) | exp-A-evac-attempt-5 | 6a5ba01135e9bbebcf3f4740 | created via UI "New model with LLM" (clean battery #1, gpt-4.1, spatial); turn-1 15/16 with native U8 door pattern; 1 behavioral refinement (door width); SUCCESS; evidence in `exp-a/evacuation/attempt-5/` | final |
| 2026-07-18 | exp-A (evacuation) | exp-A-evac-attempt-6 | 6a5ba33f35e9bbebcf3fd8af | created via UI "New model with LLM" (clean battery #2, gpt-4.1, spatial); turn-1 15/16, zero refinements, door 4 m over-wide; SUCCESS; evidence in `exp-a/evacuation/attempt-6/` | final |
| 2026-07-18 | exp-A (evacuation) | exp-A-evac-attempt-7 | 6a5ba4f235e9bbebcf40392c | created via UI "New model with LLM" (clean battery #3, gpt-4.1, spatial); turn-1 15/16 incl. declared evacuated_count global + increment architecture; SUCCESS; evidence in `exp-a/evacuation/attempt-7/` | final |
| 2026-07-18 | exp-A (evacuation) | exp-A-evac-attempt-8 | 6a5ba69c35e9bbebcf40a1e4 | created via UI "New model with LLM" (clean battery #4, gpt-4.1, spatial); turn-1 15/16, zero refinements; SUCCESS; evidence in `exp-a/evacuation/attempt-8/` | final |
| 2026-07-18 | exp-A (evacuation) | exp-A-evac-attempt-9 | 6a5ba82035e9bbebcf4103a7 | created via UI "New model with LLM" (clean battery #5, gpt-4.1, spatial); turn-1 13/16 at threshold, zero refinements; SUCCESS; evidence in `exp-a/evacuation/attempt-9/` | final |
| 2026-07-18 | exp-evac reference | exp-evac-V2-reference | 6a5bb24f06d0910a77424b0c | duplicate of exp-A-evac-attempt-7 + manual V2 as-built edits (30-model-spec.md §10, D27); FROZEN base for EXP-B/C/D/E | active |
| 2026-07-18 | exp-B1 (RiMEA T1) | exp-B1-corridor | 6a5bb6dec44d001ef3a30eea | duplicate of exp-evac-V2-reference + V1 edits (103x7 corridor, start marker, exit zone) | active |
| 2026-07-18 | exp-B5 (RiMEA T5) | exp-B5-reaction-room | 6a5bb7e5c44d001ef3a31738 | duplicate of exp-evac-V2-reference + V3 edits (22x15 room, reaction_left uniform[34,333] gen-sampled, countdown rule) | active |
| 2026-07-18 | exp-B6 (RiMEA T6) | exp-B6-corner | 6a5bb936c44d001ef3a52515 | duplicate of exp-evac-V2-reference + V4 edits (L-corridor 5 cells wide, 2-stage waypoint routing) | active |
| 2026-07-18 | exp-B7 (RiMEA T7) | exp-B7-speeds | 6a5bb9f2c44d001ef3a6093d | duplicate of exp-evac-V2-reference + V5 edits (5 speed-class archetypes x 10, corridor 103x12) | active |
| 2026-07-18 | exp-B10 (RiMEA T10) | exp-B10-exits | 6a5bbb7bc44d001ef3ab5f90 | duplicate of exp-evac-V2-reference + V6 edits (two archetypes 12/11 with opposite assigned exits) | active |
| 2026-07-18 | exp-C (SFPE, best_effort rerun) | exp-C-be-room100 | 6a5bc174c44d001ef3ad7883 | duplicate of exp-evac-V2-reference + U5 best_effort config (D30); frozen reference untouched | active |
| 2026-07-18 | exp-B12 (RiMEA T12 stretch) | exp-B12-bottleneck | 6a5bc236c44d001ef3af6848 | duplicate of exp-evac-V2-reference + V7 edits (two rooms + corridor, 150 persons) | active |
| 2026-07-18 | exp-B13 (RiMEA T13 stretch) | exp-B13-stair | 6a5bc2e9c44d001ef3b2557e | duplicate of exp-evac-V2-reference + V8 edits (room + corridor + low-speed stair zone) | active |
| 2026-07-18 | exp-B4 (RiMEA T4 stretch) | exp-B4-flow | 6a5bc3b6c44d001ef3b60fb2 | duplicate of exp-evac-V2-reference + V9 edits (holding room + 4 m opening; N mutated 50/150/300 between batteries) | active |
| 2026-07-21 | EXP-D | exp-D-bne-corridor | 6a5fb7898318dd0f491888b8 | Level-1 gen turn 1 (gpt-4.1) + logged edits E1-E5 (edit-log.json); docked SR baseline per D31 | active |
| 2026-07-21 | EXP-D | exp-D-bne-corridor-n600 | 6a5fbda78318dd0f492f61f3 | duplicate of exp-D-bne-corridor, population 600 (relational check §3.5) | active |
| 2026-07-21 | EXP-D | exp-D-E1-heterospeed | 6a5fbdf38318dd0f49308d38 | duplicate of exp-D-bne-corridor; 3 demographic-speed archetypes 60/180/60 @1.6/1.33/1.1 m/s (protocol §4 E1) | active |
| 2026-07-22 | EXP-F | exp-F-fire-attempt-1 | 6a60fe7cff82d466bfada46c | Part-1 generation attempt 1 (verbatim prompt) | active |
| 2026-07-22 | EXP-F | exp-F-fire-attempt-2 | 6a60ff5cff82d466bfb4bdbf | Part-1 generation attempt 2 (verbatim prompt) | active |
| 2026-07-22 | EXP-F | exp-F-fire-attempt-3 | 6a60ff9fff82d466bfb7005d | Part-1 generation attempt 3 (verbatim prompt) | active |
| 2026-07-22 | EXP-F | exp-F-fire-attempt-4 | 6a60ffe2ff82d466bfb898c4 | Part-1 generation attempt 4 (verbatim prompt) | active |
| 2026-07-22 | EXP-F | exp-F-fire-attempt-5 | 6a61003aff82d466bfbbb9e6 | Part-1 generation attempt 5 (verbatim prompt) | active |
| 2026-07-22 | EXP-F | exp-F-fire-reference | 6a610132ff82d466bfc3c952 | duplicate of attempt 5 + logged edits E1-E4 (3-archetype transform realization); frozen EXP-F reference | active |
| 2026-07-22 | EXP-F | exp-F-completeness-gate | 6a6101f0ff82d466bfc892a1 | reference duplicate, ignition marker at (50,50) 1x1 (gate §3.2) | active |
| 2026-07-22 | EXP-F | exp-F-fire-reference-61 | 6a61096cff82d466bffc5105 | 61x61 fallback variant of the frozen reference (D34) | active |
| 2026-07-22 | EXP-G | exp-G-sir-attempt-1 | 6a610df2ff82d466bf1af204 | Part-1 attempt 1 (verbatim prompt); 2 archetypes person+person_infected | active |
| 2026-07-22 | EXP-G | exp-G-sir-attempt-2 | 6a610e23ff82d466bf1cc3fe | Part-1 generation attempt 2 (verbatim prompt) | active |
| 2026-07-22 | EXP-G | exp-G-sir-attempt-3 | 6a610e3eff82d466bf1d8fde | Part-1 generation attempt 3 (verbatim prompt) | active |
| 2026-07-22 | EXP-G | exp-G-sir-attempt-4 | 6a610e59ff82d466bf1e346e | Part-1 generation attempt 4 (verbatim prompt) | active |
| 2026-07-22 | EXP-G | exp-G-sir-attempt-5 | 6a610e6dff82d466bf1f09bd | Part-1 generation attempt 5 (verbatim prompt) | active |
| 2026-07-22 | EXP-G | exp-G-sir-reference | 6a610f08ff82d466bf2307b7 | duplicate of attempt 4 + logged edits E1-E4 (random-walk fix, r=1.5, SIR monitors); frozen EXP-G reference | active |
| 2026-07-22 | EXP-G | exp-G-calib-b0.05-model | 6a610f62ff82d466bf26134b | reference duplicate, beta=0.05 | active |
| 2026-07-22 | EXP-G | exp-G-calib-b0.1-model | 6a610f6eff82d466bf26a14e | reference duplicate, beta=0.1 | active |
| 2026-07-22 | EXP-G | exp-G-calib-b0.15-model | 6a610f7cff82d466bf2774fe | reference duplicate, beta=0.15 | active |
| 2026-07-22 | EXP-G | exp-G-calib-b0.2-model | 6a610fa7ff82d466bf298bac | reference duplicate, beta=0.2 | active |
| 2026-07-22 | EXP-G | exp-G-calib-b0.3-model | 6a610fbcff82d466bf2a9d30 | reference duplicate, beta=0.3 | active |
| 2026-07-22 | EXP-G | exp-G-calib-b0.5-model | 6a610fddff82d466bf2c8de2 | reference duplicate, beta=0.5 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.08-model | 6a611043ff82d466bf316675 | reference duplicate, beta=0.08 index-tracing | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.12-model | 6a6110ffff82d466bf390b05 | reference duplicate, beta=0.12 index-tracing | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.18-model | 6a611193ff82d466bf409272 | reference duplicate, beta=0.18 index-tracing | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.25-model | 6a61123dff82d466bf484590 | reference duplicate, beta=0.25 index-tracing | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.35-model | 6a6112edff82d466bf5034ed | reference duplicate, beta=0.35 index-tracing | active |
| 2026-07-22 | EXP-G | exp-G-lo-b0.145-model | 6a61141eff82d466bf598df9 | reference duplicate, beta=0.145 | active |
| 2026-07-24 | EXP-G | exp-G-lo-b0.145-model | 6a636b144ccaa6983aa6eae3 | reference duplicate, beta=0.145 | active |
| 2026-07-24 | EXP-G | exp-G-med-b0.18-model | 6a636be44ccaa6983aafedd0 | reference duplicate, beta=0.18 | active |
| 2026-07-24 | EXP-G | exp-G-hi-b0.35-model | 6a636cb44ccaa6983ab8668d | reference duplicate, beta=0.35 | active |
| 2026-07-24 | EXP-G | exp-G-determinism-base-model | 6a637ad14ccaa6983ac7c452 | reference duplicate, beta=0.18 | active |
| 2026-07-24 | EXP-E | exp-E-decision | 6a637f334ccaa6983ac7ea09 | LLM-decision variant of frozen V2 | active |
| 2026-07-24 | EXP-E | exp-E-individual | 6a637f334ccaa6983ac7ea0d | LLM-decision variant of frozen V2 | active |
| 2026-07-24 | EXP-E | exp-E-A2 (orphan, superseded) | 6a637f334ccaa6983ac7ea11 | unmodified duplicate from failed PUT; kept per D20 | superseded |
| 2026-07-24 | EXP-E | exp-E-A2 | 6a637f794ccaa6983ac7ea15 | LLM-decision variant of frozen V2 | active |
| 2026-07-24 | EXP-E | exp-E-hybrid | 6a6384aa4ccaa6983ac8a6bc | hybrid: 10 individual leaders + 90 archetype members | active |
| 2026-07-24 | EXP-E | exp-E-archetype_full | 6a638f404ccaa6983ac92d27 | archetype_full (frozen V2 rules + type=archetype + strategy full, gpt-4o) | active |
| 2026-07-24 | EXP-D | exp-D-E2-decision | 6a63aa764ccaa6983ac98337 | E2 archetype_decision LLM extension of the docked BNE-corridor model | active |
| 2026-07-24 | EXP-D | exp-D-E2-ref-rules-n60 | 6a63b1824ccaa6983acc495d | rules-only N=60 reference for the E2 comparison (D40) | active |
| 2026-08-03 | EXP-C-v2 | exp-C-v2-room100 | 6a70f047b89eb8c667ee539e | duplicate-of 6a5bb24f06d0910a77424b0c + U10 congestion globals + speed 0.91 (D50) | active |
| 2026-08-03 | EXP-B-v2 | exp-B1-v2-corridor | 6a70f389b89eb8c667f87881 | recreated from committed as-run snapshot results/exp-b/test-1/raw/raw/model-snapshot.json + U10 globals (D50) | active |
| 2026-08-03 | EXP-B-v2 | exp-B5-v2-reaction-room | 6a70f415b89eb8c667f91002 | recreated from committed as-run snapshot results/exp-b/test-5/raw/model-snapshot.json + U10 globals (D50) | active |
| 2026-08-03 | EXP-B-v2 | exp-B6-v2-corner | 6a70f415b89eb8c667f91004 | recreated from committed as-run snapshot results/exp-b/test-6/raw/model-snapshot.json + U10 globals (D50) | active |
| 2026-08-03 | EXP-B-v2 | exp-B7-v2-speeds | 6a70f416b89eb8c667f91006 | recreated from committed as-run snapshot results/exp-b/test-7b/raw/model-snapshot.json + U10 globals (D50) | active |
| 2026-08-03 | EXP-B-v2 | exp-B10-v2-exits | 6a70f418b89eb8c667f91008 | recreated from committed as-run snapshot results/exp-b/test-10/raw/model-snapshot.json + U10 globals (D50) | active |
| 2026-08-03 | EXP-B-v2 | exp-B4-v2-flow | 6a70f418b89eb8c667f9100a | recreated from committed as-run snapshot results/exp-b/test-4/N50/raw/model-snapshot.json + U10 globals (D50) | active |
| 2026-08-03 | EXP-B-v2 | exp-B12-v2-bottleneck | 6a70f41cb89eb8c667f9100e | recreated from committed as-run snapshot results/exp-b/test-12/raw/model-snapshot.json + U10 globals (D50) | active |
| 2026-08-03 | EXP-B-v2 | exp-B13-v2-stair | 6a70f41eb89eb8c667f91010 | recreated from committed as-run snapshot results/exp-b/test-13/raw/model-snapshot.json + U10 globals (D50) | active |

## Simulations

| Date | Experiment | Name | Metasystem ID | Source model | Provenance (created / duplicate-of + rep #, regen seed) | Runs (seq → seed) | Status |
|---|---|---|---|---|---|---|---|
| 2026-07-18 | exp-smoke | exp-smoke-base | 6a5b850bc1ff0f92f913d269 | 6a5b850bc1ff0f92f913d268 | created from exp-smoke-walker, generation seed 42424 | 1 → 42424 | final |
| 2026-07-18 | exp-smoke | exp-smoke-det-a | 6a5b8519c1ff0f92f913d35a | 6a5b850bc1ff0f92f913d268 | duplicate-of 6a5b850bc1ff0f92f913d269, PUT-seed 42424 | 1 → 42424 | final |
| 2026-07-18 | exp-smoke | exp-smoke-det-b | 6a5b851bc1ff0f92f913d44b | 6a5b850bc1ff0f92f913d268 | duplicate-of 6a5b850bc1ff0f92f913d269, PUT-seed 42424 | 1 → 42424 | final |
| 2026-07-18 | exp-smoke | exp-smoke-det-c | 6a5b851ec1ff0f92f913d53c | 6a5b850bc1ff0f92f913d268 | duplicate-of 6a5b850bc1ff0f92f913d269, PUT-seed 42425 | 1 → 42425 | final |
| 2026-07-18 | exp-smoke-mini | exp-smoke-mini-rep1 | 6a5b8539c1ff0f92f913d62d | 6a5b850bc1ff0f92f913d268 | duplicate-of 6a5b850bc1ff0f92f913d269, rep 1, PUT-seed 424201 (row restored: pre-lock append race had clobbered it) | 1 → 424201 | final |
| 2026-07-18 | exp-smoke-mini | exp-smoke-mini-rep2 | 6a5b8539c1ff0f92f913d62e | 6a5b850bc1ff0f92f913d268 | duplicate-of 6a5b850bc1ff0f92f913d269, rep 2, PUT-seed 424202 | 1 → 424202 | final |
| 2026-07-18 | exp-smoke-mini | exp-smoke-mini-rep3 | 6a5b853bc1ff0f92f913d80f | 6a5b850bc1ff0f92f913d268 | duplicate-of 6a5b850bc1ff0f92f913d269, rep 3, PUT-seed 424203 | 1 → 424203 | final |
| 2026-07-18 | exp-smoke (Playwright dry-run) | exp-smoke-ui-dryrun | 6a5b891ec1ff0f92f913d900 | 6a5b850bc1ff0f92f913d268 | created via UI CreateSimulationDialog (Playwright timing dry-run), generation seed 51515, run started from the UI run screen | 1 → 51515 | final |
| 2026-07-18 | exp-A (evacuation) | exp-A-evac-attempt-4 | 6a5b9babd9507bd82351438e | 6a5b9aded9507bd82351438a | created via UI CreateSimulationDialog (attempt-4 smoke), generation seed 424604, steps 300; run 1 finished `max_steps` (0 evacuations — pre-U8 sealed door + silent position-in no-op, D26) | 1 → 424604 | superseded |
| 2026-07-18 | exp-A (evacuation) | exp-A-evac-attempt-5 | 6a5ba09f35e9bbebcf3f4744 | 6a5ba01135e9bbebcf3f4740 | created via UI (attempt-5 smoke 1, pre-refinement model), generation seed 424605, steps 300; run 1 `max_steps` — 1 evacuation (2-cell door edge-touch eviction) | 1 → 424605 | final |
| 2026-07-18 | exp-A (evacuation) | exp-A-evac-attempt-5-sim2 | 6a5ba1ee35e9bbebcf3fc37f | 6a5ba01135e9bbebcf3f4740 | created via UI (attempt-5 smoke 2, post-door-refinement model), generation seed 424615, steps 300; run 1 `max_steps` — 91/100 evacuated by step 12, 9 wall-wedged stragglers (calibration item) | 1 → 424615 | final |
| 2026-07-18 | exp-A (evacuation) | exp-A-evac-attempt-6 | 6a5ba3a935e9bbebcf3fd8b3 | 6a5ba33f35e9bbebcf3fd8af | created via UI (attempt-6 smoke), generation seed 424606, steps 300; run 1 `max_steps` — 25/100 evacuated (slow drain, wedging-dominated) | 1 → 424606 | final |
| 2026-07-18 | exp-A (evacuation) | exp-A-evac-attempt-7 | 6a5ba57535e9bbebcf403930 | 6a5ba4f235e9bbebcf40392c | created via UI (attempt-7 smoke), generation seed 424607, steps 300; run 1 `max_steps` — 18/100 evacuated (slow drain) | 1 → 424607 | final |
| 2026-07-18 | exp-A (evacuation) | exp-A-evac-attempt-8 | 6a5ba71135e9bbebcf40a1e8 | 6a5ba69c35e9bbebcf40a1e4 | created via UI (attempt-8 smoke), generation seed 424608, steps 300; run 1 `max_steps` — 24/100 evacuated (slow drain) | 1 → 424608 | final |
| 2026-07-18 | exp-A (evacuation) | exp-A-evac-attempt-9 | 6a5ba89b35e9bbebcf4103ab | 6a5ba82035e9bbebcf4103a7 | created via UI (attempt-9 smoke), generation seed 424609, steps 300; run 1 `max_steps` — 11/100 evacuated (1.0 m door) | 1 → 424609 | final |
| 2026-07-18 | exp-CAL (calibration) | exp-CAL-v2-pilot | 6a5bb2aa06d0910a77424b10 | 6a5bb24f06d0910a77424b0c | created from exp-evac-V2-reference via harness, generation seed 434201, steps 900 (V2 calibration pilot) | 1 -> 434201 | active |
| 2026-07-18 | exp-CAL (calibration) | exp-CAL-v2-pilot2 | 6a5bb511c44d001ef3a304b2 | 6a5bb24f06d0910a77424b0c | created from exp-evac-V2-reference (post aim-point fix 525dca0), generation seed 434201, steps 900 | 1 -> 434201 | active |
| 2026-07-18 | exp-B1 (RiMEA T1) | exp-B1-corridor-base | 6a5bb6dec44d001ef3a30eee | 6a5bb6dec44d001ef3a30eea | created from exp-B1-corridor, generation seed 1101; DUPLICATION BASE (never run) | none (base) | active |
| 2026-07-18 | exp-B1 | exp-B1-rep1 | 6a5bb711c44d001ef3a30eef | 6a5bb6dec44d001ef3a30eea | duplicate-of 6a5bb6dec44d001ef3a30eee, rep 1, regen seed 1101 | 1 → 1101 | active |
| 2026-07-18 | exp-B1 | exp-B1-rep2 | 6a5bb711c44d001ef3a30ef0 | 6a5bb6dec44d001ef3a30eea | duplicate-of 6a5bb6dec44d001ef3a30eee, rep 2, regen seed 1102 | 1 → 1102 | active |
| 2026-07-18 | exp-B1 | exp-B1-rep3 | 6a5bb711c44d001ef3a30ef1 | 6a5bb6dec44d001ef3a30eea | duplicate-of 6a5bb6dec44d001ef3a30eee, rep 3, regen seed 1103 | 1 → 1103 | active |
| 2026-07-18 | exp-B5 (RiMEA T5) | exp-B5-room-base | 6a5bb7e5c44d001ef3a3173c | 6a5bb7e5c44d001ef3a31738 | created from exp-B5-reaction-room, generation seed 1501; DUPLICATION BASE (never run) | none (base) | active |
| 2026-07-18 | exp-B5 | exp-B5-rep1 | 6a5bb7ffc44d001ef3a3173d | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 1, regen seed 1501 | 1 → 1501 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep3 | 6a5bb7ffc44d001ef3a3173f | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 3, regen seed 1503 | 1 → 1503 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep2 | 6a5bb7ffc44d001ef3a3173e | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 2, regen seed 1502 | 1 → 1502 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep4 | 6a5bb803c44d001ef3a346a8 | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 4, regen seed 1504 | 1 → 1504 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep5 | 6a5bb803c44d001ef3a346e0 | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 5, regen seed 1505 | 1 → 1505 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep6 | 6a5bb805c44d001ef3a35da8 | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 6, regen seed 1506 | 1 → 1506 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep7 | 6a5bb807c44d001ef3a37a7d | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 7, regen seed 1507 | 1 → 1507 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep8 | 6a5bb807c44d001ef3a37aba | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 8, regen seed 1508 | 1 → 1508 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep9 | 6a5bb809c44d001ef3a396c1 | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 9, regen seed 1509 | 1 → 1509 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep10 | 6a5bb80cc44d001ef3a3b23a | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 10, regen seed 1510 | 1 → 1510 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep11 | 6a5bb80cc44d001ef3a3b276 | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 11, regen seed 1511 | 1 → 1511 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep12 | 6a5bb80ec44d001ef3a3cc57 | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 12, regen seed 1512 | 1 → 1512 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep13 | 6a5bb810c44d001ef3a3eb2c | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 13, regen seed 1513 | 1 → 1513 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep14 | 6a5bb810c44d001ef3a3eb61 | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 14, regen seed 1514 | 1 → 1514 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep15 | 6a5bb812c44d001ef3a4044a | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 15, regen seed 1515 | 1 → 1515 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep16 | 6a5bb814c44d001ef3a41da9 | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 16, regen seed 1516 | 1 → 1516 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep17 | 6a5bb814c44d001ef3a41daa | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 17, regen seed 1517 | 1 → 1517 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep18 | 6a5bb816c44d001ef3a43844 | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 18, regen seed 1518 | 1 → 1518 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep19 | 6a5bb818c44d001ef3a45317 | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 19, regen seed 1519 | 1 → 1519 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep20 | 6a5bb818c44d001ef3a45318 | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 20, regen seed 1520 | 1 → 1520 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep21 | 6a5bb81ac44d001ef3a46d52 | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 21, regen seed 1521 | 1 → 1521 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep22 | 6a5bb81cc44d001ef3a4826b | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 22, regen seed 1522 | 1 → 1522 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep23 | 6a5bb81cc44d001ef3a4826c | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 23, regen seed 1523 | 1 → 1523 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep24 | 6a5bb81ec44d001ef3a49dbd | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 24, regen seed 1524 | 1 → 1524 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep25 | 6a5bb820c44d001ef3a4b837 | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 25, regen seed 1525 | 1 → 1525 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep26 | 6a5bb821c44d001ef3a4b838 | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 26, regen seed 1526 | 1 → 1526 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep27 | 6a5bb822c44d001ef3a4d043 | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 27, regen seed 1527 | 1 → 1527 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep28 | 6a5bb825c44d001ef3a4eb66 | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 28, regen seed 1528 | 1 → 1528 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep29 | 6a5bb825c44d001ef3a4eb67 | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 29, regen seed 1529 | 1 → 1529 | active |
| 2026-07-18 | exp-B5 | exp-B5-rep30 | 6a5bb829c44d001ef3a5139d | 6a5bb7e5c44d001ef3a31738 | duplicate-of 6a5bb7e5c44d001ef3a3173c, rep 30, regen seed 1530 | 1 → 1530 | active |
| 2026-07-18 | exp-B6 (RiMEA T6) | exp-B6-corner-base | 6a5bb936c44d001ef3a52519 | 6a5bb936c44d001ef3a52515 | created from exp-B6-corner, generation seed 1601; DUPLICATION BASE (never run) | none (base) | active |
| 2026-07-18 | exp-B6 (RiMEA T6) | exp-B6-sanity | 6a5bb949c44d001ef3a5251a | 6a5bb936c44d001ef3a52515 | duplicate-of exp-B6-corner-base, regen seed 1699; pre-battery routing sanity (finished 68 steps condition_met) | 1 -> 1699 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep1 | 6a5bb97bc44d001ef3a52c6f | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 1, regen seed 1601 | 1 → 1601 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep3 | 6a5bb97bc44d001ef3a52c70 | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 3, regen seed 1603 | 1 → 1603 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep2 | 6a5bb97bc44d001ef3a52c71 | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 2, regen seed 1602 | 1 → 1602 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep4 | 6a5bb97dc44d001ef3a53b3f | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 4, regen seed 1604 | 1 → 1604 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep5 | 6a5bb97dc44d001ef3a53b40 | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 5, regen seed 1605 | 1 → 1605 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep6 | 6a5bb97fc44d001ef3a55149 | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 6, regen seed 1606 | 1 → 1606 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep7 | 6a5bb97fc44d001ef3a5514a | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 7, regen seed 1607 | 1 → 1607 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep8 | 6a5bb97fc44d001ef3a5514b | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 8, regen seed 1608 | 1 → 1608 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep9 | 6a5bb981c44d001ef3a56720 | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 9, regen seed 1609 | 1 → 1609 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep10 | 6a5bb981c44d001ef3a56721 | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 10, regen seed 1610 | 1 → 1610 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep11 | 6a5bb981c44d001ef3a56722 | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 11, regen seed 1611 | 1 → 1611 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep12 | 6a5bb985c44d001ef3a57d3f | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 12, regen seed 1612 | 1 → 1612 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep13 | 6a5bb985c44d001ef3a57d40 | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 13, regen seed 1613 | 1 → 1613 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep14 | 6a5bb985c44d001ef3a57d7f | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 14, regen seed 1614 | 1 → 1614 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep15 | 6a5bb989c44d001ef3a59368 | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 15, regen seed 1615 | 1 → 1615 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep16 | 6a5bb989c44d001ef3a59369 | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 16, regen seed 1616 | 1 → 1616 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep17 | 6a5bb989c44d001ef3a593a8 | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 17, regen seed 1617 | 1 → 1617 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep18 | 6a5bb990c44d001ef3a5a998 | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 18, regen seed 1618 | 1 → 1618 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep19 | 6a5bb990c44d001ef3a5a999 | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 19, regen seed 1619 | 1 → 1619 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep20 | 6a5bb990c44d001ef3a5a99a | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 20, regen seed 1620 | 1 → 1620 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep21 | 6a5bb996c44d001ef3a5bd69 | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 21, regen seed 1621 | 1 → 1621 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep22 | 6a5bb998c44d001ef3a5c415 | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 22, regen seed 1622 | 1 → 1622 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep23 | 6a5bb998c44d001ef3a5c454 | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 23, regen seed 1623 | 1 → 1623 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep24 | 6a5bb99ac44d001ef3a5cb56 | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 24, regen seed 1624 | 1 → 1624 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep25 | 6a5bb99dc44d001ef3a5d60d | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 25, regen seed 1625 | 1 → 1625 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep26 | 6a5bb99fc44d001ef3a5df91 | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 26, regen seed 1626 | 1 → 1626 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep27 | 6a5bb9a1c44d001ef3a5e850 | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 27, regen seed 1627 | 1 → 1627 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep28 | 6a5bb9a1c44d001ef3a5eabd | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 28, regen seed 1628 | 1 → 1628 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep29 | 6a5bb9a3c44d001ef3a5f6fd | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 29, regen seed 1629 | 1 → 1629 | active |
| 2026-07-18 | exp-B6 | exp-B6-rep30 | 6a5bb9a5c44d001ef3a5fff9 | 6a5bb936c44d001ef3a52515 | duplicate-of 6a5bb936c44d001ef3a52519, rep 30, regen seed 1630 | 1 → 1630 | active |
| 2026-07-18 | exp-B7 (RiMEA T7) | exp-B7-speeds-base | 6a5bb9f2c44d001ef3a60941 | 6a5bb9f2c44d001ef3a6093d | created from exp-B7-speeds, generation seed 1701; DUPLICATION BASE (never run) | none (base) | active |
| 2026-07-18 | exp-B7 | exp-B7-rep1 | 6a5bba04c44d001ef3a60942 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 1, regen seed 1701 | 1 → 1701 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep2 | 6a5bba04c44d001ef3a60943 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 2, regen seed 1702 | 1 → 1702 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep3 | 6a5bba04c44d001ef3a60944 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 3, regen seed 1703 | 1 → 1703 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep4 | 6a5bba0cc44d001ef3a647a0 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 4, regen seed 1704 | 1 → 1704 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep5 | 6a5bba0cc44d001ef3a647d9 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 5, regen seed 1705 | 1 → 1705 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep6 | 6a5bba0cc44d001ef3a647da | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 6, regen seed 1706 | 1 → 1706 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep7 | 6a5bba12c44d001ef3a685b9 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 7, regen seed 1707 | 1 → 1707 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep8 | 6a5bba12c44d001ef3a685ba | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 8, regen seed 1708 | 1 → 1708 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep9 | 6a5bba12c44d001ef3a685bb | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 9, regen seed 1709 | 1 → 1709 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep10 | 6a5bba18c44d001ef3a6c478 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 10, regen seed 1710 | 1 → 1710 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep11 | 6a5bba18c44d001ef3a6c479 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 11, regen seed 1711 | 1 → 1711 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep12 | 6a5bba1ac44d001ef3a6d6da | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 12, regen seed 1712 | 1 → 1712 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep13 | 6a5bba1fc44d001ef3a6f760 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 13, regen seed 1713 | 1 → 1713 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep14 | 6a5bba1fc44d001ef3a6f799 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 14, regen seed 1714 | 1 → 1714 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep15 | 6a5bba23c44d001ef3a722ce | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 15, regen seed 1715 | 1 → 1715 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep16 | 6a5bba25c44d001ef3a7368e | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 16, regen seed 1716 | 1 → 1716 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep17 | 6a5bba25c44d001ef3a736c7 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 17, regen seed 1717 | 1 → 1717 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep18 | 6a5bba29c44d001ef3a75cd6 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 18, regen seed 1718 | 1 → 1718 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep19 | 6a5bba2bc44d001ef3a776d6 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 19, regen seed 1719 | 1 → 1719 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep20 | 6a5bba2bc44d001ef3a7777f | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 20, regen seed 1720 | 1 → 1720 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep21 | 6a5bba2dc44d001ef3a78c53 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 21, regen seed 1721 | 1 → 1721 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep22 | 6a5bba30c44d001ef3a7abef | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 22, regen seed 1722 | 1 → 1722 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep23 | 6a5bba34c44d001ef3a7d3a1 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 23, regen seed 1723 | 1 → 1723 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep24 | 6a5bba34c44d001ef3a7d3da | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 24, regen seed 1724 | 1 → 1724 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep25 | 6a5bba34c44d001ef3a7d4f3 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 25, regen seed 1725 | 1 → 1725 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep26 | 6a5bba38c44d001ef3a81269 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 26, regen seed 1726 | 1 → 1726 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep27 | 6a5bba38c44d001ef3a81312 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 27, regen seed 1727 | 1 → 1727 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep28 | 6a5bba3ac44d001ef3a826fb | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 28, regen seed 1728 | 1 → 1728 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep29 | 6a5bba3cc44d001ef3a8486a | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 29, regen seed 1729 | 1 → 1729 | active |
| 2026-07-18 | exp-B7 | exp-B7-rep30 | 6a5bba3cc44d001ef3a849f2 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bb9f2c44d001ef3a60941, rep 30, regen seed 1730 | 1 → 1730 | active |
| 2026-07-18 | exp-B7 (RiMEA T7) | exp-B7b-speeds-base | 6a5bba9ec44d001ef3a87b24 | 6a5bb9f2c44d001ef3a6093d | created from exp-B7-speeds v2 geometry (strips + per-class exits), generation seed 1701; DUPLICATION BASE (never run) | none (base) | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep1 | 6a5bbab4c44d001ef3a87b25 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 1, regen seed 1701 | 1 → 1701 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep2 | 6a5bbab4c44d001ef3a87b26 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 2, regen seed 1702 | 1 → 1702 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep3 | 6a5bbab4c44d001ef3a87b27 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 3, regen seed 1703 | 1 → 1703 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep4 | 6a5bbab9c44d001ef3a8ba37 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 4, regen seed 1704 | 1 → 1704 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep5 | 6a5bbabbc44d001ef3a8d0fe | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 5, regen seed 1705 | 1 → 1705 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep6 | 6a5bbabdc44d001ef3a8dc6f | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 6, regen seed 1706 | 1 → 1706 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep7 | 6a5bbabfc44d001ef3a8f609 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 7, regen seed 1707 | 1 → 1707 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep8 | 6a5bbac5c44d001ef3a92029 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 8, regen seed 1708 | 1 → 1708 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep9 | 6a5bbac5c44d001ef3a9202a | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 9, regen seed 1709 | 1 → 1709 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep10 | 6a5bbacac44d001ef3a93aa7 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 10, regen seed 1710 | 1 → 1710 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep11 | 6a5bbad6c44d001ef3a96f17 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 11, regen seed 1711 | 1 → 1711 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep12 | 6a5bbad6c44d001ef3a96f18 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 12, regen seed 1712 | 1 → 1712 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep13 | 6a5bbad8c44d001ef3a9780b | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 13, regen seed 1713 | 1 → 1713 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep14 | 6a5bbae0c44d001ef3a9b3d0 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 14, regen seed 1714 | 1 → 1714 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep15 | 6a5bbae0c44d001ef3a9b3d1 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 15, regen seed 1715 | 1 → 1715 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep16 | 6a5bbae5c44d001ef3a9d397 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 16, regen seed 1716 | 1 → 1716 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep17 | 6a5bbaebc44d001ef3a9f4cb | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 17, regen seed 1717 | 1 → 1717 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep18 | 6a5bbaedc44d001ef3a9f94c | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 18, regen seed 1718 | 1 → 1718 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep19 | 6a5bbaf4c44d001ef3aa28fd | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 19, regen seed 1719 | 1 → 1719 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep20 | 6a5bbaf7c44d001ef3aa4302 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 20, regen seed 1720 | 1 → 1720 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep21 | 6a5bbaf9c44d001ef3aa4d9b | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 21, regen seed 1721 | 1 → 1721 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep22 | 6a5bbafec44d001ef3aa6721 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 22, regen seed 1722 | 1 → 1722 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep23 | 6a5bbb04c44d001ef3aa88de | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 23, regen seed 1723 | 1 → 1723 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep24 | 6a5bbb06c44d001ef3aa8e44 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 24, regen seed 1724 | 1 → 1724 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep25 | 6a5bbb0bc44d001ef3aab2f3 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 25, regen seed 1725 | 1 → 1725 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep26 | 6a5bbb0ec44d001ef3aad0b2 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 26, regen seed 1726 | 1 → 1726 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep27 | 6a5bbb0fc44d001ef3aad6f3 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 27, regen seed 1727 | 1 → 1727 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep28 | 6a5bbb13c44d001ef3ab0942 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 28, regen seed 1728 | 1 → 1728 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep29 | 6a5bbb14c44d001ef3ab1011 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 29, regen seed 1729 | 1 → 1729 | active |
| 2026-07-18 | exp-B7b | exp-B7b-rep30 | 6a5bbb17c44d001ef3ab2d73 | 6a5bb9f2c44d001ef3a6093d | duplicate-of 6a5bba9ec44d001ef3a87b24, rep 30, regen seed 1730 | 1 → 1730 | active |
| 2026-07-18 | exp-B10 (RiMEA T10) | exp-B10-exits-base | 6a5bbb7bc44d001ef3ab5f94 | 6a5bbb7bc44d001ef3ab5f90 | created from exp-B10-exits, generation seed 2001; DUPLICATION BASE (never run) | none (base) | active |
| 2026-07-18 | exp-B10 | exp-B10-rep1 | 6a5bbb8bc44d001ef3ab5f95 | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 1, regen seed 2001 | 1 → 2001 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep2 | 6a5bbb8bc44d001ef3ab5f96 | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 2, regen seed 2002 | 1 → 2002 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep3 | 6a5bbb8bc44d001ef3ab5f97 | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 3, regen seed 2003 | 1 → 2003 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep4 | 6a5bbb8dc44d001ef3ab6e5b | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 4, regen seed 2004 | 1 → 2004 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep5 | 6a5bbb8dc44d001ef3ab6e5c | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 5, regen seed 2005 | 1 → 2005 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep6 | 6a5bbb8dc44d001ef3ab6e5d | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 6, regen seed 2006 | 1 → 2006 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep7 | 6a5bbb8fc44d001ef3ab7b8a | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 7, regen seed 2007 | 1 → 2007 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep8 | 6a5bbb8fc44d001ef3ab7b8b | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 8, regen seed 2008 | 1 → 2008 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep9 | 6a5bbb8fc44d001ef3ab7b8c | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 9, regen seed 2009 | 1 → 2009 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep10 | 6a5bbb91c44d001ef3ab8e2d | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 10, regen seed 2010 | 1 → 2010 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep11 | 6a5bbb91c44d001ef3ab8e6a | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 11, regen seed 2011 | 1 → 2011 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep12 | 6a5bbb93c44d001ef3ab9dcf | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 12, regen seed 2012 | 1 → 2012 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep14 | 6a5bbb93c44d001ef3ab9dd0 | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 14, regen seed 2014 | 1 → 2014 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep13 | 6a5bbb93c44d001ef3ab9dd1 | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 13, regen seed 2013 | 1 → 2013 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep15 | 6a5bbb95c44d001ef3abab38 | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 15, regen seed 2015 | 1 → 2015 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep16 | 6a5bbb95c44d001ef3abab39 | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 16, regen seed 2016 | 1 → 2016 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep17 | 6a5bbb95c44d001ef3abab3a | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 17, regen seed 2017 | 1 → 2017 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep18 | 6a5bbb97c44d001ef3abb90c | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 18, regen seed 2018 | 1 → 2018 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep19 | 6a5bbb97c44d001ef3abb90b | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 19, regen seed 2019 | 1 → 2019 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep20 | 6a5bbb97c44d001ef3abb90d | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 20, regen seed 2020 | 1 → 2020 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep21 | 6a5bbb9ac44d001ef3abc659 | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 21, regen seed 2021 | 1 → 2021 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep22 | 6a5bbb9ac44d001ef3abc65a | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 22, regen seed 2022 | 1 → 2022 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep23 | 6a5bbb9ac44d001ef3abc65b | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 23, regen seed 2023 | 1 → 2023 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep24 | 6a5bbb9cc44d001ef3abd03c | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 24, regen seed 2024 | 1 → 2024 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep25 | 6a5bbb9cc44d001ef3abd03d | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 25, regen seed 2025 | 1 → 2025 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep26 | 6a5bbb9ec44d001ef3abdcac | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 26, regen seed 2026 | 1 → 2026 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep27 | 6a5bbb9ec44d001ef3abdd30 | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 27, regen seed 2027 | 1 → 2027 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep28 | 6a5bbb9ec44d001ef3abdd31 | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 28, regen seed 2028 | 1 → 2028 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep29 | 6a5bbba0c44d001ef3abeb07 | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 29, regen seed 2029 | 1 → 2029 | active |
| 2026-07-18 | exp-B10 | exp-B10-rep30 | 6a5bbba0c44d001ef3abeb4a | 6a5bbb7bc44d001ef3ab5f90 | duplicate-of 6a5bbb7bc44d001ef3ab5f94, rep 30, regen seed 2030 | 1 → 2030 | active |
| 2026-07-18 | exp-C (SFPE) | exp-C-room100-base | 6a5bbc7dc44d001ef3abff3a | 6a5bb24f06d0910a77424b0c | created from exp-evac-V2-reference, generation seed 11; DUPLICATION BASE (never run) | none (base) | active |
| 2026-07-18 | exp-C-pilot | exp-C-pilot-rep1 | 6a5bbc91c44d001ef3abff3b | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 1, regen seed 11 | 1 → 11 | active |
| 2026-07-18 | exp-C-pilot | exp-C-pilot-rep3 | 6a5bbc91c44d001ef3abff3c | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 3, regen seed 13 | 1 → 13 | active |
| 2026-07-18 | exp-C-pilot | exp-C-pilot-rep2 | 6a5bbc92c44d001ef3abff3d | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 2, regen seed 12 | 1 → 12 | active |
| 2026-07-18 | exp-C | exp-C-rep1 | 6a5bbcaac44d001ef3ac207a | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 1, regen seed 101 | 1 → 101 | active |
| 2026-07-18 | exp-C | exp-C-rep2 | 6a5bbcaac44d001ef3ac207b | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 2, regen seed 102 | 1 → 102 | active |
| 2026-07-18 | exp-C | exp-C-rep3 | 6a5bbcaac44d001ef3ac207c | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 3, regen seed 103 | 1 → 103 | active |
| 2026-07-18 | exp-C | exp-C-rep4 | 6a5bbcb1c44d001ef3ac4062 | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 4, regen seed 104 | 1 → 104 | active |
| 2026-07-18 | exp-C | exp-C-rep5 | 6a5bbcb1c44d001ef3ac4064 | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 5, regen seed 105 | 1 → 105 | active |
| 2026-07-18 | exp-C | exp-C-rep6 | 6a5bbcb1c44d001ef3ac4063 | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 6, regen seed 106 | 1 → 106 | active |
| 2026-07-18 | exp-C | exp-C-rep7 | 6a5bbcb5c44d001ef3ac5f2f | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 7, regen seed 107 | 1 → 107 | active |
| 2026-07-18 | exp-C | exp-C-rep8 | 6a5bbcb5c44d001ef3ac5fa1 | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 8, regen seed 108 | 1 → 108 | active |
| 2026-07-18 | exp-C | exp-C-rep9 | 6a5bbcb7c44d001ef3ac7339 | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 9, regen seed 109 | 1 → 109 | active |
| 2026-07-18 | exp-C | exp-C-rep10 | 6a5bbcb9c44d001ef3ac8002 | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 10, regen seed 110 | 1 → 110 | active |
| 2026-07-18 | exp-C | exp-C-rep11 | 6a5bbcb9c44d001ef3ac8029 | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 11, regen seed 111 | 1 → 111 | active |
| 2026-07-18 | exp-C | exp-C-rep12 | 6a5bbcbbc44d001ef3ac8aca | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 12, regen seed 112 | 1 → 112 | active |
| 2026-07-18 | exp-C | exp-C-rep13 | 6a5bbcbdc44d001ef3aca0b5 | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 13, regen seed 113 | 1 → 113 | active |
| 2026-07-18 | exp-C | exp-C-rep14 | 6a5bbcbfc44d001ef3acab50 | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 14, regen seed 114 | 1 → 114 | active |
| 2026-07-18 | exp-C | exp-C-rep15 | 6a5bbcbfc44d001ef3acac40 | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 15, regen seed 115 | 1 → 115 | active |
| 2026-07-18 | exp-C | exp-C-rep16 | 6a5bbcc1c44d001ef3acc0a0 | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 16, regen seed 116 | 1 → 116 | active |
| 2026-07-18 | exp-C | exp-C-rep17 | 6a5bbcc1c44d001ef3acc10d | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 17, regen seed 117 | 1 → 117 | active |
| 2026-07-18 | exp-C | exp-C-rep18 | 6a5bbcc1c44d001ef3acc10e | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 18, regen seed 118 | 1 → 118 | active |
| 2026-07-18 | exp-C | exp-C-rep19 | 6a5bbcc4c44d001ef3ace095 | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 19, regen seed 119 | 1 → 119 | active |
| 2026-07-18 | exp-C | exp-C-rep20 | 6a5bbcc5c44d001ef3acea3d | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 20, regen seed 120 | 1 → 120 | active |
| 2026-07-18 | exp-C | exp-C-rep21 | 6a5bbcc6c44d001ef3aceb3a | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 21, regen seed 121 | 1 → 121 | active |
| 2026-07-18 | exp-C | exp-C-rep22 | 6a5bbcc8c44d001ef3acffed | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 22, regen seed 122 | 1 → 122 | active |
| 2026-07-18 | exp-C | exp-C-rep23 | 6a5bbccac44d001ef3ad0a85 | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 23, regen seed 123 | 1 → 123 | active |
| 2026-07-18 | exp-C | exp-C-rep24 | 6a5bbccac44d001ef3ad0af2 | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 24, regen seed 124 | 1 → 124 | active |
| 2026-07-18 | exp-C | exp-C-rep25 | 6a5bbcccc44d001ef3ad186c | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 25, regen seed 125 | 1 → 125 | active |
| 2026-07-18 | exp-C | exp-C-rep26 | 6a5bbccec44d001ef3ad2cef | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 26, regen seed 126 | 1 → 126 | active |
| 2026-07-18 | exp-C | exp-C-rep27 | 6a5bbccec44d001ef3ad2d16 | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 27, regen seed 127 | 1 → 127 | active |
| 2026-07-18 | exp-C | exp-C-rep28 | 6a5bbccec44d001ef3ad2d83 | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 28, regen seed 128 | 1 → 128 | active |
| 2026-07-18 | exp-C | exp-C-rep29 | 6a5bbcd2c44d001ef3ad4dd9 | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 29, regen seed 129 | 1 → 129 | active |
| 2026-07-18 | exp-C | exp-C-rep30 | 6a5bbcd4c44d001ef3ad5780 | 6a5bb24f06d0910a77424b0c | duplicate-of 6a5bbc7dc44d001ef3abff3a, rep 30, regen seed 130 | 1 → 130 | active |
| 2026-07-18 | exp-C (SFPE) | exp-C-det-a | 6a5bbcebc44d001ef3ad63a9 | 6a5bb24f06d0910a77424b0c | duplicate-of base, regen seed 101; determinism-evidence pair | 1 -> 101 | active |
| 2026-07-18 | exp-C (SFPE) | exp-C-det-b | 6a5bbcf0c44d001ef3ad6e16 | 6a5bb24f06d0910a77424b0c | duplicate-of base, regen seed 101; determinism-evidence pair | 1 -> 101 | active |
| 2026-07-18 | exp-C (SFPE, best_effort rerun) | exp-C-be-room100-base | 6a5bc174c44d001ef3ad7887 | 6a5bc174c44d001ef3ad7883 | created from exp-C-be-room100, generation seed 11; DUPLICATION BASE (never run) | none (base) | active |
| 2026-07-18 | exp-C-be-pilot | exp-C-be-pilot-rep2 | 6a5bc187c44d001ef3ad7889 | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 2, regen seed 12 | 1 → 12 | active |
| 2026-07-18 | exp-C-be-pilot | exp-C-be-pilot-rep1 | 6a5bc187c44d001ef3ad7888 | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 1, regen seed 11 | 1 → 11 | active |
| 2026-07-18 | exp-C-be-pilot | exp-C-be-pilot-rep3 | 6a5bc187c44d001ef3ad788a | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 3, regen seed 13 | 1 → 13 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep1 | 6a5bc198c44d001ef3add4a5 | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 1, regen seed 101 | 1 → 101 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep3 | 6a5bc198c44d001ef3add4a6 | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 3, regen seed 103 | 1 → 103 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep2 | 6a5bc198c44d001ef3add4a7 | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 2, regen seed 102 | 1 → 102 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep4 | 6a5bc19cc44d001ef3adf4ef | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 4, regen seed 104 | 1 → 104 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep5 | 6a5bc19cc44d001ef3adf526 | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 5, regen seed 105 | 1 → 105 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep6 | 6a5bc1a2c44d001ef3ae22fc | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 6, regen seed 106 | 1 → 106 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep7 | 6a5bc1a2c44d001ef3ae2333 | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 7, regen seed 107 | 1 → 107 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep8 | 6a5bc1a5c44d001ef3ae3ac1 | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 8, regen seed 108 | 1 → 108 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep9 | 6a5bc1a7c44d001ef3ae43d4 | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 9, regen seed 109 | 1 → 109 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep10 | 6a5bc1abc44d001ef3ae6b06 | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 10, regen seed 110 | 1 → 110 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep11 | 6a5bc1abc44d001ef3ae6b16 | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 11, regen seed 111 | 1 → 111 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep12 | 6a5bc1adc44d001ef3ae7790 | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 12, regen seed 112 | 1 → 112 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep13 | 6a5bc1afc44d001ef3ae891e | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 13, regen seed 113 | 1 → 113 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep14 | 6a5bc1b1c44d001ef3ae961a | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 14, regen seed 114 | 1 → 114 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep15 | 6a5bc1b1c44d001ef3ae96ec | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 15, regen seed 115 | 1 → 115 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep16 | 6a5bc1b3c44d001ef3aea947 | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 16, regen seed 116 | 1 → 116 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep17 | 6a5bc1b5c44d001ef3aeb203 | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 17, regen seed 117 | 1 → 117 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep18 | 6a5bc1b5c44d001ef3aeb30f | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 18, regen seed 118 | 1 → 118 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep19 | 6a5bc1b8c44d001ef3aecacb | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 19, regen seed 119 | 1 → 119 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep20 | 6a5bc1b9c44d001ef3aeda55 | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 20, regen seed 120 | 1 → 120 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep21 | 6a5bc1bcc44d001ef3aeefad | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 21, regen seed 121 | 1 → 121 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep22 | 6a5bc1bec44d001ef3aefd7c | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 22, regen seed 122 | 1 → 122 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep23 | 6a5bc1c0c44d001ef3af12d0 | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 23, regen seed 123 | 1 → 123 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep24 | 6a5bc1c2c44d001ef3af1ca0 | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 24, regen seed 124 | 1 → 124 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep25 | 6a5bc1c2c44d001ef3af1dd1 | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 25, regen seed 125 | 1 → 125 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep26 | 6a5bc1c2c44d001ef3af206c | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 26, regen seed 126 | 1 → 126 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep27 | 6a5bc1c6c44d001ef3af38a7 | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 27, regen seed 127 | 1 → 127 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep28 | 6a5bc1c6c44d001ef3af396a | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 28, regen seed 128 | 1 → 128 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep29 | 6a5bc1c8c44d001ef3af52ba | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 29, regen seed 129 | 1 → 129 | active |
| 2026-07-18 | exp-C-be | exp-C-be-rep30 | 6a5bc1cac44d001ef3af5b61 | 6a5bc174c44d001ef3ad7883 | duplicate-of 6a5bc174c44d001ef3ad7887, rep 30, regen seed 130 | 1 → 130 | active |
| 2026-07-18 | exp-B12 (RiMEA T12 stretch) | exp-B12-base | 6a5bc236c44d001ef3af684c | 6a5bc236c44d001ef3af6848 | created from exp-B12-bottleneck, generation seed 1201; DUPLICATION BASE (never run) | none (base) | active |
| 2026-07-18 | exp-B12 | exp-B12-rep1 | 6a5bc249c44d001ef3af684d | 6a5bc236c44d001ef3af6848 | duplicate-of 6a5bc236c44d001ef3af684c, rep 1, regen seed 1201 | 1 → 1201 | active |
| 2026-07-18 | exp-B12 | exp-B12-rep3 | 6a5bc249c44d001ef3af684e | 6a5bc236c44d001ef3af6848 | duplicate-of 6a5bc236c44d001ef3af684c, rep 3, regen seed 1203 | 1 → 1203 | active |
| 2026-07-18 | exp-B12 | exp-B12-rep2 | 6a5bc249c44d001ef3af684f | 6a5bc236c44d001ef3af6848 | duplicate-of 6a5bc236c44d001ef3af684c, rep 2, regen seed 1202 | 1 → 1202 | active |
| 2026-07-18 | exp-B12 | exp-B12-rep4 | 6a5bc25ec44d001ef3b048e4 | 6a5bc236c44d001ef3af6848 | duplicate-of 6a5bc236c44d001ef3af684c, rep 4, regen seed 1204 | 1 → 1204 | active |
| 2026-07-18 | exp-B12 | exp-B12-rep5 | 6a5bc260c44d001ef3b048e5 | 6a5bc236c44d001ef3af6848 | duplicate-of 6a5bc236c44d001ef3af684c, rep 5, regen seed 1205 | 1 → 1205 | active |
| 2026-07-18 | exp-B12 | exp-B12-rep6 | 6a5bc260c44d001ef3b048e6 | 6a5bc236c44d001ef3af6848 | duplicate-of 6a5bc236c44d001ef3af684c, rep 6, regen seed 1206 | 1 → 1206 | active |
| 2026-07-18 | exp-B12 | exp-B12-rep7 | 6a5bc272c44d001ef3b129c6 | 6a5bc236c44d001ef3af6848 | duplicate-of 6a5bc236c44d001ef3af684c, rep 7, regen seed 1207 | 1 → 1207 | active |
| 2026-07-18 | exp-B12 | exp-B12-rep8 | 6a5bc272c44d001ef3b129c8 | 6a5bc236c44d001ef3af6848 | duplicate-of 6a5bc236c44d001ef3af684c, rep 8, regen seed 1208 | 1 → 1208 | active |
| 2026-07-18 | exp-B12 | exp-B12-rep9 | 6a5bc272c44d001ef3b129c7 | 6a5bc236c44d001ef3af6848 | duplicate-of 6a5bc236c44d001ef3af684c, rep 9, regen seed 1209 | 1 → 1209 | active |
| 2026-07-18 | exp-B12 | exp-B12-rep10 | 6a5bc285c44d001ef3b2094f | 6a5bc236c44d001ef3af6848 | duplicate-of 6a5bc236c44d001ef3af684c, rep 10, regen seed 1210 | 1 → 1210 | active |
| 2026-07-18 | exp-B13 (RiMEA T13 stretch) | exp-B13-base | 6a5bc2e9c44d001ef3b25582 | 6a5bc2e9c44d001ef3b2557e | created from exp-B13-stair, generation seed 1301; DUPLICATION BASE (never run) | none (base) | active |
| 2026-07-18 | exp-B13 | exp-B13-rep1 | 6a5bc2f9c44d001ef3b25583 | 6a5bc2e9c44d001ef3b2557e | duplicate-of 6a5bc2e9c44d001ef3b25582, rep 1, regen seed 1301 | 1 → 1301 | active |
| 2026-07-18 | exp-B13 | exp-B13-rep3 | 6a5bc2f9c44d001ef3b25584 | 6a5bc2e9c44d001ef3b2557e | duplicate-of 6a5bc2e9c44d001ef3b25582, rep 3, regen seed 1303 | 1 → 1303 | active |
| 2026-07-18 | exp-B13 | exp-B13-rep2 | 6a5bc2f9c44d001ef3b25585 | 6a5bc2e9c44d001ef3b2557e | duplicate-of 6a5bc2e9c44d001ef3b25582, rep 2, regen seed 1302 | 1 → 1302 | active |
| 2026-07-18 | exp-B13 | exp-B13-rep4 | 6a5bc32ac44d001ef3b3736a | 6a5bc2e9c44d001ef3b2557e | duplicate-of 6a5bc2e9c44d001ef3b25582, rep 4, regen seed 1304 | 1 → 1304 | active |
| 2026-07-18 | exp-B13 | exp-B13-rep5 | 6a5bc32ac44d001ef3b3736b | 6a5bc2e9c44d001ef3b2557e | duplicate-of 6a5bc2e9c44d001ef3b25582, rep 5, regen seed 1305 | 1 → 1305 | active |
| 2026-07-18 | exp-B13 | exp-B13-rep6 | 6a5bc32ac44d001ef3b3736c | 6a5bc2e9c44d001ef3b2557e | duplicate-of 6a5bc2e9c44d001ef3b25582, rep 6, regen seed 1306 | 1 → 1306 | active |
| 2026-07-18 | exp-B13 | exp-B13-rep7 | 6a5bc345c44d001ef3b49132 | 6a5bc2e9c44d001ef3b2557e | duplicate-of 6a5bc2e9c44d001ef3b25582, rep 7, regen seed 1307 | 1 → 1307 | active |
| 2026-07-18 | exp-B13 | exp-B13-rep8 | 6a5bc345c44d001ef3b491d7 | 6a5bc2e9c44d001ef3b2557e | duplicate-of 6a5bc2e9c44d001ef3b25582, rep 8, regen seed 1308 | 1 → 1308 | active |
| 2026-07-18 | exp-B13 | exp-B13-rep9 | 6a5bc345c44d001ef3b491d8 | 6a5bc2e9c44d001ef3b2557e | duplicate-of 6a5bc2e9c44d001ef3b25582, rep 9, regen seed 1309 | 1 → 1309 | active |
| 2026-07-18 | exp-B13 | exp-B13-rep10 | 6a5bc35ec44d001ef3b5b051 | 6a5bc2e9c44d001ef3b2557e | duplicate-of 6a5bc2e9c44d001ef3b25582, rep 10, regen seed 1310 | 1 → 1310 | active |
| 2026-07-18 | exp-B4 (RiMEA T4 stretch) | exp-B4-N50-base | 6a5bc3c9c44d001ef3b60fb6 | 6a5bc3b6c44d001ef3b60fb2 | created from exp-B4-flow with N=50 (model count mutated per battery, logged), generation seed 401; DUPLICATION BASE (never run) | none (base) | active |
| 2026-07-18 | exp-B4-N50 | exp-B4-N50-rep2 | 6a5bc3c9c44d001ef3b60fb8 | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc3c9c44d001ef3b60fb6, rep 2, regen seed 402 | 1 → 402 | active |
| 2026-07-18 | exp-B4-N50 | exp-B4-N50-rep1 | 6a5bc3c9c44d001ef3b60fb7 | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc3c9c44d001ef3b60fb6, rep 1, regen seed 401 | 1 → 401 | active |
| 2026-07-18 | exp-B4-N50 | exp-B4-N50-rep3 | 6a5bc3c9c44d001ef3b60fb9 | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc3c9c44d001ef3b60fb6, rep 3, regen seed 403 | 1 → 403 | active |
| 2026-07-18 | exp-B4-N50 | exp-B4-N50-rep4 | 6a5bc3d4c44d001ef3b656ef | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc3c9c44d001ef3b60fb6, rep 4, regen seed 404 | 1 → 404 | active |
| 2026-07-18 | exp-B4-N50 | exp-B4-N50-rep5 | 6a5bc3d6c44d001ef3b66429 | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc3c9c44d001ef3b60fb6, rep 5, regen seed 405 | 1 → 405 | active |
| 2026-07-18 | exp-B4-N50 | exp-B4-N50-rep6 | 6a5bc3d6c44d001ef3b6642a | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc3c9c44d001ef3b60fb6, rep 6, regen seed 406 | 1 → 406 | active |
| 2026-07-18 | exp-B4-N50 | exp-B4-N50-rep7 | 6a5bc3dec44d001ef3b6a623 | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc3c9c44d001ef3b60fb6, rep 7, regen seed 407 | 1 → 407 | active |
| 2026-07-18 | exp-B4-N50 | exp-B4-N50-rep8 | 6a5bc3e0c44d001ef3b6b1a2 | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc3c9c44d001ef3b60fb6, rep 8, regen seed 408 | 1 → 408 | active |
| 2026-07-18 | exp-B4-N50 | exp-B4-N50-rep9 | 6a5bc3e0c44d001ef3b6b1a3 | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc3c9c44d001ef3b60fb6, rep 9, regen seed 409 | 1 → 409 | active |
| 2026-07-18 | exp-B4-N50 | exp-B4-N50-rep10 | 6a5bc3e8c44d001ef3b6f219 | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc3c9c44d001ef3b60fb6, rep 10, regen seed 410 | 1 → 410 | active |
| 2026-07-18 | exp-B4 (RiMEA T4 stretch) | exp-B4-N150-base | 6a5bc3f3c44d001ef3b714b4 | 6a5bc3b6c44d001ef3b60fb2 | created from exp-B4-flow with N=150 (model count mutated per battery, logged), generation seed 411; DUPLICATION BASE (never run) | none (base) | active |
| 2026-07-18 | exp-B4-N150 | exp-B4-N150-rep3 | 6a5bc3f5c44d001ef3b714b7 | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc3f3c44d001ef3b714b4, rep 3, regen seed 413 | 1 → 413 | active |
| 2026-07-18 | exp-B4-N150 | exp-B4-N150-rep2 | 6a5bc3f5c44d001ef3b714b6 | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc3f3c44d001ef3b714b4, rep 2, regen seed 412 | 1 → 412 | active |
| 2026-07-18 | exp-B4-N150 | exp-B4-N150-rep1 | 6a5bc3f5c44d001ef3b714b5 | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc3f3c44d001ef3b714b4, rep 1, regen seed 411 | 1 → 411 | active |
| 2026-07-18 | exp-B4-N150 | exp-B4-N150-rep4 | 6a5bc40ac44d001ef3b7a678 | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc3f3c44d001ef3b714b4, rep 4, regen seed 414 | 1 → 414 | active |
| 2026-07-18 | exp-B4-N150 | exp-B4-N150-rep5 | 6a5bc40ac44d001ef3b7a679 | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc3f3c44d001ef3b714b4, rep 5, regen seed 415 | 1 → 415 | active |
| 2026-07-18 | exp-B4-N150 | exp-B4-N150-rep6 | 6a5bc40ac44d001ef3b7a67a | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc3f3c44d001ef3b714b4, rep 6, regen seed 416 | 1 → 416 | active |
| 2026-07-18 | exp-B4-N150 | exp-B4-N150-rep7 | 6a5bc422c44d001ef3b836b7 | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc3f3c44d001ef3b714b4, rep 7, regen seed 417 | 1 → 417 | active |
| 2026-07-18 | exp-B4-N150 | exp-B4-N150-rep8 | 6a5bc423c44d001ef3b836b8 | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc3f3c44d001ef3b714b4, rep 8, regen seed 418 | 1 → 418 | active |
| 2026-07-18 | exp-B4-N150 | exp-B4-N150-rep9 | 6a5bc423c44d001ef3b836b9 | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc3f3c44d001ef3b714b4, rep 9, regen seed 419 | 1 → 419 | active |
| 2026-07-18 | exp-B4-N150 | exp-B4-N150-rep10 | 6a5bc447c44d001ef3b8c7e5 | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc3f3c44d001ef3b714b4, rep 10, regen seed 420 | 1 → 420 | active |
| 2026-07-18 | exp-B4 (RiMEA T4 stretch) | exp-B4-N300-base | 6a5bc460c44d001ef3b8f823 | 6a5bc3b6c44d001ef3b60fb2 | created from exp-B4-flow with N=300 (model count mutated per battery, logged), generation seed 421; DUPLICATION BASE (never run) | none (base) | active |
| 2026-07-18 | exp-B4-N300 | exp-B4-N300-rep1 | 6a5bc463c44d001ef3b8f824 | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc460c44d001ef3b8f823, rep 1, regen seed 421 | 1 → 421 | active |
| 2026-07-18 | exp-B4-N300 | exp-B4-N300-rep3 | 6a5bc463c44d001ef3b8f825 | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc460c44d001ef3b8f823, rep 3, regen seed 423 | 1 → 423 | active |
| 2026-07-18 | exp-B4-N300 | exp-B4-N300-rep2 | 6a5bc463c44d001ef3b8f826 | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc460c44d001ef3b8f823, rep 2, regen seed 422 | 1 → 422 | active |
| 2026-07-18 | exp-B4-N300 | exp-B4-N300-rep4 | 6a5bc491c44d001ef3b9ee63 | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc460c44d001ef3b8f823, rep 4, regen seed 424 | 1 → 424 | active |
| 2026-07-18 | exp-B4-N300 | exp-B4-N300-rep5 | 6a5bc491c44d001ef3b9ee64 | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc460c44d001ef3b8f823, rep 5, regen seed 425 | 1 → 425 | active |
| 2026-07-18 | exp-B4-N300 | exp-B4-N300-rep6 | 6a5bc494c44d001ef3b9f9ec | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc460c44d001ef3b8f823, rep 6, regen seed 426 | 1 → 426 | active |
| 2026-07-18 | exp-B4-N300 | exp-B4-N300-rep7 | 6a5bc4bcc44d001ef3badfce | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc460c44d001ef3b8f823, rep 7, regen seed 427 | 1 → 427 | active |
| 2026-07-18 | exp-B4-N300 | exp-B4-N300-rep8 | 6a5bc4bec44d001ef3bae57f | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc460c44d001ef3b8f823, rep 8, regen seed 428 | 1 → 428 | active |
| 2026-07-18 | exp-B4-N300 | exp-B4-N300-rep9 | 6a5bc4c1c44d001ef3baf0bc | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc460c44d001ef3b8f823, rep 9, regen seed 429 | 1 → 429 | active |
| 2026-07-18 | exp-B4-N300 | exp-B4-N300-rep10 | 6a5bc4eec44d001ef3bbd4cc | 6a5bc3b6c44d001ef3b60fb2 | duplicate-of 6a5bc460c44d001ef3b8f823, rep 10, regen seed 430 | 1 → 430 | active |
| 2026-07-21 | exp-D-pilot | exp-D-pilot-rep1 | 6a5fb9d48318dd0f491888bd | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 1, regen seed 291 | 1 → 291 | active |
| 2026-07-21 | exp-D-pilot | exp-D-pilot-rep2 | 6a5fb9d48318dd0f491888bf | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 2, regen seed 292 | 1 → 292 | active |
| 2026-07-21 | exp-D-pilot | exp-D-pilot-rep3 | 6a5fb9d48318dd0f491888be | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 3, regen seed 293 | 1 → 293 | active |
| 2026-07-21 | EXP-D | exp-D-bne-corridor-base | 6a5fb9ab8318dd0f491888bc | exp-D-bne-corridor | base sim, gen seed 290, steps 2500 |  | active |
| 2026-07-21 | exp-D-pilot | exp-D-pilot-rep1 | 6a5fbaae8318dd0f491d29a2 | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 1, regen seed 291 | 1 → 291 | active |
| 2026-07-21 | exp-D-pilot | exp-D-pilot-rep2 | 6a5fbb678318dd0f49202acb | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 2, regen seed 292 | 1 → 292 | active |
| 2026-07-21 | exp-D-pilot | exp-D-pilot-rep1 | 6a5fbb758318dd0f4920629c | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 1, regen seed 291 | 1 → 291 | active |
| 2026-07-21 | exp-D-pilot | exp-D-pilot-rep3 | 6a5fbb758318dd0f4920629e | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 3, regen seed 293 | 1 → 293 | active |
| 2026-07-21 | exp-D-pilot | exp-D-pilot-rep2 | 6a5fbb758318dd0f4920629d | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 2, regen seed 292 | 1 → 292 | active |
| 2026-07-21 | exp-D-pilot | exp-D-pilot-rep3 | 6a5fbc458318dd0f4928885a | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 3, regen seed 293 | 1 → 293 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep1 | 6a5fbd6e8318dd0f492da110 | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 1, regen seed 201 | 1 → 201 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep2 | 6a5fbd6e8318dd0f492da111 | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 2, regen seed 202 | 1 → 202 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep3 | 6a5fbd6e8318dd0f492da112 | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 3, regen seed 203 | 1 → 203 | active |
| 2026-07-21 | EXP-D | exp-D-bne-corridor-n600-base | 6a5fbda78318dd0f492f61f7 | exp-D-bne-corridor-n600 | base sim, gen seed 590, steps 4000 |  | active |
| 2026-07-21 | EXP-D | exp-D-E1-heterospeed-base | 6a5fbdf38318dd0f49308e6c | exp-D-E1-heterospeed | base sim, gen seed 690, steps 2500 |  | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep4 | 6a5fbef28318dd0f4935b6a0 | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 4, regen seed 204 | 1 → 204 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep5 | 6a5fbf1f8318dd0f4936b281 | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 5, regen seed 205 | 1 → 205 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep6 | 6a5fbf388318dd0f49373dad | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 6, regen seed 206 | 1 → 206 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep7 | 6a5fc0958318dd0f493f1110 | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 7, regen seed 207 | 1 → 207 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep8 | 6a5fc0a98318dd0f493fa18a | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 8, regen seed 208 | 1 → 208 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep9 | 6a5fc0b88318dd0f49400fea | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 9, regen seed 209 | 1 → 209 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep10 | 6a5fc1928318dd0f49474a5a | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 10, regen seed 210 | 1 → 210 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep11 | 6a5fc1a08318dd0f4947cc49 | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 11, regen seed 211 | 1 → 211 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep12 | 6a5fc1be8318dd0f4948fa93 | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 12, regen seed 212 | 1 → 212 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep13 | 6a5fc2678318dd0f49501092 | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 13, regen seed 213 | 1 → 213 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep14 | 6a5fc27f8318dd0f4950dfc6 | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 14, regen seed 214 | 1 → 214 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep15 | 6a5fc28d8318dd0f49515b3e | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 15, regen seed 215 | 1 → 215 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep16 | 6a5fc3458318dd0f495887de | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 16, regen seed 216 | 1 → 216 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep17 | 6a5fc3688318dd0f4959b4c0 | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 17, regen seed 217 | 1 → 217 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep18 | 6a5fc3908318dd0f495afe1a | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 18, regen seed 218 | 1 → 218 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep19 | 6a5fc43e8318dd0f4961bf23 | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 19, regen seed 219 | 1 → 219 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep20 | 6a5fc4658318dd0f496317e2 | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 20, regen seed 220 | 1 → 220 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep21 | 6a5fc46e8318dd0f49635dc6 | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 21, regen seed 221 | 1 → 221 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep22 | 6a5fc52c8318dd0f496a80ef | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 22, regen seed 222 | 1 → 222 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep23 | 6a5fc54e8318dd0f496b9de6 | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 23, regen seed 223 | 1 → 223 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep24 | 6a5fc57f8318dd0f496d6d67 | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 24, regen seed 224 | 1 → 224 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep25 | 6a5fc60a8318dd0f4973372d | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 25, regen seed 225 | 1 → 225 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep26 | 6a5fc61d8318dd0f4973fded | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 26, regen seed 226 | 1 → 226 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep27 | 6a5fc6498318dd0f4975cf54 | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 27, regen seed 227 | 1 → 227 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep28 | 6a5fc6ed8318dd0f497c6326 | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 28, regen seed 228 | 1 → 228 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep29 | 6a5fc6f08318dd0f497c7516 | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 29, regen seed 229 | 1 → 229 | active |
| 2026-07-21 | exp-D-main | exp-D-main-rep30 | 6a5fc71d8318dd0f497e62ab | 6a5fb7898318dd0f491888b8 | duplicate-of 6a5fb9ab8318dd0f491888bc, rep 30, regen seed 230 | 1 → 230 | active |
| 2026-07-21 | exp-D-relational | exp-D-relational-rep2 | 6a5fc8a68318dd0f4985fff0 | 6a5fbda78318dd0f492f61f3 | duplicate-of 6a5fbda78318dd0f492f61f7, rep 2, regen seed 502 | 1 → 502 | active |
| 2026-07-21 | exp-D-relational | exp-D-relational-rep1 | 6a5fc8a68318dd0f4985ffef | 6a5fbda78318dd0f492f61f3 | duplicate-of 6a5fbda78318dd0f492f61f7, rep 1, regen seed 501 | 1 → 501 | active |
| 2026-07-21 | exp-D-relational | exp-D-relational-rep3 | 6a5fc8a68318dd0f4985fff1 | 6a5fbda78318dd0f492f61f3 | duplicate-of 6a5fbda78318dd0f492f61f7, rep 3, regen seed 503 | 1 → 503 | active |
| 2026-07-21 | exp-D-relational | exp-D-relational-rep1 | 6a5fc9c079d0685b4bc0320a | 6a5fbda78318dd0f492f61f3 | duplicate-of 6a5fbda78318dd0f492f61f7, rep 1, regen seed 501 | 1 → 501 | active |
| 2026-07-21 | exp-D-relational | exp-D-relational-rep3 | 6a5fc9c079d0685b4bc0320b | 6a5fbda78318dd0f492f61f3 | duplicate-of 6a5fbda78318dd0f492f61f7, rep 3, regen seed 503 | 1 → 503 | active |
| 2026-07-21 | exp-D-relational | exp-D-relational-rep2 | 6a5fc9c079d0685b4bc0320c | 6a5fbda78318dd0f492f61f3 | duplicate-of 6a5fbda78318dd0f492f61f7, rep 2, regen seed 502 | 1 → 502 | active |
| 2026-07-21 | exp-D-relational | exp-D-relational-rep1 | 6a5fca8265a72a40471568f4 | 6a5fbda78318dd0f492f61f3 | duplicate-of 6a5fbda78318dd0f492f61f7, rep 1, regen seed 501 | 1 → 501 | active |
| 2026-07-21 | exp-D-relational | exp-D-relational-rep2 | 6a5fca8265a72a40471568f5 | 6a5fbda78318dd0f492f61f3 | duplicate-of 6a5fbda78318dd0f492f61f7, rep 2, regen seed 502 | 1 → 502 | active |
| 2026-07-21 | exp-D-relational | exp-D-relational-rep3 | 6a5fca8265a72a40471568f6 | 6a5fbda78318dd0f492f61f3 | duplicate-of 6a5fbda78318dd0f492f61f7, rep 3, regen seed 503 | 1 → 503 | active |
| 2026-07-21 | exp-D-relational | exp-D-relational-rep4 | 6a5fcce665a72a404729b747 | 6a5fbda78318dd0f492f61f3 | duplicate-of 6a5fbda78318dd0f492f61f7, rep 4, regen seed 504 | 1 → 504 | active |
| 2026-07-21 | exp-D-relational | exp-D-relational-rep5 | 6a5fccf165a72a404729d13c | 6a5fbda78318dd0f492f61f3 | duplicate-of 6a5fbda78318dd0f492f61f7, rep 5, regen seed 505 | 1 → 505 | active |
| 2026-07-21 | exp-D-relational | exp-D-relational-rep6 | 6a5fccf165a72a404729d13d | 6a5fbda78318dd0f492f61f3 | duplicate-of 6a5fbda78318dd0f492f61f7, rep 6, regen seed 506 | 1 → 506 | active |
| 2026-07-21 | exp-D-relational | exp-D-relational-rep7 | 6a5fcf2465a72a40473e13b0 | 6a5fbda78318dd0f492f61f3 | duplicate-of 6a5fbda78318dd0f492f61f7, rep 7, regen seed 507 | 1 → 507 | active |
| 2026-07-21 | exp-D-relational | exp-D-relational-rep8 | 6a5fcf2765a72a40473e160d | 6a5fbda78318dd0f492f61f3 | duplicate-of 6a5fbda78318dd0f492f61f7, rep 8, regen seed 508 | 1 → 508 | active |
| 2026-07-21 | exp-D-relational | exp-D-relational-rep9 | 6a5fcf2765a72a40473e160e | 6a5fbda78318dd0f492f61f3 | duplicate-of 6a5fbda78318dd0f492f61f7, rep 9, regen seed 509 | 1 → 509 | active |
| 2026-07-21 | exp-D-relational | exp-D-relational-rep10 | 6a5fd16365a72a4047524c92 | 6a5fbda78318dd0f492f61f3 | duplicate-of 6a5fbda78318dd0f492f61f7, rep 10, regen seed 510 | 1 → 510 | active |
| 2026-07-21 | exp-D-E1 | exp-D-E1-rep1 | 6a5fd39465a72a4047592fb6 | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 1, regen seed 601 | 1 → 601 | active |
| 2026-07-21 | exp-D-E1 | exp-D-E1-rep2 | 6a5fd39465a72a4047592fb7 | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 2, regen seed 602 | 1 → 602 | active |
| 2026-07-21 | exp-D-E1 | exp-D-E1-rep3 | 6a5fd39465a72a4047592fb8 | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 3, regen seed 603 | 1 → 603 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep1 | 6a60fc3aff82d466bf9bf59f | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 1, regen seed 601 | 1 → 601 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep3 | 6a60fc3aff82d466bf9bf5a1 | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 3, regen seed 603 | 1 → 603 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep2 | 6a60fc3aff82d466bf9bf5a0 | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 2, regen seed 602 | 1 → 602 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep4 | 6a60fd68ff82d466bfa3c10e | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 4, regen seed 604 | 1 → 604 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep5 | 6a60fd70ff82d466bfa3e5ae | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 5, regen seed 605 | 1 → 605 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep6 | 6a60fd94ff82d466bfa4acd3 | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 6, regen seed 606 | 1 → 606 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep7 | 6a60fe4fff82d466bfac28f1 | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 7, regen seed 607 | 1 → 607 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep8 | 6a60fe51ff82d466bfac3275 | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 8, regen seed 608 | 1 → 608 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep9 | 6a60fe5fff82d466bfacac3b | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 9, regen seed 609 | 1 → 609 | active |
| 2026-07-22 | EXP-F | exp-F-attempt-1-validity-t2 | 6a60ff2fff82d466bfb32f12 | exp-F-fire-attempt-1 | structural-validity sim after turn 2, seed 7001 |  | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep10 | 6a60ff4eff82d466bfb44a14 | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 10, regen seed 610 | 1 → 610 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep11 | 6a60ff4fff82d466bfb45005 | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 11, regen seed 611 | 1 → 611 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep12 | 6a60ff57ff82d466bfb48aae | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 12, regen seed 612 | 1 → 612 | active |
| 2026-07-22 | EXP-F | exp-F-attempt-2-validity-t2 | 6a60ff8bff82d466bfb66782 | exp-F-fire-attempt-2 | structural-validity sim after turn 2, seed 7002 |  | active |
| 2026-07-22 | EXP-F | exp-F-attempt-3-validity-t2 | 6a60ffd0ff82d466bfb80d72 | exp-F-fire-attempt-3 | structural-validity sim after turn 2, seed 7003 |  | active |
| 2026-07-22 | EXP-F | exp-F-attempt-4-validity-t3 | 6a610027ff82d466bfbb1905 | exp-F-fire-attempt-4 | structural-validity sim after turn 3, seed 7004 |  | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep13 | 6a610059ff82d466bfbca559 | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 13, regen seed 613 | 1 → 613 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep14 | 6a61005aff82d466bfbca8ea | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 14, regen seed 614 | 1 → 614 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep15 | 6a61005cff82d466bfbcadab | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 15, regen seed 615 | 1 → 615 | active |
| 2026-07-22 | EXP-F | exp-F-attempt-5-validity-t2 | 6a610064ff82d466bfbcf87e | exp-F-fire-attempt-5 | structural-validity sim after turn 2, seed 7005 |  | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep16 | 6a61014aff82d466bfc45823 | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 16, regen seed 616 | 1 → 616 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep17 | 6a61014fff82d466bfc46804 | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 17, regen seed 617 | 1 → 617 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep18 | 6a610158ff82d466bfc49655 | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 18, regen seed 618 | 1 → 618 | active |
| 2026-07-22 | EXP-F | exp-F-completeness-gate-sim | 6a6101f0ff82d466bfc892a7 | exp-F-completeness-gate | full 10201-tree field, seed 777, steps 400 | 1 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep19 | 6a610286ff82d466bfcd7b3a | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 19, regen seed 619 | 1 → 619 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep20 | 6a610287ff82d466bfcd80eb | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 20, regen seed 620 | 1 → 620 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep21 | 6a6102a8ff82d466bfcf1d0e | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 21, regen seed 621 | 1 → 621 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep22 | 6a610379ff82d466bfd861ea | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 22, regen seed 622 | 1 → 622 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep23 | 6a61037dff82d466bfd8a1e9 | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 23, regen seed 623 | 1 → 623 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep24 | 6a6103a3ff82d466bfda2ce8 | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 24, regen seed 624 | 1 → 624 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep25 | 6a6104d1ff82d466bfe3c5ec | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 25, regen seed 625 | 1 → 625 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep26 | 6a6104d1ff82d466bfe3c668 | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 26, regen seed 626 | 1 → 626 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep27 | 6a6104ecff82d466bfe52e01 | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 27, regen seed 627 | 1 → 627 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep28 | 6a61060cff82d466bfef1921 | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 28, regen seed 628 | 1 → 628 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep29 | 6a610611ff82d466bfef1fc2 | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 29, regen seed 629 | 1 → 629 | active |
| 2026-07-22 | exp-D-E1 | exp-D-E1-rep30 | 6a610639ff82d466bff045a2 | 6a5fbdf38318dd0f49308d38 | duplicate-of 6a5fbdf38318dd0f49308e6c, rep 30, regen seed 630 | 1 → 630 | active |
| 2026-07-22 | EXP-F | exp-F-fire-61-base | 6a61096cff82d466bffc510b | exp-F-fire-reference-61 | base sim for the sweep, steps 400, seed 800 (placement replaced per rep) |  | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep2 | 6a6109a8ff82d466bffc510d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45002, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep1 | 6a6109a8ff82d466bffc510c | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45001, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep3 | 6a6109a8ff82d466bffc510e | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45003, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.59-rep1 | 6a6109d2ff82d466bffd5e77 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45901, N=2195 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.59-rep2 | 6a6109e7ff82d466bffdc4f4 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45902, N=2195 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.59-rep3 | 6a6109e7ff82d466bffdc4f5 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45903, N=2195 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.70-rep1 | 6a610a84ff82d466bf048b52 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47001, N=2605 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.70-rep2 | 6a610ab2ff82d466bf066d9b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47002, N=2605 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.70-rep3 | 6a610afbff82d466bf0972f8 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47003, N=2605 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.59-rep99 | 6a610c6eff82d466bf11a599 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45999, N=2195 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.59-rep99 | 6a610ce6ff82d466bf13cb1a | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45999, N=2195 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep1 | 6a610d7cff82d466bf15f09b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44001, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep3 | 6a610d7cff82d466bf15f09c | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44003, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep2 | 6a610d7cff82d466bf15f09d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44002, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep4 | 6a610d87ff82d466bf16651a | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44004, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep5 | 6a610d91ff82d466bf16d997 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44005, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep6 | 6a610d91ff82d466bf16df6b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44006, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep7 | 6a610d96ff82d466bf170e04 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44007, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep8 | 6a610da1ff82d466bf1776db | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44008, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep9 | 6a610da1ff82d466bf177caf | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44009, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep10 | 6a610dabff82d466bf17f6ff | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44010, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep11 | 6a610db0ff82d466bf182598 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44011, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep12 | 6a610db0ff82d466bf182599 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44012, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep13 | 6a610dbfff82d466bf18c2db | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44013, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep14 | 6a610dc0ff82d466bf18c8af | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44014, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep15 | 6a610dc5ff82d466bf18f175 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44015, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep16 | 6a610dd5ff82d466bf19b77c | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44016, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep17 | 6a610dd9ff82d466bf19e042 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44017, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep18 | 6a610ddaff82d466bf19e616 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44018, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep19 | 6a610de4ff82d466bf1a6066 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44019, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep20 | 6a610de9ff82d466bf1a94d2 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44020, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep21 | 6a610deeff82d466bf1acf11 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44021, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep22 | 6a610df4ff82d466bf1b0380 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44022, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep23 | 6a610df9ff82d466bf1b3219 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44023, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep24 | 6a610e03ff82d466bf1ba697 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44024, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep25 | 6a610e0eff82d466bf1c1541 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44025, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep26 | 6a610e18ff82d466bf1c726a | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44026, N=1488 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-attempt-1-validity | 6a610e17ff82d466bf1c66cc | exp-G-sir-attempt-1 | validity sim seed 8001 |  | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep27 | 6a610e2dff82d466bf1d158b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44027, N=1488 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-attempt-2-validity | 6a610e2fff82d466bf1d2706 | exp-G-sir-attempt-2 | structural-validity sim, seed 8002 |  | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep28 | 6a610e37ff82d466bf1d6145 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44028, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep29 | 6a610e41ff82d466bf1da15a | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44029, N=1488 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.40-rep30 | 6a610e42ff82d466bf1da72e | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44030, N=1488 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-attempt-3-validity | 6a610e48ff82d466bf1dd5c8 | exp-G-sir-attempt-3 | structural-validity sim, seed 8003 |  | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep1 | 6a610e52ff82d466bf1e1007 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44501, N=1674 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-attempt-4-validity | 6a610e61ff82d466bf1e7d3e | exp-G-sir-attempt-4 | structural-validity sim, seed 8004 |  | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep2 | 6a610e66ff82d466bf1eae05 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44502, N=1674 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep3 | 6a610e66ff82d466bf1ebb20 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44503, N=1674 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep4 | 6a610e76ff82d466bf1f4b42 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44504, N=1674 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-attempt-5-validity | 6a610e79ff82d466bf1f5eeb | exp-G-sir-attempt-5 | structural-validity sim, seed 8005 |  | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep5 | 6a610e84ff82d466bf1f7fad | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44505, N=1674 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep6 | 6a610eaaff82d466bf206b82 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44506, N=1674 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep7 | 6a610eaeff82d466bf2085b7 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44507, N=1674 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep8 | 6a610ebbff82d466bf20dae1 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44508, N=1674 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep9 | 6a610ebfff82d466bf20fba3 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44509, N=1674 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep10 | 6a610ed9ff82d466bf21b99d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44510, N=1674 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep11 | 6a610ee9ff82d466bf221554 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44511, N=1674 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep12 | 6a610eeaff82d466bf22226f | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44512, N=1674 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep13 | 6a610f1eff82d466bf23cc41 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44513, N=1674 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep14 | 6a610f28ff82d466bf241451 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44514, N=1674 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep15 | 6a610f37ff82d466bf247d22 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44515, N=1674 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep16 | 6a610f52ff82d466bf2589b8 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44516, N=1674 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep17 | 6a610f56ff82d466bf25b107 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44517, N=1674 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-calib-b0.05 | 6a610f62ff82d466bf26134f | 6a610f62ff82d466bf26134b | beta=0.05 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep18 | 6a610f6bff82d466bf2684bd | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44518, N=1674 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep19 | 6a610f6cff82d466bf268da6 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44519, N=1674 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-calib-b0.1 | 6a610f6eff82d466bf26a152 | 6a610f6eff82d466bf26a14e | beta=0.1 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep20 | 6a610f7bff82d466bf275e32 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44520, N=1674 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-calib-b0.15 | 6a610f7cff82d466bf277502 | 6a610f7cff82d466bf2774fe | beta=0.15 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep21 | 6a610f86ff82d466bf2803c8 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44521, N=1674 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep22 | 6a610f8fff82d466bf28820b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44522, N=1674 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep23 | 6a610fa4ff82d466bf297803 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44523, N=1674 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep24 | 6a610fa5ff82d466bf297e91 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44524, N=1674 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-calib-b0.2 | 6a610fa7ff82d466bf298bb0 | 6a610fa7ff82d466bf298bac | beta=0.2 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-calib-b0.3 | 6a610fbcff82d466bf2a9d34 | 6a610fbcff82d466bf2a9d30 | beta=0.3 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep26 | 6a610fc4ff82d466bf2b139d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44526, N=1674 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep27 | 6a610fcaff82d466bf2b6d77 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44527, N=1674 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep28 | 6a610fd8ff82d466bf2c44ca | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44528, N=1674 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-calib-b0.5 | 6a610fddff82d466bf2c8de6 | 6a610fddff82d466bf2c8de2 | beta=0.5 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep29 | 6a610fedff82d466bf2d7ea4 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44529, N=1674 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep30 | 6a610feeff82d466bf2d8ab1 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 44530, N=1674 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep1 | 6a610ff2ff82d466bf2db995 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45001, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep2 | 6a611008ff82d466bf2ee5b0 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45002, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep3 | 6a61100cff82d466bf2efb89 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45003, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep4 | 6a61100cff82d466bf2f0a1a | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45004, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep5 | 6a611027ff82d466bf303beb | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45005, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep6 | 6a611030ff82d466bf308c04 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45006, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep7 | 6a611045ff82d466bf31750a | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45007, N=1861 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.08 | 6a611043ff82d466bf316679 | 6a611043ff82d466bf316675 | beta=0.08 |  | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep8 | 6a611050ff82d466bf3208bd | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45008, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep9 | 6a611056ff82d466bf32435a | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45009, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep10 | 6a611064ff82d466bf32e7f7 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45010, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep11 | 6a61107aff82d466bf340f93 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45011, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep12 | 6a6110b2ff82d466bf3668a3 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45012, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep13 | 6a6110baff82d466bf36a72c | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45013, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep14 | 6a6110e5ff82d466bf383892 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45014, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep15 | 6a6110fdff82d466bf38fbab | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45015, N=1861 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.12 | 6a6110ffff82d466bf390b09 | 6a6110ffff82d466bf390b05 | beta=0.12 |  | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep16 | 6a611132ff82d466bf3aef3e | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45016, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep17 | 6a611135ff82d466bf3b1b4a | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45017, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep18 | 6a611154ff82d466bf3cf6dc | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45018, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep19 | 6a611164ff82d466bf3dc7bc | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45019, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep20 | 6a611173ff82d466bf3ea787 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45020, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep21 | 6a611176ff82d466bf3ebebb | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45021, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep22 | 6a611195ff82d466bf40a107 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45022, N=1861 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.18 | 6a611193ff82d466bf409276 | 6a611193ff82d466bf409272 | beta=0.18 |  | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep23 | 6a6111aeff82d466bf41f677 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45023, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep24 | 6a6111b9ff82d466bf42863d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45024, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep25 | 6a6111c8ff82d466bf433d58 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45025, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep26 | 6a6111e1ff82d466bf4474df | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45026, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep27 | 6a6111f1ff82d466bf4537f8 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45027, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep28 | 6a6111f8ff82d466bf4579a5 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45028, N=1861 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.25 | 6a61123dff82d466bf484594 | 6a61123dff82d466bf484590 | beta=0.25 |  | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep29 | 6a61123fff82d466bf4854ef | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45029, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.50-rep30 | 6a611241ff82d466bf4860ee | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45030, N=1861 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep1 | 6a611266ff82d466bf49dce9 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45501, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep2 | 6a61126fff82d466bf4a500d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45502, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep3 | 6a6112b1ff82d466bf4dc355 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45503, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep4 | 6a6112b4ff82d466bf4de65a | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45504, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep5 | 6a6112e1ff82d466bf4fa630 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45505, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep6 | 6a6112eaff82d466bf5014e4 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45506, N=2047 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.35 | 6a6112edff82d466bf5034f1 | 6a6112edff82d466bf5034ed | beta=0.35 |  | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep7 | 6a611324ff82d466bf525e23 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45507, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep8 | 6a611339ff82d466bf52c1b2 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45508, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep9 | 6a61136cff82d466bf53e6dc | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45509, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep10 | 6a611391ff82d466bf54f907 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45510, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep11 | 6a6113a0ff82d466bf55ba03 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45511, N=2047 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-lo-b0.145 | 6a61141eff82d466bf598dfd | 6a61141eff82d466bf598df9 | beta=0.145 |  | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep1 | 6a611420ff82d466bf599e02 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8501 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep2 | 6a611420ff82d466bf599e03 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8502 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep3 | 6a611420ff82d466bf599e04 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8503 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep5 | 6a611421ff82d466bf599ece | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8505 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep4 | 6a611421ff82d466bf599ecf | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8504 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep6 | 6a611421ff82d466bf599ed0 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8506 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep7 | 6a611421ff82d466bf599ed1 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8507 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep8 | 6a611421ff82d466bf599ed2 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8508 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep9 | 6a611422ff82d466bf599ed3 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8509 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep10 | 6a611422ff82d466bf599f9d | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8510 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep11 | 6a611422ff82d466bf599f9e | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8511 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep12 | 6a611423ff82d466bf599f9f | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8512 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep13 | 6a611423ff82d466bf599fa0 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8513 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep14 | 6a611423ff82d466bf59a06a | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8514 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep15 | 6a611423ff82d466bf59a06b | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8515 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep16 | 6a611423ff82d466bf59a06c | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8516 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep17 | 6a611424ff82d466bf59a06d | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8517 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep18 | 6a611424ff82d466bf59a35b | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8518 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep19 | 6a611424ff82d466bf59a93a | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8519 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep20 | 6a611424ff82d466bf59a93b | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8520 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep21 | 6a611425ff82d466bf59a93c | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8521 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep22 | 6a611425ff82d466bf59aa06 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8522 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep23 | 6a611425ff82d466bf59aa07 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8523 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep24 | 6a611425ff82d466bf59aa08 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8524 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep25 | 6a611425ff82d466bf59aa09 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8525 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep26 | 6a611426ff82d466bf59aa0a | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8526 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep27 | 6a611426ff82d466bf59aa0b | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8527 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep28 | 6a611426ff82d466bf59aa0c | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8528 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep29 | 6a611426ff82d466bf59aad6 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8529 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-G | exp-G-lo-rep30 | 6a611426ff82d466bf59aad7 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8530 | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep12 | 6a61148aff82d466bf5bbbd8 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45512, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep13 | 6a6114caff82d466bf5ce423 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45513, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep14 | 6a6114cfff82d466bf5d042c | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45514, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep15 | 6a6114f9ff82d466bf5ebc9b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45515, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep16 | 6a611541ff82d466bf61fd6c | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45516, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep17 | 6a611560ff82d466bf6355c3 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45517, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep18 | 6a611573ff82d466bf6425f8 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45518, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep19 | 6a6115a3ff82d466bf664e83 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45519, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep20 | 6a6115c5ff82d466bf67f6ee | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45520, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep21 | 6a6115ecff82d466bf69cf65 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45521, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep22 | 6a611615ff82d466bf6bdfea | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45522, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep23 | 6a611622ff82d466bf6c8013 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45523, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep24 | 6a611670ff82d466bf70610c | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45524, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep25 | 6a61169eff82d466bf72698f | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45525, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep26 | 6a6116a4ff82d466bf72a9a0 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45526, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep27 | 6a611702ff82d466bf76f2b3 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45527, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep28 | 6a611741ff82d466bf79ab62 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45528, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep29 | 6a611765ff82d466bf7b03b9 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45529, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.55-rep30 | 6a611785ff82d466bf7c2402 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45530, N=2047 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep1 | 6a611785ff82d466bf7c2403 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45601, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep2 | 6a6117beff82d466bf7e57e3 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45602, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep3 | 6a6117bfff82d466bf7e600b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45603, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep4 | 6a6117faff82d466bf7ffda6 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45604, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep5 | 6a6118a3ff82d466bf87488a | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45605, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep6 | 6a6118caff82d466bf892161 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45606, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep7 | 6a6118d6ff82d466bf898b5d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45607, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep8 | 6a61191bff82d466bf8c713b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45608, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep9 | 6a61192fff82d466bf8d03fa | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45609, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep10 | 6a611952ff82d466bf8e1929 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45610, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep11 | 6a61196eff82d466bf8e9132 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45611, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep12 | 6a6119a8ff82d466bf8f9854 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45612, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep13 | 6a6119a8ff82d466bf8fa07c | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45613, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep14 | 6a611a20ff82d466bf92bf6b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45614, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep15 | 6a611a21ff82d466bf92c793 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45615, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep16 | 6a611ad8ff82d466bf976dd2 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45616, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep17 | 6a611b08ff82d466bf999008 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45617, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep18 | 6a611b3eff82d466bf9aee96 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45618, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep19 | 6a611b55ff82d466bf9baa18 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45619, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep20 | 6a611bc7ff82d466bf9f9cfd | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45620, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep21 | 6a611bd3ff82d466bfa006f9 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45621, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep22 | 6a611bfcff82d466bfa1c75b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45622, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep23 | 6a611c1bff82d466bfa2ecd8 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45623, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep24 | 6a611c3bff82d466bfa3c8f6 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45624, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep25 | 6a611c6fff82d466bfa4e64c | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45625, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep26 | 6a611d88ff82d466bfae227b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45626, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep27 | 6a611d99ff82d466bfae7c29 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45627, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep28 | 6a611dd0ff82d466bfb0a686 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45628, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep29 | 6a611dd1ff82d466bfb0aeae | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45629, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.56-rep30 | 6a611dd7ff82d466bfb0e7c0 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45630, N=2084 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.57-rep1 | 6a611e1fff82d466bfb480f8 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45701, N=2121 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.57-rep2 | 6a611e44ff82d466bfb65cb3 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45702, N=2121 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.57-rep3 | 6a611e7dff82d466bfb9122c | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45703, N=2121 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.57-rep4 | 6a611ea1ff82d466bfba2c45 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45704, N=2121 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.57-rep5 | 6a611f08ff82d466bfbe28ca | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45705, N=2121 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.57-rep6 | 6a611f0bff82d466bfbe3963 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45706, N=2121 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.57-rep7 | 6a611f73ff82d466bfc14d98 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45707, N=2121 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.57-rep8 | 6a611f8dff82d466bfc23e35 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45708, N=2121 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.57-rep9 | 6a612055ff82d466bfc9a1e6 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45709, N=2121 | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.57-rep10 | 6a612061ff82d466bfca0dc3 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45710, N=2121 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.57-rep7 | 6a625d8988fe71cbc03f8d0d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45707, N=2121 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.57-rep9 | 6a625d8988fe71cbc03f8d0e | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45709, N=2121 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.57-rep10 | 6a625d8988fe71cbc03f8d0f | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45710, N=2121 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.57-rep11 | 6a625e4d88fe71cbc04b403c | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45711, N=2121 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.57-rep12 | 6a625e5188fe71cbc04b829d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45712, N=2121 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.57-rep13 | 6a625e9b88fe71cbc05003e2 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45713, N=2121 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.57-rep14 | 6a625ea788fe71cbc05090ef | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45714, N=2121 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.57-rep15 | 6a625eca88fe71cbc052cd6c | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45715, N=2121 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.57-rep16 | 6a625f1c88fe71cbc0579111 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45716, N=2121 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.57-rep17 | 6a625f9c88fe71cbc05e14be | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45717, N=2121 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.57-rep18 | 6a625fa488fe71cbc05e571f | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45718, N=2121 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.57-rep19 | 6a625fd688fe71cbc060de48 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45719, N=2121 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.57-rep20 | 6a62601588fe71cbc06413ad | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45720, N=2121 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.57-rep21 | 6a62604c88fe71cbc066dd36 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45721, N=2121 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.57-rep22 | 6a62607788fe71cbc06900cf | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45722, N=2121 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.57-rep23 | 6a6260a588fe71cbc06b4598 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45723, N=2121 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.57-rep24 | 6a6260dc88fe71cbc06e06d5 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45724, N=2121 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.57-rep25 | 6a62612488fe71cbc071c946 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45725, N=2121 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.57-rep26 | 6a62614188fe71cbc07325bf | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45726, N=2121 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.57-rep27 | 6a62616788fe71cbc0751790 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45727, N=2121 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.57-rep28 | 6a62618a88fe71cbc076b669 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45728, N=2121 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.57-rep29 | 6a62618e88fe71cbc076e832 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45729, N=2121 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.57-rep30 | 6a6261bd88fe71cbc0792cfb | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45730, N=2121 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep1 | 6a6261bf88fe71cbc07945e0 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45801, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep2 | 6a6261f088fe71cbc07bb7e7 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45802, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep3 | 6a62622c88fe71cbc07ec47a | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45803, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep4 | 6a62625888fe71cbc080f74f | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45804, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep5 | 6a62630388fe71cbc089a367 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45805, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep6 | 6a62632488fe71cbc08b27b6 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45806, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep7 | 6a62633d88fe71cbc08c2d66 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45807, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep8 | 6a6263d388fe71cbc0932afb | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45808, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep9 | 6a6263ed88fe71cbc0946351 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45809, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep10 | 6a62641888fe71cbc0966eb0 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45810, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep11 | 6a62645188fe71cbc0994d18 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45811, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep12 | 6a62648d88fe71cbc09c4d44 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45812, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep13 | 6a62648d88fe71cbc09c55b6 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45813, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep14 | 6a6264d788fe71cbc09ffeb6 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45814, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep15 | 6a6264db88fe71cbc0a0207b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45815, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep16 | 6a62651a88fe71cbc0a3642f | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45816, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep17 | 6a62655788fe71cbc0a67dae | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45817, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep18 | 6a62659a88fe71cbc0a9dab5 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45818, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep19 | 6a6265e988fe71cbc0ade090 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45819, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep20 | 6a62661b88fe71cbc0b06a8e | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45820, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep21 | 6a62664f88fe71cbc0b30ddf | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45821, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep22 | 6a62666588fe71cbc0b43553 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45822, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep23 | 6a62666e88fe71cbc0b4814d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45823, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep24 | 6a6266b188fe71cbc0b7e6c5 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45824, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep25 | 6a6266c788fe71cbc0b90e39 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45825, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep26 | 6a6266ea88fe71cbc0bac52e | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45826, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep27 | 6a62675788fe71cbc0c0798c | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45827, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep28 | 6a62679188fe71cbc0c379b8 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45828, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep29 | 6a6267a488fe71cbc0c45533 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45829, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.58-rep30 | 6a6267fe88fe71cbc0c8fb71 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45830, N=2158 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep1 | 6a62682b88fe71cbc0cb0f41 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45901, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep2 | 6a6268db88fe71cbc0d3e1f8 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45902, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep3 | 6a62690188fe71cbc0d5961f | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45903, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep4 | 6a62691f88fe71cbc0d6febc | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45904, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep5 | 6a62698188fe71cbc0dc06a1 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45905, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep6 | 6a62698788fe71cbc0dc3a26 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45906, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep7 | 6a6269f988fe71cbc0e2101b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45907, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep8 | 6a626a1d88fe71cbc0e3dfc0 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45908, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep9 | 6a626a3c88fe71cbc0e56ab5 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45909, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep10 | 6a626a4188fe71cbc0e59e3a | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45910, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep11 | 6a626b1b88fe71cbc0f0f447 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45911, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep12 | 6a626b6d88fe71cbc0f52e1c | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45912, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep13 | 6a626b8788fe71cbc0f64973 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45913, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep14 | 6a626c0488fe71cbc0fc8f06 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45914, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep15 | 6a626c0e88fe71cbc0fcfea5 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45915, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep16 | 6a626c6188fe71cbc0012fe4 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45916, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep17 | 6a626ca488fe71cbc00481e7 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45917, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep18 | 6a626cb988fe71cbc0057ae6 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45918, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep19 | 6a626cd288fe71cbc006a769 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45919, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep20 | 6a626d2f88fe71cbc00b6a9e | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45920, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep21 | 6a626d5488fe71cbc00d42d9 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45921, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep22 | 6a626d6888fe71cbc00e3342 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45922, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep23 | 6a626d9288fe71cbc01058c3 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45923, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep24 | 6a626e4e88fe71cbc019ce00 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45924, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep25 | 6a626e8a88fe71cbc01cc191 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45925, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep26 | 6a626e9288fe71cbc01d0ed8 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45926, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep27 | 6a626f0888fe71cbc02320e7 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45927, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep28 | 6a626f0988fe71cbc023297e | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45928, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep29 | 6a626f6f88fe71cbc0285c51 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45929, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.59-rep30 | 6a62701188fe71cbc030ada2 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 45930, N=2195 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep1 | 6a62702f88fe71cbc0320513 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46001, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep2 | 6a62705888fe71cbc033f198 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46002, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep3 | 6a6270a688fe71cbc037fb0d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46003, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep4 | 6a6270fe88fe71cbc03c6c94 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46004, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep5 | 6a62711a88fe71cbc03db74d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46005, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep6 | 6a6271a488fe71cbc044be96 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46006, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep7 | 6a62720788fe71cbc049cb47 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46007, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep8 | 6a62722788fe71cbc04b3a20 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46008, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep9 | 6a62723f88fe71cbc04c6319 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46009, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep10 | 6a6272c088fe71cbc0530192 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46010, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep11 | 6a6272e188fe71cbc0547927 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46011, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep12 | 6a62731f88fe71cbc057a574 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46012, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep13 | 6a62738788fe71cbc05d097d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46013, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep14 | 6a62739588fe71cbc05d9dfa | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46014, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep15 | 6a6273ca88fe71cbc0604743 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46015, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep16 | 6a62740888fe71cbc0636ad4 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46016, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep17 | 6a62745188fe71cbc0671a25 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46017, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep18 | 6a6274d188fe71cbc06d9e6a | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46018, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep19 | 6a62754f88fe71cbc073ee47 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46019, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep20 | 6a62756c88fe71cbc0755464 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46020, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep21 | 6a62758d88fe71cbc076dbaa | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46021, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep22 | 6a62765588fe71cbc081227e | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46022, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep23 | 6a62765b88fe71cbc08156e7 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46023, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep24 | 6a62769f88fe71cbc084a624 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46024, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep25 | 6a6276f188fe71cbc088d879 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46025, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep26 | 6a62774988fe71cbc08d596a | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46026, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep27 | 6a6277b188fe71cbc092a33f | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46027, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep28 | 6a6277c088fe71cbc0935aac | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46028, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep29 | 6a6277f988fe71cbc095fb39 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46029, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.60-rep30 | 6a62788588fe71cbc09d1cb6 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46030, N=2233 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.61-rep1 | 6a6278dd88fe71cbc0a194eb | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46101, N=2270 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.61-rep2 | 6a62790688fe71cbc0a37859 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46102, N=2270 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.61-rep3 | 6a62796e88fe71cbc0a8c8c4 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46103, N=2270 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.61-rep4 | 6a6279db88fe71cbc0ae43a3 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46104, N=2270 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.61-rep5 | 6a627a2e88fe71cbc0b2643b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46105, N=2270 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.61-rep6 | 6a627aba88fe71cbc0b965c6 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46106, N=2270 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.61-rep7 | 6a627aba88fe71cbc0b96ea8 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46107, N=2270 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.61-rep8 | 6a627b8e88fe71cbc0c3f0f8 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46108, N=2270 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.61-rep9 | 6a627b9488fe71cbc0c4147d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46109, N=2270 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.61-rep10 | 6a627b9a88fe71cbc0c440e3 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46110, N=2270 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.61-rep11 | 6a627c6d88fe71cbc0cf4862 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46111, N=2270 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.61-rep12 | 6a627c8888fe71cbc0d090e8 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46112, N=2270 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.61-rep13 | 6a627cb788fe71cbc0d2e3cc | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46113, N=2270 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.61-rep14 | 6a627d1388fe71cbc0d79b55 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46114, N=2270 | 1 | active |
| 2026-07-23 | EXP-F | exp-F-p0.61-rep15 | 6a627d5688fe71cbc0daf897 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46115, N=2270 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.61-rep13 | 6a630fc8ad753a52cb138ab2 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46113, N=2270 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.61-rep14 | 6a630fc8ad753a52cb138ab3 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46114, N=2270 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.61-rep15 | 6a630fc8ad753a52cb138ab4 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46115, N=2270 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.61-rep16 | 6a6310b1ad753a52cb1e0423 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46116, N=2270 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.61-rep17 | 6a6310e9ad753a52cb20c193 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46117, N=2270 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.61-rep18 | 6a631113ad753a52cb22cd6f | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46118, N=2270 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.61-rep19 | 6a631146ad753a52cb25703c | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46119, N=2270 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.61-rep20 | 6a63119ead753a52cb2a0d22 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46120, N=2270 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.61-rep21 | 6a6311a6ad753a52cb2a4b4a | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46121, N=2270 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.61-rep22 | 6a6312e1ad753a52cb337353 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46122, N=2270 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.61-rep20 | 6a63225e4ccaa6983a3e426c | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46120, N=2270 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.61-rep22 | 6a63225e4ccaa6983a3e426e | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46122, N=2270 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.61-rep21 | 6a63225e4ccaa6983a3e426d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46121, N=2270 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.61-rep23 | 6a63234d4ccaa6983a491d88 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46123, N=2270 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.61-rep24 | 6a6323564ccaa6983a496491 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46124, N=2270 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.61-rep25 | 6a63235b4ccaa6983a4999d8 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46125, N=2270 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.61-rep26 | 6a6323864ccaa6983a4ba5b4 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46126, N=2270 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.61-rep27 | 6a63243f4ccaa6983a553849 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46127, N=2270 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.61-rep28 | 6a6324784ccaa6983a58077b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46128, N=2270 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.61-rep29 | 6a6324a64ccaa6983a5a36db | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46129, N=2270 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.61-rep30 | 6a63254c4ccaa6983a62d0d4 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46130, N=2270 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep1 | 6a6325534ccaa6983a63061b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46201, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep2 | 6a6325c84ccaa6983a692106 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46202, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep3 | 6a63261d4ccaa6983a6d7a02 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46203, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep4 | 6a6326304ccaa6983a6e491e | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46204, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep5 | 6a6326b74ccaa6983a7531b7 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46205, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep6 | 6a6326ed4ccaa6983a77f18c | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46206, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep7 | 6a6326ff4ccaa6983a78ca1d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46207, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep8 | 6a63277b4ccaa6983a7f3d68 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46208, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep9 | 6a6328424ccaa6983a89a353 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46209, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep10 | 6a6328554ccaa6983a8a45c0 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46210, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep11 | 6a6328574ccaa6983a8a57cd | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46211, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep12 | 6a6329404ccaa6983a95f98a | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46212, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep13 | 6a63296e4ccaa6983a983205 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46213, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep14 | 6a6329b54ccaa6983a9bb85e | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46214, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep15 | 6a6329d54ccaa6983a9d335b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46215, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep16 | 6a632aa04ccaa6983aa75116 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46216, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep17 | 6a632ac34ccaa6983aa90237 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46217, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep18 | 6a632b114ccaa6983aacd0c0 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46218, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep19 | 6a632b9c4ccaa6983ab39e47 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46219, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep20 | 6a632ba84ccaa6983ab41ebc | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46220, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep21 | 6a632bf04ccaa6983ab7abfb | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46221, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep22 | 6a632c9f4ccaa6983ac0cd0e | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46222, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep23 | 6a632cb54ccaa6983ac1c9b7 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46223, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep24 | 6a632d274ccaa6983ac77f84 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46224, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep25 | 6a632dae4ccaa6983acdfbd5 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46225, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep26 | 6a632dc64ccaa6983acf0a8a | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46226, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep27 | 6a632df24ccaa6983ad14305 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46227, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep28 | 6a632e974ccaa6983ad95564 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46228, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep29 | 6a632f194ccaa6983ae007d9 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46229, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.62-rep30 | 6a632f1b4ccaa6983ae019e6 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46230, N=2307 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep1 | 6a632f9a4ccaa6983ae6b149 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46301, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep2 | 6a632fbb4ccaa6983ae86504 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46302, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep3 | 6a63300c4ccaa6983aec8772 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46303, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep4 | 6a6330b74ccaa6983af53b44 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46304, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep5 | 6a6330c14ccaa6983af5a949 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46305, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep6 | 6a6331164ccaa6983af9f572 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46306, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep4 | 6a6331f74ccaa6983a044efe | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46304, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep5 | 6a6331f74ccaa6983a044eff | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46305, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep6 | 6a6331f74ccaa6983a044f00 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46306, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep7 | 6a63332d4ccaa6983a113379 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46307, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep8 | 6a63334c4ccaa6983a128fdc | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46308, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep9 | 6a6333564ccaa6983a12eb8b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46309, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep10 | 6a6334174ccaa6983a1cc4bd | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46310, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep11 | 6a6334174ccaa6983a1cd714 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46311, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep12 | 6a63342a4ccaa6983a1da9f2 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46312, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep13 | 6a6335134ccaa6983a29690b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46313, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep14 | 6a6335434ccaa6983a2bc622 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46314, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep15 | 6a63355d4ccaa6983a2cf4ae | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46315, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep16 | 6a6336034ccaa6983a3583d4 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46316, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep17 | 6a6336424ccaa6983a386a70 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46317, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep18 | 6a6336894ccaa6983a3bff3d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46318, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep19 | 6a6336f14ccaa6983a415545 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46319, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep20 | 6a6336fc4ccaa6983a41d5a0 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46320, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep21 | 6a6337c24ccaa6983a4ba5a7 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46321, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep22 | 6a63380a4ccaa6983a4f0c9d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46322, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep23 | 6a63382d4ccaa6983a50b258 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46323, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep24 | 6a6338ca4ccaa6983a585c4b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46324, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep25 | 6a6338f34ccaa6983a5a5db4 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46325, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep26 | 6a63395a4ccaa6983a5fbce7 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46326, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep27 | 6a6339a94ccaa6983a63db39 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46327, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep28 | 6a6339c24ccaa6983a64f76f | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46328, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep29 | 6a633a684ccaa6983a6dbd97 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46329, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.63-rep30 | 6a633a724ccaa6983a6e101b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46330, N=2344 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep1 | 6a633ae14ccaa6983a73a650 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46401, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep2 | 6a633b504ccaa6983a79036d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46402, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep3 | 6a633bb54ccaa6983a7e158b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46403, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep4 | 6a633bca4ccaa6983a7efe5c | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46404, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep5 | 6a633c204ccaa6983a83652d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46405, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep6 | 6a633cb34ccaa6983a8b1b6e | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46406, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep7 | 6a633ccd4ccaa6983a8c4ebf | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46407, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep8 | 6a633d144ccaa6983a8fd610 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46408, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep9 | 6a633dc54ccaa6983a989a61 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46409, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep10 | 6a633dea4ccaa6983a9a46c2 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46410, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep11 | 6a633e454ccaa6983a9e4723 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46411, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep12 | 6a633ecc4ccaa6983aa4ef54 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46412, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep13 | 6a633ef24ccaa6983aa67675 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46413, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep14 | 6a633f244ccaa6983aa8e666 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46414, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep15 | 6a633fdd4ccaa6983ab1d947 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46415, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep16 | 6a633ff94ccaa6983ab2f9f8 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46416, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep17 | 6a6340184ccaa6983ab45289 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46417, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep18 | 6a6340d84ccaa6983abe4a2a | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46418, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep19 | 6a6340e04ccaa6983abe94ab | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46419, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep20 | 6a63411c4ccaa6983ac17dac | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46420, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep21 | 6a63414b4ccaa6983ac3ac6d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46421, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep22 | 6a6341ed4ccaa6983acbee5e | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46422, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep23 | 6a6342054ccaa6983acd0f0f | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46423, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep24 | 6a6342294ccaa6983aced760 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46424, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep25 | 6a6342d34ccaa6983ad75a81 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46425, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep26 | 6a6342de4ccaa6983ad7c0f2 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46426, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep27 | 6a6343184ccaa6983adab343 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46427, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep28 | 6a6343d94ccaa6983ae4b434 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46428, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep29 | 6a6344164ccaa6983ae78145 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46429, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.64-rep30 | 6a63442f4ccaa6983ae8ab46 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46430, N=2381 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep1 | 6a6344ec4ccaa6983af23327 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46501, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep2 | 6a6344fe4ccaa6983af30aae | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46502, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep3 | 6a63453c4ccaa6983af647af | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46503, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep4 | 6a6345704ccaa6983af8f0e0 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46504, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep5 | 6a6345c64ccaa6983afd43cf | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46505, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep6 | 6a63461b4ccaa6983a01a9aa | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46506, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep7 | 6a6346284ccaa6983a02410b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46507, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep8 | 6a63463b4ccaa6983a031aa6 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46508, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep9 | 6a6346f34ccaa6983a0cc96b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46509, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep10 | 6a6346f54ccaa6983a0cdc58 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46510, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep11 | 6a6347814ccaa6983a13963d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46511, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep12 | 6a6347ec4ccaa6983a18b950 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46512, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep13 | 6a6347ee4ccaa6983a18cc3d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46513, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep14 | 6a6348764ccaa6983a200120 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46514, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep15 | 6a6348ce4ccaa6983a242e37 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46515, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep16 | 6a6348d84ccaa6983a2479e8 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46516, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep17 | 6a63495f4ccaa6983a2b7f7d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46517, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep18 | 6a6349b14ccaa6983a2fbf80 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46518, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep19 | 6a6349d54ccaa6983a31988d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46519, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep20 | 6a634a294ccaa6983a35f4f2 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46520, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep21 | 6a634aac4ccaa6983a3c6327 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46521, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep22 | 6a634af24ccaa6983a3fa3b8 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46522, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep23 | 6a634b324ccaa6983a42dad3 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46523, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep24 | 6a634b8c4ccaa6983a476686 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46524, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep25 | 6a634beb4ccaa6983a4c475f | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46525, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep26 | 6a634c124ccaa6983a4e0d80 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46526, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep27 | 6a634c7f4ccaa6983a535fe1 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46527, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep28 | 6a634cd54ccaa6983a57bc46 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46528, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep29 | 6a634ceb4ccaa6983a58d81b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46529, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.65-rep30 | 6a634d784ccaa6983a604f38 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 46530, N=2419 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep1 | 6a634dbf4ccaa6983a640151 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47001, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep2 | 6a634dd74ccaa6983a651bae | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47002, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep3 | 6a634e684ccaa6983a6c4cc7 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47003, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep4 | 6a634e944ccaa6983a6e2b98 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47004, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep5 | 6a634ebb4ccaa6983a6febd9 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47005, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep6 | 6a634f634ccaa6983a783d0a | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47006, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep7 | 6a634f804ccaa6983a795a4b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47007, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep8 | 6a634f9e4ccaa6983a7ac90c | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47008, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep9 | 6a6350494ccaa6983a8338cd | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47009, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep10 | 6a63505e4ccaa6983a84048e | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47010, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep11 | 6a6350684ccaa6983a847ecf | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47011, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep12 | 6a6351194ccaa6983a8dc480 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47012, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep13 | 6a63514c4ccaa6983a906f11 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47013, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep14 | 6a63515b4ccaa6983a90fdb2 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47014, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep15 | 6a63521c4ccaa6983a9a61f3 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47015, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep16 | 6a6352264ccaa6983a9ab374 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47016, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep17 | 6a6352444ccaa6983a9c1805 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47017, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep18 | 6a6353014ccaa6983aa57c46 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47018, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep19 | 6a63531a4ccaa6983aa68527 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47019, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep20 | 6a6353424ccaa6983aa87858 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47020, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep21 | 6a6353cc4ccaa6983aafc0a9 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47021, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep22 | 6a6353f34ccaa6983ab1b3da | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47022, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep23 | 6a6354074ccaa6983ab293fb | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47023, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep24 | 6a6354a14ccaa6983abaa80c | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47024, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep25 | 6a6354d24ccaa6983abd29dd | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47025, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep26 | 6a6354db4ccaa6983abd7b5e | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47026, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep27 | 6a63556c4ccaa6983ac51f5f | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47027, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep28 | 6a63559d4ccaa6983ac76e40 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47028, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep29 | 6a6355c54ccaa6983ac92451 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47029, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.70-rep30 | 6a6356504ccaa6983ad039b2 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47030, N=2605 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep1 | 6a6356784ccaa6983ad24143 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47501, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep2 | 6a63569a4ccaa6983ad4023a | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47502, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep3 | 6a6357164ccaa6983ada65ef | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47503, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep4 | 6a6357384ccaa6983adbf9c2 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47504, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep5 | 6a6357644ccaa6983ade314b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47505, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep6 | 6a6357e64ccaa6983ae4ccfa | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47506, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep7 | 6a6358184ccaa6983ae70483 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47507, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep8 | 6a6358364ccaa6983ae84106 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47508, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep9 | 6a6358ca4ccaa6983aefd7bb | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47509, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep10 | 6a6358f74ccaa6983af1ee86 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47510, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep11 | 6a6358f74ccaa6983af1f971 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47511, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep12 | 6a6359944ccaa6983af9fd4a | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47512, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep13 | 6a6359c54ccaa6983afc6b65 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47513, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep14 | 6a6359cb4ccaa6983afca1f8 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47514, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep15 | 6a635a694ccaa6983a04bba5 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47515, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep16 | 6a635a904ccaa6983a06860a | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47516, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep17 | 6a635a964ccaa6983a06bc9d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47517, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep18 | 6a635b574ccaa6983a103e74 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47518, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep19 | 6a635b6f4ccaa6983a1123a7 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47519, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep20 | 6a635b704ccaa6983a11397c | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47520, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep21 | 6a635c1c4ccaa6983a1a2d71 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47521, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep22 | 6a635c454ccaa6983a1c0daa | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47522, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep23 | 6a635c4e4ccaa6983a1c6fe5 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47523, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep24 | 6a635cf24ccaa6983a24cb0e | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47524, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep25 | 6a635d194ccaa6983a26c11b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47525, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep26 | 6a635d2c4ccaa6983a279b64 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47526, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep27 | 6a635dd14ccaa6983a2f9453 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47527, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep28 | 6a635dd34ccaa6983a2faa28 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47528, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep29 | 6a635e144ccaa6983a329b3b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47529, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.75-rep30 | 6a635ea74ccaa6983a39cfb6 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 47530, N=2791 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep1 | 6a635eaa4ccaa6983a39fb5f | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48001, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep2 | 6a635eed4ccaa6983a3d40d2 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48002, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep3 | 6a635f7c4ccaa6983a441bb3 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48003, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep4 | 6a635f8b4ccaa6983a449bc0 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48004, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep5 | 6a635fcc4ccaa6983a47791d | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48005, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep6 | 6a6360514ccaa6983a4e33ee | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48006, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep7 | 6a63606a4ccaa6983a4f3fab | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48007, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep8 | 6a63609b4ccaa6983a51b444 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48008, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep9 | 6a63612b4ccaa6983a590669 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48009, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep10 | 6a63613f4ccaa6983a59ef3a | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48010, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep11 | 6a63616b4ccaa6983a5bfb0f | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48011, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep12 | 6a63620a4ccaa6983a637bc4 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48012, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep13 | 6a6362194ccaa6983a642a61 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48013, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep14 | 6a63623a4ccaa6983a65c1ce | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48014, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep15 | 6a6362d04ccaa6983a6d4283 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48015, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep16 | 6a6363054ccaa6983a6f7ce8 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48016, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep17 | 6a63631e4ccaa6983a707d01 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48017, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep18 | 6a6363a44ccaa6983a772c2e | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48018, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep19 | 6a6363e34ccaa6983a7a5b07 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48019, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep20 | 6a6363ed4ccaa6983a7ab828 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48020, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep21 | 6a63646e4ccaa6983a814469 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48021, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep22 | 6a6364b84ccaa6983a850a96 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48022, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep23 | 6a6364c74ccaa6983a85a1eb | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48023, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep24 | 6a6365494ccaa6983a8bff9c | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48024, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep25 | 6a63659b4ccaa6983a8fc5c9 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48025, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep26 | 6a6365a04ccaa6983a8ff45a | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48026, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep27 | 6a6366054ccaa6983a950c1b | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48027, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep28 | 6a6366744ccaa6983a9ad278 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48028, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep29 | 6a6366844ccaa6983a9b8115 | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48029, N=2977 | 1 | active |
| 2026-07-24 | EXP-F | exp-F-p0.80-rep30 | 6a6366ca4ccaa6983a9f016a | 6a61096cff82d466bffc5105 | duplicate-of 6a61096cff82d466bffc510b, manual placement seed 48030, N=2977 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-b0.145 | 6a636b144ccaa6983aa6eae7 | 6a636b144ccaa6983aa6eae3 | beta=0.145 |  | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep1 | 6a636b164ccaa6983aa6eae8 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8501 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep2 | 6a636b164ccaa6983aa6eae9 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8502 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep3 | 6a636b164ccaa6983aa6eaea | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8503 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep4 | 6a636b264ccaa6983aa7bbc5 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8504 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep5 | 6a636b294ccaa6983aa7dd89 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8505 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep6 | 6a636b394ccaa6983aa8960d | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8506 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep7 | 6a636b3f4ccaa6983aa8e237 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8507 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep8 | 6a636b454ccaa6983aa9229a | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8508 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep9 | 6a636b4e4ccaa6983aa988ad | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8509 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep10 | 6a636b4e4ccaa6983aa98977 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8510 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep11 | 6a636b5b4ccaa6983aaa0fbb | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8511 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep12 | 6a636b5b4ccaa6983aaa1085 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8512 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep13 | 6a636b6a4ccaa6983aaac453 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8513 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep14 | 6a636b6d4ccaa6983aaadd74 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8514 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep15 | 6a636b6e4ccaa6983aaadd75 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8515 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep16 | 6a636b744ccaa6983aab267b | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8516 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep17 | 6a636b774ccaa6983aab4cf5 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8517 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep18 | 6a636b804ccaa6983aabb49a | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8518 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep19 | 6a636b804ccaa6983aabb62d | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8519 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep20 | 6a636b8a4ccaa6983aac25ac | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8520 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep21 | 6a636b904ccaa6983aac6c57 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8521 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep22 | 6a636b964ccaa6983aacbba5 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8522 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep23 | 6a636b9c4ccaa6983aacfa76 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8523 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep24 | 6a636ba54ccaa6983aad66d1 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8524 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep25 | 6a636bac4ccaa6983aadafd7 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8525 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep26 | 6a636baf4ccaa6983aadc9c1 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8526 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep27 | 6a636bb84ccaa6983aae348a | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8527 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep28 | 6a636bbf4ccaa6983aae79a3 | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8528 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep29 | 6a636bd14ccaa6983aaf570e | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8529 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-lo-rep30 | 6a636bd54ccaa6983aaf702f | 6a610f08ff82d466bf2307b7 | beta=0.145, U1 seed 8530 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-b0.18 | 6a636be44ccaa6983aafedd4 | 6a636be44ccaa6983aafedd0 | beta=0.18 |  | active |
| 2026-07-24 | EXP-G | exp-G-med-rep1 | 6a636be64ccaa6983aafedd5 | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8501 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep2 | 6a636be64ccaa6983aafedd6 | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8502 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep3 | 6a636be64ccaa6983aafedd7 | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8503 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep4 | 6a636bf34ccaa6983ab07f19 | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8504 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep5 | 6a636bf94ccaa6983ab0b9fd | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8505 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep6 | 6a636bff4ccaa6983ab0f73c | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8506 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep7 | 6a636bff4ccaa6983ab0f73d | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8507 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep8 | 6a636c0c4ccaa6983ab1976a | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8508 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep9 | 6a636c0f4ccaa6983ab1bac0 | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8509 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep10 | 6a636c124ccaa6983ab1da29 | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8510 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep11 | 6a636c1e4ccaa6983ab26455 | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8511 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep12 | 6a636c284ccaa6983ab2c4ee | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8512 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep13 | 6a636c2e4ccaa6983ab2fbe5 | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8513 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep14 | 6a636c2e4ccaa6983ab2fcaf | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8514 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep15 | 6a636c314ccaa6983ab31051 | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8515 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep16 | 6a636c444ccaa6983ab3c28d | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8516 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep17 | 6a636c4a4ccaa6983ab40aca | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8517 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep18 | 6a636c564ccaa6983ab4a4af | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8518 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep19 | 6a636c5d4ccaa6983ab4ea91 | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8519 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep20 | 6a636c604ccaa6983ab50868 | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8520 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep21 | 6a636c694ccaa6983ab56a8e | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8521 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep22 | 6a636c724ccaa6983ab5d620 | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8522 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep23 | 6a636c754ccaa6983ab5e5d5 | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8523 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep24 | 6a636c754ccaa6983ab5e5d6 | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8524 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep25 | 6a636c854ccaa6983ab69812 | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8525 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep26 | 6a636c884ccaa6983ab6b1fc | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8526 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep27 | 6a636c914ccaa6983ab718d8 | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8527 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep28 | 6a636c9b4ccaa6983ab77fb4 | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8528 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep29 | 6a636ca14ccaa6983ab7bdbc | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8529 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-med-rep30 | 6a636ca44ccaa6983ab7d7a6 | 6a610f08ff82d466bf2307b7 | beta=0.18, U1 seed 8530 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-b0.35 | 6a636cb44ccaa6983ab86691 | 6a636cb44ccaa6983ab8668d | beta=0.35 |  | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep1 | 6a636cb64ccaa6983ab86692 | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8501 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep2 | 6a636cb64ccaa6983ab86693 | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8502 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep3 | 6a636cb64ccaa6983ab86694 | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8503 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep4 | 6a636cd84ccaa6983aba0b6d | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8504 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep5 | 6a636ce14ccaa6983aba65b9 | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8505 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep6 | 6a636ceb4ccaa6983abad46f | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8506 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep7 | 6a636cfa4ccaa6983abba094 | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8507 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep8 | 6a636d0a4ccaa6983abc60f2 | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8508 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep9 | 6a636d0a4ccaa6983abc6417 | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8509 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep10 | 6a636d194ccaa6983abd2475 | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8510 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep11 | 6a636d224ccaa6983abd8dac | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8511 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep12 | 6a636d234ccaa6983abd90d1 | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8512 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep13 | 6a636d3b4ccaa6983abea91f | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8513 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep14 | 6a636d3c4ccaa6983abea9e9 | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8514 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep15 | 6a636d3c4ccaa6983abeab7c | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8515 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep16 | 6a636d544ccaa6983abfd510 | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8516 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep17 | 6a636d584ccaa6983abff3b0 | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8517 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep18 | 6a636d5b4ccaa6983ac01250 | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8518 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep19 | 6a636d6d4ccaa6983ac0da88 | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8519 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep20 | 6a636d864ccaa6983ac1f91e | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8520 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep21 | 6a636d894ccaa6983ac2123f | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8521 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep22 | 6a636d934ccaa6983ac27141 | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8522 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep23 | 6a636da24ccaa6983ac30e4a | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8523 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep24 | 6a636da54ccaa6983ac326a2 | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8524 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep25 | 6a636dbf4ccaa6983ac42c18 | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8525 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep26 | 6a636dd14ccaa6983ac4d8d5 | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8526 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep27 | 6a636dd14ccaa6983ac4dcc3 | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8527 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep28 | 6a636dda4ccaa6983ac5275b | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8528 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep29 | 6a636df04ccaa6983ac60010 | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8529 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-hi-rep30 | 6a636e004ccaa6983ac6c77f | 6a610f08ff82d466bf2307b7 | beta=0.35, U1 seed 8530 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-determinism-base | 6a637ad24ccaa6983ac7c456 | 6a637ad14ccaa6983ac7c452 | beta=0.18 |  | active |
| 2026-07-24 | EXP-G | exp-G-determinism-run1 | 6a637ad44ccaa6983ac7c457 | 6a610f08ff82d466bf2307b7 | beta=0.18, seed 8888 | 1 | active |
| 2026-07-24 | EXP-G | exp-G-determinism-run2 | 6a637ada4ccaa6983ac7d730 | 6a610f08ff82d466bf2307b7 | beta=0.18, seed 8888 | 1 | active |
| 2026-07-24 | EXP-E | exp-E-archetype_decision-base | 6a637fe24ccaa6983ac7ea19 | 6a637f334ccaa6983ac7ea09 | strategy=decision |  | active |
| 2026-07-24 | EXP-E | exp-E-archetype_decision-rep301 | 6a637fe44ccaa6983ac7ea1a | 6a637f334ccaa6983ac7ea09 | seed=301, strategy=decision | none (registered at duplication; battery aborted before this rep ran — DB has 0 runs) | active |
| 2026-07-24 | EXP-E | exp-E-archetype_decision-base | 6a6380564ccaa6983ac7ea1b | 6a637f334ccaa6983ac7ea09 | strategy=decision |  | active |
| 2026-07-24 | EXP-E | exp-E-archetype_decision-rep301 | 6a6380584ccaa6983ac7ea1c | 6a637f334ccaa6983ac7ea09 | seed=301, strategy=decision | 1 | active |
| 2026-07-24 | EXP-E | exp-E-none-base | 6a6380c94ccaa6983ac7fa61 | 6a5bb24f06d0910a77424b0c | strategy=none |  | active |
| 2026-07-24 | EXP-E | exp-E-none-rep301 | 6a6380cb4ccaa6983ac7fa62 | 6a5bb24f06d0910a77424b0c | seed=301, strategy=none | 1 | active |
| 2026-07-24 | EXP-E | exp-E-archetype_decision-A2-base | 6a6380ce4ccaa6983ac80496 | 6a637f794ccaa6983ac7ea15 | strategy=decision |  | active |
| 2026-07-24 | EXP-E | exp-E-archetype_decision-A2-rep301 | 6a6380d04ccaa6983ac80497 | 6a637f794ccaa6983ac7ea15 | seed=301, strategy=decision | 1 | active |
| 2026-07-24 | EXP-E | exp-E-individual_decision-base | 6a63810d4ccaa6983ac81366 | 6a637f334ccaa6983ac7ea0d | strategy=decision |  | active |
| 2026-07-24 | EXP-E | exp-E-individual_decision-rep301 | 6a63810f4ccaa6983ac81367 | 6a637f334ccaa6983ac7ea0d | seed=301, strategy=decision | 1 | active |
| 2026-07-24 | EXP-E | exp-E-none-base | 6a63819c4ccaa6983ac81577 | 6a5bb24f06d0910a77424b0c | strategy=none |  | active |
| 2026-07-24 | EXP-E | exp-E-none-rep301 | 6a63819c4ccaa6983ac81578 | 6a5bb24f06d0910a77424b0c | seed=301, strategy=none | 1 | active |
| 2026-07-24 | EXP-E | exp-E-none-rep301 | 6a6381a04ccaa6983ac81fac | 6a5bb24f06d0910a77424b0c | seed=301, strategy=none | 1 | active |
| 2026-07-24 | EXP-E | exp-E-none-base | 6a6381bb4ccaa6983ac829e0 | 6a5bb24f06d0910a77424b0c | strategy=none |  | active |
| 2026-07-24 | EXP-E | exp-E-none-determinism-run1 | 6a6381bb4ccaa6983ac829e1 | 6a5bb24f06d0910a77424b0c | seed 301 | 1 | active |
| 2026-07-24 | EXP-E | exp-E-none-determinism-run2 | 6a6381bf4ccaa6983ac83415 | 6a5bb24f06d0910a77424b0c | seed 301 | 1 | active |
| 2026-07-24 | EXP-E | exp-E-none-base | 6a6384004ccaa6983ac84681 | 6a5bb24f06d0910a77424b0c | strategy=none |  | active |
| 2026-07-24 | EXP-E | exp-E-none-rep302 | 6a6384024ccaa6983ac84682 | 6a5bb24f06d0910a77424b0c | seed=302, strategy=none | 1 | active |
| 2026-07-24 | EXP-E | exp-E-none-rep303 | 6a6384064ccaa6983ac850b6 | 6a5bb24f06d0910a77424b0c | seed=303, strategy=none | 1 | active |
| 2026-07-24 | EXP-E | exp-E-none-rep304 | 6a6384094ccaa6983ac85aea | 6a5bb24f06d0910a77424b0c | seed=304, strategy=none | 1 | active |
| 2026-07-24 | EXP-E | exp-E-none-rep305 | 6a63840c4ccaa6983ac8651e | 6a5bb24f06d0910a77424b0c | seed=305, strategy=none | 1 | active |
| 2026-07-24 | EXP-E | exp-E-archetype_decision-base | 6a63840f4ccaa6983ac86f52 | 6a637f334ccaa6983ac7ea09 | strategy=decision |  | active |
| 2026-07-24 | EXP-E | exp-E-archetype_decision-rep302 | 6a6384114ccaa6983ac86f53 | 6a637f334ccaa6983ac7ea09 | seed=302, strategy=decision | 1 | active |
| 2026-07-24 | EXP-E | exp-E-archetype_decision-rep303 | 6a63843f4ccaa6983ac87fcd | 6a637f334ccaa6983ac7ea09 | seed=303, strategy=decision | 1 | active |
| 2026-07-24 | EXP-E | exp-E-archetype_decision-rep304 | 6a6384724ccaa6983ac8914b | 6a637f334ccaa6983ac7ea09 | seed=304, strategy=decision | 1 | active |
| 2026-07-24 | EXP-E | exp-E-archetype_decision-rep305 | 6a6384a24ccaa6983ac8a2b8 | 6a637f334ccaa6983ac7ea09 | seed=305, strategy=decision | 1 | active |
| 2026-07-24 | EXP-E | exp-E-archetype_decision-A2-base | 6a6384d04ccaa6983ac8b3a9 | 6a637f794ccaa6983ac7ea15 | strategy=decision |  | active |
| 2026-07-24 | EXP-E | exp-E-archetype_decision-A2-rep302 | 6a6384d24ccaa6983ac8b3aa | 6a637f794ccaa6983ac7ea15 | seed=302, strategy=decision | 1 | active |
| 2026-07-24 | EXP-E | exp-E-archetype_decision-A2-rep303 | 6a6384ff4ccaa6983ac8c384 | 6a637f794ccaa6983ac7ea15 | seed=303, strategy=decision | 1 | active |
| 2026-07-24 | EXP-E | exp-E-archetype_decision-A2-rep304 | 6a6385304ccaa6983ac8d4a8 | 6a637f794ccaa6983ac7ea15 | seed=304, strategy=decision | 1 | active |
| 2026-07-24 | EXP-E | exp-E-archetype_decision-A2-rep305 | 6a6385634ccaa6983ac8e532 | 6a637f794ccaa6983ac7ea15 | seed=305, strategy=decision | 1 | active |
| 2026-07-24 | EXP-E | exp-E-individual_decision-base | 6a6385a34ccaa6983ac8f725 | 6a637f334ccaa6983ac7ea0d | strategy=decision |  | active |
| 2026-07-24 | EXP-E | exp-E-individual_decision-rep302 | 6a6385a54ccaa6983ac8f726 | 6a637f334ccaa6983ac7ea0d | seed=302, strategy=decision | 1 | active |
| 2026-07-24 | EXP-E | exp-E-individual_decision-rep303 | 6a6387dc4ccaa6983ac9016e | 6a637f334ccaa6983ac7ea0d | seed=303, strategy=decision | 1 | active |
| 2026-07-24 | EXP-E | exp-E-individual_decision-rep304 | 6a638a4e4ccaa6983ac90bb6 | 6a637f334ccaa6983ac7ea0d | seed=304, strategy=decision | 1 | active |
| 2026-07-24 | EXP-E | exp-E-individual_decision-rep305 | 6a638c794ccaa6983ac915e7 | 6a637f334ccaa6983ac7ea0d | seed=305, strategy=decision | 1 | active |
| 2026-07-24 | EXP-E | exp-E-hybrid-base | 6a638f084ccaa6983ac92018 | 6a6384aa4ccaa6983ac8a6bc | strategy=hybrid |  | active |
| 2026-07-24 | EXP-E | exp-E-hybrid-rep301 | 6a638f084ccaa6983ac92019 | 6a6384aa4ccaa6983ac8a6bc | seed=301, strategy=hybrid | 1 | active |
| 2026-07-24 | EXP-E | exp-E-hybrid-rep302 | 6a638f534ccaa6983ac9320b | 6a6384aa4ccaa6983ac8a6bc | seed=302, strategy=hybrid | 1 | active |
| 2026-07-24 | EXP-E | exp-E-hybrid-rep303 | 6a638fa24ccaa6983ac941d3 | 6a6384aa4ccaa6983ac8a6bc | seed=303, strategy=hybrid | 1 | active |
| 2026-07-24 | EXP-E | exp-E-hybrid-rep304 | 6a638fed4ccaa6983ac94f7c | 6a6384aa4ccaa6983ac8a6bc | seed=304, strategy=hybrid | 1 | active |
| 2026-07-24 | EXP-E | exp-E-hybrid-rep305 | 6a63903f4ccaa6983ac95ece | 6a6384aa4ccaa6983ac8a6bc | seed=305, strategy=hybrid | 1 | active |
| 2026-07-24 | EXP-E | exp-E-archetype_full-base | 6a6390b04ccaa6983ac96e6d | 6a638f404ccaa6983ac92d27 | strategy=full |  | active |
| 2026-07-24 | EXP-E | exp-E-archetype_full-rep301 | 6a6390b24ccaa6983ac96e6e | 6a638f404ccaa6983ac92d27 | seed=301, strategy=full | 1 | active |
| 2026-07-24 | EXP-E | exp-E-archetype_full-rep302 | 6a6391524ccaa6983ac978e4 | 6a638f404ccaa6983ac92d27 | seed=302, strategy=full | 1 | active |
| 2026-07-24 | EXP-D | exp-D-E2-decision-base | 6a63aace4ccaa6983ac9833b | 6a63aa764ccaa6983ac98337 | strategy=archetype_decision |  | active |
| 2026-07-24 | EXP-D | exp-D-E2-decision-rep651 | 6a63aad04ccaa6983ac9833c | 6a63aa764ccaa6983ac98337 | seed=651, strategy=archetype_decision | 1 | active |
| 2026-07-24 | EXP-D | exp-D-E2-decision-base | 6a63b1a54ccaa6983acc4961 | 6a63aa764ccaa6983ac98337 | strategy=archetype_decision |  | active |
| 2026-07-24 | EXP-D | exp-D-E2-decision-rep651 | 6a63b1a74ccaa6983acc4962 | 6a63aa764ccaa6983ac98337 | seed=651, strategy=archetype_decision | 1 | active |
| 2026-07-24 | EXP-D | exp-D-E2-ref-rules-n60-rep671 | 6a63b1c94ccaa6983acc66e1 | 6a63b1824ccaa6983acc495d | gen_seed=671, rules-only ref | 1 | active |
| 2026-07-24 | EXP-D | exp-D-E2-ref-rules-n60-rep672 | 6a63b1dc4ccaa6983accc186 | 6a63b1824ccaa6983acc495d | gen_seed=672, rules-only ref | 1 | active |
| 2026-07-24 | EXP-D | exp-D-E2-ref-rules-n60-rep673 | 6a63b1f04ccaa6983acd11d9 | 6a63b1824ccaa6983acc495d | gen_seed=673, rules-only ref | 1 | active |
| 2026-07-24 | EXP-D | exp-D-E2-decision-rep652 | 6a63b2a54ccaa6983acd8135 | 6a63aa764ccaa6983ac98337 | seed=652, strategy=archetype_decision | 1 | active |
| 2026-07-24 | EXP-D | exp-D-E2-decision-rep653 | 6a63b3944ccaa6983acddfe4 | 6a63aa764ccaa6983ac98337 | seed=653, strategy=archetype_decision | 1 | active |
| 2026-07-22 | EXP-F | exp-F-p0.45-rep25 | 6a610fa9ff82d466bf2998cb | 6a61096cff82d466bffc5105 | duplicate-of the `exp-F-fire-61-base` sim, density sweep rep (D34), seed 800 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.08-rep1 | 6a611045ff82d466bf31839b | 6a611043ff82d466bf316675 | duplicate-of the `exp-G-r0-b0.08` base sim, R0 index-tracing rep (D35), seed 8701 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.08-rep2 | 6a611055ff82d466bf322e81 | 6a611043ff82d466bf316675 | duplicate-of the `exp-G-r0-b0.08` base sim, R0 index-tracing rep (D35), seed 8702 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.08-rep3 | 6a611064ff82d466bf32f688 | 6a611043ff82d466bf316675 | duplicate-of the `exp-G-r0-b0.08` base sim, R0 index-tracing rep (D35), seed 8703 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.08-rep4 | 6a611074ff82d466bf33c957 | 6a611043ff82d466bf316675 | duplicate-of the `exp-G-r0-b0.08` base sim, R0 index-tracing rep (D35), seed 8704 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.08-rep5 | 6a611084ff82d466bf348693 | 6a611043ff82d466bf316675 | duplicate-of the `exp-G-r0-b0.08` base sim, R0 index-tracing rep (D35), seed 8705 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.08-rep6 | 6a611097ff82d466bf355f0d | 6a611043ff82d466bf316675 | duplicate-of the `exp-G-r0-b0.08` base sim, R0 index-tracing rep (D35), seed 8706 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.08-rep7 | 6a6110acff82d466bf3633bd | 6a611043ff82d466bf316675 | duplicate-of the `exp-G-r0-b0.08` base sim, R0 index-tracing rep (D35), seed 8707 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.08-rep8 | 6a6110bfff82d466bf36dea4 | 6a611043ff82d466bf316675 | duplicate-of the `exp-G-r0-b0.08` base sim, R0 index-tracing rep (D35), seed 8708 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.08-rep9 | 6a6110d2ff82d466bf379f61 | 6a611043ff82d466bf316675 | duplicate-of the `exp-G-r0-b0.08` base sim, R0 index-tracing rep (D35), seed 8709 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.08-rep10 | 6a6110e8ff82d466bf38518f | 6a611043ff82d466bf316675 | duplicate-of the `exp-G-r0-b0.08` base sim, R0 index-tracing rep (D35), seed 8710 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.12-rep1 | 6a611101ff82d466bf391252 | 6a6110ffff82d466bf390b05 | duplicate-of the `exp-G-r0-b0.12` base sim, R0 index-tracing rep (D35), seed 8701 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.12-rep2 | 6a611117ff82d466bf39da57 | 6a6110ffff82d466bf390b05 | duplicate-of the `exp-G-r0-b0.12` base sim, R0 index-tracing rep (D35), seed 8702 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.12-rep3 | 6a61112dff82d466bf3aa25c | 6a6110ffff82d466bf390b05 | duplicate-of the `exp-G-r0-b0.12` base sim, R0 index-tracing rep (D35), seed 8703 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.12-rep4 | 6a611139ff82d466bf3b4d43 | 6a6110ffff82d466bf390b05 | duplicate-of the `exp-G-r0-b0.12` base sim, R0 index-tracing rep (D35), seed 8704 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.12-rep5 | 6a611146ff82d466bf3c1c90 | 6a6110ffff82d466bf390b05 | duplicate-of the `exp-G-r0-b0.12` base sim, R0 index-tracing rep (D35), seed 8705 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.12-rep6 | 6a611152ff82d466bf3cd605 | 6a6110ffff82d466bf390b05 | duplicate-of the `exp-G-r0-b0.12` base sim, R0 index-tracing rep (D35), seed 8706 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.12-rep7 | 6a611162ff82d466bf3da553 | 6a6110ffff82d466bf390b05 | duplicate-of the `exp-G-r0-b0.12` base sim, R0 index-tracing rep (D35), seed 8707 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.12-rep8 | 6a61116eff82d466bf3e6611 | 6a6110ffff82d466bf390b05 | duplicate-of the `exp-G-r0-b0.12` base sim, R0 index-tracing rep (D35), seed 8708 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.12-rep9 | 6a61117aff82d466bf3f09b0 | 6a6110ffff82d466bf390b05 | duplicate-of the `exp-G-r0-b0.12` base sim, R0 index-tracing rep (D35), seed 8709 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.12-rep10 | 6a611187ff82d466bf3fd1b5 | 6a6110ffff82d466bf390b05 | duplicate-of the `exp-G-r0-b0.12` base sim, R0 index-tracing rep (D35), seed 8710 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.18-rep1 | 6a611195ff82d466bf40af98 | 6a611193ff82d466bf409272 | duplicate-of the `exp-G-r0-b0.18` base sim, R0 index-tracing rep (D35), seed 8701 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.18-rep2 | 6a6111a5ff82d466bf417ee5 | 6a611193ff82d466bf409272 | duplicate-of the `exp-G-r0-b0.18` base sim, R0 index-tracing rep (D35), seed 8702 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.18-rep3 | 6a6111b5ff82d466bf424e33 | 6a611193ff82d466bf409272 | duplicate-of the `exp-G-r0-b0.18` base sim, R0 index-tracing rep (D35), seed 8703 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.18-rep4 | 6a6111c4ff82d466bf4307a9 | 6a611193ff82d466bf409272 | duplicate-of the `exp-G-r0-b0.18` base sim, R0 index-tracing rep (D35), seed 8704 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.18-rep5 | 6a6111d1ff82d466bf43c11f | 6a611193ff82d466bf409272 | duplicate-of the `exp-G-r0-b0.18` base sim, R0 index-tracing rep (D35), seed 8705 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.18-rep6 | 6a6111e1ff82d466bf44734c | 6a611193ff82d466bf409272 | duplicate-of the `exp-G-r0-b0.18` base sim, R0 index-tracing rep (D35), seed 8706 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.18-rep7 | 6a6111f0ff82d466bf45340a | 6a611193ff82d466bf409272 | duplicate-of the `exp-G-r0-b0.18` base sim, R0 index-tracing rep (D35), seed 8707 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.18-rep8 | 6a611200ff82d466bf45ed81 | 6a611193ff82d466bf409272 | duplicate-of the `exp-G-r0-b0.18` base sim, R0 index-tracing rep (D35), seed 8708 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.18-rep9 | 6a611211ff82d466bf46cb5e | 6a611193ff82d466bf409272 | duplicate-of the `exp-G-r0-b0.18` base sim, R0 index-tracing rep (D35), seed 8709 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.18-rep10 | 6a611227ff82d466bf479363 | 6a611193ff82d466bf409272 | duplicate-of the `exp-G-r0-b0.18` base sim, R0 index-tracing rep (D35), seed 8710 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.25-rep1 | 6a61123fff82d466bf484cdd | 6a61123dff82d466bf484590 | duplicate-of the `exp-G-r0-b0.25` base sim, R0 index-tracing rep (D35), seed 8701 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.25-rep2 | 6a611255ff82d466bf491c2c | 6a61123dff82d466bf484590 | duplicate-of the `exp-G-r0-b0.25` base sim, R0 index-tracing rep (D35), seed 8702 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.25-rep3 | 6a611267ff82d466bf49ec34 | 6a61123dff82d466bf484590 | duplicate-of the `exp-G-r0-b0.25` base sim, R0 index-tracing rep (D35), seed 8703 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.25-rep4 | 6a611277ff82d466bf4ab4f0 | 6a61123dff82d466bf484590 | duplicate-of the `exp-G-r0-b0.25` base sim, R0 index-tracing rep (D35), seed 8704 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.25-rep5 | 6a611287ff82d466bf4b966b | 6a61123dff82d466bf484590 | duplicate-of the `exp-G-r0-b0.25` base sim, R0 index-tracing rep (D35), seed 8705 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.25-rep6 | 6a611299ff82d466bf4c77e6 | 6a61123dff82d466bf484590 | duplicate-of the `exp-G-r0-b0.25` base sim, R0 index-tracing rep (D35), seed 8706 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.25-rep7 | 6a6112a9ff82d466bf4d515f | 6a61123dff82d466bf484590 | duplicate-of the `exp-G-r0-b0.25` base sim, R0 index-tracing rep (D35), seed 8707 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.25-rep8 | 6a6112b5ff82d466bf4df728 | 6a61123dff82d466bf484590 | duplicate-of the `exp-G-r0-b0.25` base sim, R0 index-tracing rep (D35), seed 8708 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.25-rep9 | 6a6112cbff82d466bf4ec66d | 6a61123dff82d466bf484590 | duplicate-of the `exp-G-r0-b0.25` base sim, R0 index-tracing rep (D35), seed 8709 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.25-rep10 | 6a6112ddff82d466bf4f75aa | 6a61123dff82d466bf484590 | duplicate-of the `exp-G-r0-b0.25` base sim, R0 index-tracing rep (D35), seed 8710 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.35-rep1 | 6a6112efff82d466bf5054fa | 6a6112edff82d466bf5034ed | duplicate-of the `exp-G-r0-b0.35` base sim, R0 index-tracing rep (D35), seed 8701 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.35-rep2 | 6a611302ff82d466bf511c3d | 6a6112edff82d466bf5034ed | duplicate-of the `exp-G-r0-b0.35` base sim, R0 index-tracing rep (D35), seed 8702 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.35-rep3 | 6a611318ff82d466bf51eb82 | 6a6112edff82d466bf5034ed | duplicate-of the `exp-G-r0-b0.35` base sim, R0 index-tracing rep (D35), seed 8703 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.35-rep4 | 6a61132bff82d466bf5292be | 6a6112edff82d466bf5034ed | duplicate-of the `exp-G-r0-b0.35` base sim, R0 index-tracing rep (D35), seed 8704 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.35-rep5 | 6a611353ff82d466bf5349fe | 6a6112edff82d466bf5034ed | duplicate-of the `exp-G-r0-b0.35` base sim, R0 index-tracing rep (D35), seed 8705 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.35-rep6 | 6a611372ff82d466bf54013e | 6a6112edff82d466bf5034ed | duplicate-of the `exp-G-r0-b0.35` base sim, R0 index-tracing rep (D35), seed 8706 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.35-rep7 | 6a61138bff82d466bf54c881 | 6a6112edff82d466bf5034ed | duplicate-of the `exp-G-r0-b0.35` base sim, R0 index-tracing rep (D35), seed 8707 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.35-rep8 | 6a61139eff82d466bf559fc9 | 6a6112edff82d466bf5034ed | duplicate-of the `exp-G-r0-b0.35` base sim, R0 index-tracing rep (D35), seed 8708 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.35-rep9 | 6a6113adff82d466bf565709 | 6a6112edff82d466bf5034ed | duplicate-of the `exp-G-r0-b0.35` base sim, R0 index-tracing rep (D35), seed 8709 | 1 | active |
| 2026-07-22 | EXP-G | exp-G-r0-b0.35-rep10 | 6a6113c0ff82d466bf573b07 | 6a6112edff82d466bf5034ed | duplicate-of the `exp-G-r0-b0.35` base sim, R0 index-tracing rep (D35), seed 8710 | 1 | active |
| 2026-08-03 | EXP-C-v2 | exp-C-v2-base | 6a70f048b89eb8c667ee53a2 | exp-C-v2-room100 | ensemble base, created+auto-generated seed 424201 (D50) | 0 | active |
| 2026-08-03 | exp-smoke | exp-smoke-det-a | 6a70f10eb89eb8c667ee53a3 | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f048b89eb8c667ee53a2, PUT-seed 11 | 1 → 11 | final |
| 2026-08-03 | exp-smoke | exp-smoke-det-b | 6a70f11fb89eb8c667ee94f9 | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f048b89eb8c667ee53a2, PUT-seed 11 | 1 → 11 | final |
| 2026-08-03 | exp-smoke | exp-smoke-det-c | 6a70f12fb89eb8c667eed64f | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f048b89eb8c667ee53a2, PUT-seed 12 | 1 → 12 | final |
| 2026-08-03 | exp-smoke | exp-smoke-det-a | 6a70f14db89eb8c667ef17a5 | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f048b89eb8c667ee53a2, PUT-seed 21 | 1 → 21 | final |
| 2026-08-03 | exp-smoke | exp-smoke-det-b | 6a70f15fb89eb8c667ef58fb | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f048b89eb8c667ee53a2, PUT-seed 21 | 1 → 21 | final |
| 2026-08-03 | exp-smoke | exp-smoke-det-c | 6a70f16fb89eb8c667ef9a51 | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f048b89eb8c667ee53a2, PUT-seed 22 | 1 → 22 | final |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep1 | 6a70f1c7b89eb8c667efdba7 | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f048b89eb8c667ee53a2, rep 1, regen seed 11 | 1 → 11 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep2 | 6a70f1c7b89eb8c667efdba8 | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f048b89eb8c667ee53a2, rep 2, regen seed 12 | 1 → 12 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep3 | 6a70f1c7b89eb8c667efdba9 | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f048b89eb8c667ee53a2, rep 3, regen seed 13 | 1 → 13 | active |
| 2026-08-03 | EXP-C-v2 | exp-C-v2-base2 | 6a70f25bb89eb8c667f0a099 | exp-C-v2-room100 | ensemble base round 2 after pilot speed recalibration 0.91->0.86 (D51) | 0 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep1 | 6a70f268b89eb8c667f0a09a | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 1, regen seed 11 | 1 → 11 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep2 | 6a70f268b89eb8c667f0a09b | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 2, regen seed 12 | 1 → 12 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep3 | 6a70f268b89eb8c667f0a09c | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 3, regen seed 13 | 1 → 13 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep1 | 6a70f2e7b89eb8c667f16538 | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 1, regen seed 101 | 1 → 101 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep3 | 6a70f2e7b89eb8c667f1653a | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 3, regen seed 103 | 1 → 103 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep2 | 6a70f2e7b89eb8c667f16539 | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 2, regen seed 102 | 1 → 102 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep4 | 6a70f2f4b89eb8c667f22837 | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 4, regen seed 104 | 1 → 104 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep5 | 6a70f2f4b89eb8c667f228af | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 5, regen seed 105 | 1 → 105 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep6 | 6a70f2f6b89eb8c667f23ce8 | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 6, regen seed 106 | 1 → 106 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep7 | 6a70f309b89eb8c667f2e4bf | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 7, regen seed 107 | 1 → 107 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep8 | 6a70f309b89eb8c667f2e4c0 | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 8, regen seed 108 | 1 → 108 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep9 | 6a70f30db89eb8c667f306da | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 9, regen seed 109 | 1 → 109 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep10 | 6a70f321b89eb8c667f3af4a | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 10, regen seed 110 | 1 → 110 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep11 | 6a70f321b89eb8c667f3af91 | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 11, regen seed 111 | 1 → 111 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep12 | 6a70f324b89eb8c667f3c10b | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 12, regen seed 112 | 1 → 112 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep13 | 6a70f330b89eb8c667f47494 | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 13, regen seed 113 | 1 → 113 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep14 | 6a70f332b89eb8c667f48175 | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 14, regen seed 114 | 1 → 114 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep15 | 6a70f333b89eb8c667f4863c | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 15, regen seed 115 | 1 → 115 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep16 | 6a70f33fb89eb8c667f527be | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 16, regen seed 116 | 1 → 116 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep17 | 6a70f342b89eb8c667f54c6f | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 17, regen seed 117 | 1 → 117 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep18 | 6a70f343b89eb8c667f552ef | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 18, regen seed 118 | 1 → 118 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep19 | 6a70f34fb89eb8c667f5ef5a | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 19, regen seed 119 | 1 → 119 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep20 | 6a70f353b89eb8c667f60fff | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 20, regen seed 120 | 1 → 120 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep21 | 6a70f354b89eb8c667f61816 | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 21, regen seed 121 | 1 → 121 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep22 | 6a70f360b89eb8c667f6af28 | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 22, regen seed 122 | 1 → 122 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep23 | 6a70f362b89eb8c667f6c1a5 | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 23, regen seed 123 | 1 → 123 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep24 | 6a70f364b89eb8c667f6e1ae | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 24, regen seed 124 | 1 → 124 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep25 | 6a70f371b89eb8c667f77a0e | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 25, regen seed 125 | 1 → 125 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep26 | 6a70f372b89eb8c667f78a3e | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 26, regen seed 126 | 1 → 126 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep27 | 6a70f375b89eb8c667f7a37e | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 27, regen seed 127 | 1 → 127 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep28 | 6a70f381b89eb8c667f83928 | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 28, regen seed 128 | 1 → 128 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep29 | 6a70f385b89eb8c667f85b23 | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 29, regen seed 129 | 1 → 129 | active |
| 2026-08-03 | exp-C-v2 | exp-C-v2-rep30 | 6a70f386b89eb8c667f85d59 | 6a70f047b89eb8c667ee539e | duplicate-of 6a70f25bb89eb8c667f0a099, rep 30, regen seed 130 | 1 → 130 | active |
| 2026-08-03 | EXP-B-v2 | exp-B1-v2-corridor-base | 6a70f415b89eb8c667f91001 | 6a70f389b89eb8c667f87881 | ensemble base, created+auto-generated seed 424200 (D50) | 0 | active |
| 2026-08-03 | EXP-B-v2 | exp-B5-v2-reaction-room-base | 6a70f415b89eb8c667f91003 | 6a70f415b89eb8c667f91002 | ensemble base, created+auto-generated seed 424200 (D50) | 0 | active |
| 2026-08-03 | EXP-B-v2 | exp-B6-v2-corner-base | 6a70f415b89eb8c667f91005 | 6a70f415b89eb8c667f91004 | ensemble base, created+auto-generated seed 424200 (D50) | 0 | active |
| 2026-08-03 | EXP-B-v2 | exp-B7-v2-speeds-base | 6a70f416b89eb8c667f91007 | 6a70f416b89eb8c667f91006 | ensemble base, created+auto-generated seed 424200 (D50) | 0 | active |
| 2026-08-03 | EXP-B-v2 | exp-B10-v2-exits-base | 6a70f418b89eb8c667f91009 | 6a70f418b89eb8c667f91008 | ensemble base, created+auto-generated seed 424200 (D50) | 0 | active |
| 2026-08-03 | EXP-B-v2 | exp-B4-v2-base-N50 | 6a70f418b89eb8c667f9100b | 6a70f418b89eb8c667f9100a | ensemble base, created+auto-generated seed 424260 (D50) | 0 | active |
| 2026-08-03 | EXP-B-v2 | exp-B4-v2-base-N150 | 6a70f418b89eb8c667f9100c | 6a70f418b89eb8c667f9100a | ensemble base, created+auto-generated seed 424360 (D50) | 0 | active |
| 2026-08-03 | EXP-B-v2 | exp-B4-v2-base-N300 | 6a70f41ab89eb8c667f9100d | 6a70f418b89eb8c667f9100a | ensemble base, created+auto-generated seed 424510 (D50) | 0 | active |
| 2026-08-03 | EXP-B-v2 | exp-B12-v2-bottleneck-base | 6a70f41cb89eb8c667f9100f | 6a70f41cb89eb8c667f9100e | ensemble base, created+auto-generated seed 424200 (D50) | 0 | active |
| 2026-08-03 | EXP-B-v2 | exp-B13-v2-stair-base | 6a70f41eb89eb8c667f91011 | 6a70f41eb89eb8c667f91010 | ensemble base, created+auto-generated seed 424200 (D50) | 0 | active |
| 2026-08-03 | exp-B1-v2 | exp-B1-v2-rep1 | 6a70f44ab89eb8c667f91012 | 6a70f389b89eb8c667f87881 | duplicate-of 6a70f415b89eb8c667f91001, rep 1, regen seed 1101 | 1 → 1101 | active |
| 2026-08-03 | exp-B1-v2 | exp-B1-v2-rep3 | 6a70f44ab89eb8c667f91013 | 6a70f389b89eb8c667f87881 | duplicate-of 6a70f415b89eb8c667f91001, rep 3, regen seed 1103 | 1 → 1103 | active |
| 2026-08-03 | exp-B1-v2 | exp-B1-v2-rep2 | 6a70f44ab89eb8c667f91014 | 6a70f389b89eb8c667f87881 | duplicate-of 6a70f415b89eb8c667f91001, rep 2, regen seed 1102 | 1 → 1102 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep1 | 6a70f44db89eb8c667f9185b | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 1, regen seed 1501 | 1 → 1501 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep3 | 6a70f44db89eb8c667f9185c | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 3, regen seed 1503 | 1 → 1503 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep2 | 6a70f44db89eb8c667f9185d | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 2, regen seed 1502 | 1 → 1502 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep4 | 6a70f451b89eb8c667f94900 | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 4, regen seed 1504 | 1 → 1504 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep5 | 6a70f451b89eb8c667f94901 | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 5, regen seed 1505 | 1 → 1505 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep6 | 6a70f451b89eb8c667f94902 | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 6, regen seed 1506 | 1 → 1506 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep7 | 6a70f457b89eb8c667f9829b | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 7, regen seed 1507 | 1 → 1507 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep8 | 6a70f457b89eb8c667f9829c | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 8, regen seed 1508 | 1 → 1508 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep9 | 6a70f457b89eb8c667f9829d | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 9, regen seed 1509 | 1 → 1509 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep10 | 6a70f45cb89eb8c667f9ba02 | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 10, regen seed 1510 | 1 → 1510 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep11 | 6a70f45cb89eb8c667f9ba03 | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 11, regen seed 1511 | 1 → 1511 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep12 | 6a70f45cb89eb8c667f9ba04 | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 12, regen seed 1512 | 1 → 1512 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep13 | 6a70f460b89eb8c667f9f22a | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 13, regen seed 1513 | 1 → 1513 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep14 | 6a70f462b89eb8c667f9f9ee | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 14, regen seed 1514 | 1 → 1514 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep15 | 6a70f462b89eb8c667f9fa6f | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 15, regen seed 1515 | 1 → 1515 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep16 | 6a70f464b89eb8c667fa100d | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 16, regen seed 1516 | 1 → 1516 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep17 | 6a70f466b89eb8c667fa265f | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 17, regen seed 1517 | 1 → 1517 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep18 | 6a70f46ab89eb8c667fa447d | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 18, regen seed 1518 | 1 → 1518 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep19 | 6a70f46ab89eb8c667fa45b9 | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 19, regen seed 1519 | 1 → 1519 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep20 | 6a70f46db89eb8c667fa51ab | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 20, regen seed 1520 | 1 → 1520 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep21 | 6a70f471b89eb8c667fa7485 | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 21, regen seed 1521 | 1 → 1521 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep22 | 6a70f471b89eb8c667fa74f4 | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 22, regen seed 1522 | 1 → 1522 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep23 | 6a70f473b89eb8c667fa7d7f | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 23, regen seed 1523 | 1 → 1523 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep24 | 6a70f479b89eb8c667faad0c | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 24, regen seed 1524 | 1 → 1524 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep25 | 6a70f47ab89eb8c667faad79 | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 25, regen seed 1525 | 1 → 1525 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep26 | 6a70f47bb89eb8c667fab58f | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 26, regen seed 1526 | 1 → 1526 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep27 | 6a70f482b89eb8c667fae010 | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 27, regen seed 1527 | 1 → 1527 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep28 | 6a70f483b89eb8c667fae04d | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 28, regen seed 1528 | 1 → 1528 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep29 | 6a70f486b89eb8c667faefa5 | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 29, regen seed 1529 | 1 → 1529 | active |
| 2026-08-03 | exp-B5-v2 | exp-B5-v2-rep30 | 6a70f48bb89eb8c667fb14bc | 6a70f415b89eb8c667f91002 | duplicate-of 6a70f415b89eb8c667f91003, rep 30, regen seed 1530 | 1 → 1530 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep1 | 6a70f495b89eb8c667fb2634 | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 1, regen seed 1601 | 1 → 1601 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep3 | 6a70f495b89eb8c667fb2635 | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 3, regen seed 1603 | 1 → 1603 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep2 | 6a70f495b89eb8c667fb2636 | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 2, regen seed 1602 | 1 → 1602 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep4 | 6a70f49bb89eb8c667fb407c | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 4, regen seed 1604 | 1 → 1604 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep5 | 6a70f49bb89eb8c667fb407d | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 5, regen seed 1605 | 1 → 1605 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep6 | 6a70f49bb89eb8c667fb407e | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 6, regen seed 1606 | 1 → 1606 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep7 | 6a70f49fb89eb8c667fb5a6d | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 7, regen seed 1607 | 1 → 1607 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep8 | 6a70f4a0b89eb8c667fb5a6e | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 8, regen seed 1608 | 1 → 1608 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep9 | 6a70f4a0b89eb8c667fb5ace | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 9, regen seed 1609 | 1 → 1609 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep10 | 6a70f4a4b89eb8c667fb747d | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 10, regen seed 1610 | 1 → 1610 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep11 | 6a70f4a4b89eb8c667fb747e | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 11, regen seed 1611 | 1 → 1611 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep12 | 6a70f4a4b89eb8c667fb7539 | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 12, regen seed 1612 | 1 → 1612 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep13 | 6a70f4a8b89eb8c667fb8e75 | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 13, regen seed 1613 | 1 → 1613 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep14 | 6a70f4a8b89eb8c667fb8e76 | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 14, regen seed 1614 | 1 → 1614 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep15 | 6a70f4a8b89eb8c667fb90a5 | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 15, regen seed 1615 | 1 → 1615 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep16 | 6a70f4acb89eb8c667fba6ef | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 16, regen seed 1616 | 1 → 1616 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep17 | 6a70f4acb89eb8c667fba837 | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 17, regen seed 1617 | 1 → 1617 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep18 | 6a70f4acb89eb8c667fba9c3 | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 18, regen seed 1618 | 1 → 1618 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep19 | 6a70f4b0b89eb8c667fbc275 | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 19, regen seed 1619 | 1 → 1619 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep20 | 6a70f4b0b89eb8c667fbc276 | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 20, regen seed 1620 | 1 → 1620 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep21 | 6a70f4b1b89eb8c667fbc2f3 | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 21, regen seed 1621 | 1 → 1621 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep22 | 6a70f4b4b89eb8c667fbdc11 | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 22, regen seed 1622 | 1 → 1622 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep23 | 6a70f4b5b89eb8c667fbdc50 | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 23, regen seed 1623 | 1 → 1623 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep24 | 6a70f4b5b89eb8c667fbdd49 | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 24, regen seed 1624 | 1 → 1624 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep25 | 6a70f4b9b89eb8c667fbf5de | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 25, regen seed 1625 | 1 → 1625 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep26 | 6a70f4b9b89eb8c667fbf65b | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 26, regen seed 1626 | 1 → 1626 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep27 | 6a70f4b9b89eb8c667fbf80e | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 27, regen seed 1627 | 1 → 1627 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep28 | 6a70f4bdb89eb8c667fc0f68 | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 28, regen seed 1628 | 1 → 1628 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep29 | 6a70f4bdb89eb8c667fc0fe5 | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 29, regen seed 1629 | 1 → 1629 | active |
| 2026-08-03 | exp-B6-v2 | exp-B6-v2-rep30 | 6a70f4bdb89eb8c667fc111c | 6a70f415b89eb8c667f91004 | duplicate-of 6a70f415b89eb8c667f91005, rep 30, regen seed 1630 | 1 → 1630 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep1 | 6a70f4c3b89eb8c667fc294d | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 1, regen seed 1701 | 1 → 1701 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep2 | 6a70f4c3b89eb8c667fc294e | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 2, regen seed 1702 | 1 → 1702 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep3 | 6a70f4c3b89eb8c667fc294f | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 3, regen seed 1703 | 1 → 1703 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep5 | 6a70f4cab89eb8c667fc742b | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 5, regen seed 1705 | 1 → 1705 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep4 | 6a70f4cab89eb8c667fc742c | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 4, regen seed 1704 | 1 → 1704 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep6 | 6a70f4ccb89eb8c667fc8a6d | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 6, regen seed 1706 | 1 → 1706 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep7 | 6a70f4d0b89eb8c667fcbf31 | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 7, regen seed 1707 | 1 → 1707 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep8 | 6a70f4d0b89eb8c667fcbf32 | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 8, regen seed 1708 | 1 → 1708 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep9 | 6a70f4d2b89eb8c667fcbf33 | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 9, regen seed 1709 | 1 → 1709 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep10 | 6a70f4d8b89eb8c667fd0b5b | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 10, regen seed 1710 | 1 → 1710 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep11 | 6a70f4d8b89eb8c667fd0b5c | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 11, regen seed 1711 | 1 → 1711 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep12 | 6a70f4dab89eb8c667fd155d | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 12, regen seed 1712 | 1 → 1712 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep13 | 6a70f4dfb89eb8c667fd4bfe | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 13, regen seed 1713 | 1 → 1713 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep14 | 6a70f4e1b89eb8c667fd5f2b | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 14, regen seed 1714 | 1 → 1714 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep15 | 6a70f4e3b89eb8c667fd6bca | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 15, regen seed 1715 | 1 → 1715 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep16 | 6a70f4e5b89eb8c667fd83a4 | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 16, regen seed 1716 | 1 → 1716 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep17 | 6a70f4e9b89eb8c667fda21e | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 17, regen seed 1717 | 1 → 1717 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep18 | 6a70f4edb89eb8c667fdccfa | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 18, regen seed 1718 | 1 → 1718 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep19 | 6a70f4eeb89eb8c667fdd708 | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 19, regen seed 1719 | 1 → 1719 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep20 | 6a70f4f0b89eb8c667fdf063 | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 20, regen seed 1720 | 1 → 1720 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep21 | 6a70f4f3b89eb8c667fe12cb | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 21, regen seed 1721 | 1 → 1721 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep22 | 6a70f4f4b89eb8c667fe1a8c | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 22, regen seed 1722 | 1 → 1722 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep23 | 6a70f4f8b89eb8c667fe4e78 | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 23, regen seed 1723 | 1 → 1723 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep24 | 6a70f4fab89eb8c667fe5361 | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 24, regen seed 1724 | 1 → 1724 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep25 | 6a70f4fbb89eb8c667fe5822 | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 25, regen seed 1725 | 1 → 1725 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep26 | 6a70f500b89eb8c667fe9f10 | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 26, regen seed 1726 | 1 → 1726 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep27 | 6a70f500b89eb8c667fe9f51 | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 27, regen seed 1727 | 1 → 1727 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep28 | 6a70f501b89eb8c667fea152 | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 28, regen seed 1728 | 1 → 1728 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep29 | 6a70f504b89eb8c667fecc80 | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 29, regen seed 1729 | 1 → 1729 | active |
| 2026-08-03 | exp-B7b-v2 | exp-B7b-v2-rep30 | 6a70f509b89eb8c667ff0126 | 6a70f416b89eb8c667f91006 | duplicate-of 6a70f416b89eb8c667f91007, rep 30, regen seed 1730 | 1 → 1730 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep1 | 6a70f512b89eb8c667ff1de6 | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 1, regen seed 2001 | 1 → 2001 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep2 | 6a70f512b89eb8c667ff1de7 | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 2, regen seed 2002 | 1 → 2002 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep3 | 6a70f512b89eb8c667ff1de8 | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 3, regen seed 2003 | 1 → 2003 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep4 | 6a70f514b89eb8c667ff2cb3 | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 4, regen seed 2004 | 1 → 2004 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep5 | 6a70f514b89eb8c667ff2cb4 | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 5, regen seed 2005 | 1 → 2005 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep6 | 6a70f514b89eb8c667ff2cb5 | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 6, regen seed 2006 | 1 → 2006 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep7 | 6a70f516b89eb8c667ff39e6 | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 7, regen seed 2007 | 1 → 2007 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep8 | 6a70f516b89eb8c667ff39e7 | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 8, regen seed 2008 | 1 → 2008 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep9 | 6a70f516b89eb8c667ff39e8 | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 9, regen seed 2009 | 1 → 2009 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep10 | 6a70f518b89eb8c667ff4f5f | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 10, regen seed 2010 | 1 → 2010 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep11 | 6a70f519b89eb8c667ff5056 | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 11, regen seed 2011 | 1 → 2011 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep12 | 6a70f51ab89eb8c667ff60e1 | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 12, regen seed 2012 | 1 → 2012 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep13 | 6a70f51bb89eb8c667ff63c8 | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 13, regen seed 2013 | 1 → 2013 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep14 | 6a70f51db89eb8c667ff738f | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 14, regen seed 2014 | 1 → 2014 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep15 | 6a70f51db89eb8c667ff7574 | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 15, regen seed 2015 | 1 → 2015 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep16 | 6a70f51fb89eb8c667ff7c94 | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 16, regen seed 2016 | 1 → 2016 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep17 | 6a70f51fb89eb8c667ff7c95 | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 17, regen seed 2017 | 1 → 2017 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep18 | 6a70f51fb89eb8c667ff8122 | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 18, regen seed 2018 | 1 → 2018 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep19 | 6a70f521b89eb8c667ff8a1b | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 19, regen seed 2019 | 1 → 2019 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep20 | 6a70f521b89eb8c667ff8a1c | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 20, regen seed 2020 | 1 → 2020 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep21 | 6a70f521b89eb8c667ff8eca | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 21, regen seed 2021 | 1 → 2021 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep22 | 6a70f523b89eb8c667ff96ee | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 22, regen seed 2022 | 1 → 2022 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep23 | 6a70f523b89eb8c667ff96ef | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 23, regen seed 2023 | 1 → 2023 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep24 | 6a70f523b89eb8c667ff9b80 | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 24, regen seed 2024 | 1 → 2024 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep25 | 6a70f525b89eb8c667ffa516 | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 25, regen seed 2025 | 1 → 2025 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep26 | 6a70f525b89eb8c667ffa517 | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 26, regen seed 2026 | 1 → 2026 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep27 | 6a70f525b89eb8c667ffa706 | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 27, regen seed 2027 | 1 → 2027 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep28 | 6a70f527b89eb8c667ffaf17 | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 28, regen seed 2028 | 1 → 2028 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep29 | 6a70f528b89eb8c667ffb1e4 | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 29, regen seed 2029 | 1 → 2029 | active |
| 2026-08-03 | exp-B10-v2 | exp-B10-v2-rep30 | 6a70f529b89eb8c667ffb70d | 6a70f418b89eb8c667f91008 | duplicate-of 6a70f418b89eb8c667f91009, rep 30, regen seed 2030 | 1 → 2030 | active |
| 2026-08-03 | exp-B4-v2-N50 | exp-B4-v2-N50-rep1 | 6a70f531b89eb8c667ffda09 | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f418b89eb8c667f9100b, rep 1, regen seed 401 | 1 → 401 | active |
| 2026-08-03 | exp-B4-v2-N50 | exp-B4-v2-N50-rep3 | 6a70f531b89eb8c667ffda0a | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f418b89eb8c667f9100b, rep 3, regen seed 403 | 1 → 403 | active |
| 2026-08-03 | exp-B4-v2-N50 | exp-B4-v2-N50-rep2 | 6a70f532b89eb8c667ffda0b | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f418b89eb8c667f9100b, rep 2, regen seed 402 | 1 → 402 | active |
| 2026-08-03 | exp-B4-v2-N50 | exp-B4-v2-N50-rep4 | 6a70f548b89eb8c66700e2d2 | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f418b89eb8c667f9100b, rep 4, regen seed 404 | 1 → 404 | active |
| 2026-08-03 | exp-B4-v2-N50 | exp-B4-v2-N50-rep5 | 6a70f54ab89eb8c66700e2d3 | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f418b89eb8c667f9100b, rep 5, regen seed 405 | 1 → 405 | active |
| 2026-08-03 | exp-B4-v2-N50 | exp-B4-v2-N50-rep6 | 6a70f54ab89eb8c66700e2d4 | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f418b89eb8c667f9100b, rep 6, regen seed 406 | 1 → 406 | active |
| 2026-08-03 | exp-B4-v2-N50 | exp-B4-v2-N50-rep7 | 6a70f561b89eb8c66701dee8 | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f418b89eb8c667f9100b, rep 7, regen seed 407 | 1 → 407 | active |
| 2026-08-03 | exp-B4-v2-N50 | exp-B4-v2-N50-rep8 | 6a70f563b89eb8c66701ed6f | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f418b89eb8c667f9100b, rep 8, regen seed 408 | 1 → 408 | active |
| 2026-08-03 | exp-B4-v2-N50 | exp-B4-v2-N50-rep9 | 6a70f565b89eb8c66701f710 | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f418b89eb8c667f9100b, rep 9, regen seed 409 | 1 → 409 | active |
| 2026-08-03 | exp-B4-v2-N50 | exp-B4-v2-N50-rep10 | 6a70f578b89eb8c66702d61f | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f418b89eb8c667f9100b, rep 10, regen seed 410 | 1 → 410 | active |
| 2026-08-03 | exp-B4-v2-N150 | exp-B4-v2-N150-rep3 | 6a70f58db89eb8c667034a3a | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f418b89eb8c667f9100c, rep 3, regen seed 413 | 1 → 413 | active |
| 2026-08-03 | exp-B4-v2-N150 | exp-B4-v2-N150-rep2 | 6a70f58db89eb8c667034a39 | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f418b89eb8c667f9100c, rep 2, regen seed 412 | 1 → 412 | active |
| 2026-08-03 | exp-B4-v2-N150 | exp-B4-v2-N150-rep1 | 6a70f58db89eb8c667034a3b | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f418b89eb8c667f9100c, rep 1, regen seed 411 | 1 → 411 | active |
| 2026-08-03 | exp-B4-v2-N150 | exp-B4-v2-N150-rep4 | 6a70f5acb89eb8c667046fc3 | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f418b89eb8c667f9100c, rep 4, regen seed 414 | 1 → 414 | active |
| 2026-08-03 | exp-B4-v2-N150 | exp-B4-v2-N150-rep5 | 6a70f5acb89eb8c667046fc4 | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f418b89eb8c667f9100c, rep 5, regen seed 415 | 1 → 415 | active |
| 2026-08-03 | exp-B4-v2-N150 | exp-B4-v2-N150-rep6 | 6a70f5acb89eb8c667046fc5 | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f418b89eb8c667f9100c, rep 6, regen seed 416 | 1 → 416 | active |
| 2026-08-03 | exp-B4-v2-N150 | exp-B4-v2-N150-rep7 | 6a70f5d1b89eb8c667058d5a | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f418b89eb8c667f9100c, rep 7, regen seed 417 | 1 → 417 | active |
| 2026-08-03 | exp-B4-v2-N150 | exp-B4-v2-N150-rep8 | 6a70f5d3b89eb8c667058eab | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f418b89eb8c667f9100c, rep 8, regen seed 418 | 1 → 418 | active |
| 2026-08-03 | exp-B4-v2-N150 | exp-B4-v2-N150-rep9 | 6a70f5d4b89eb8c667058eac | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f418b89eb8c667f9100c, rep 9, regen seed 419 | 1 → 419 | active |
| 2026-08-03 | exp-B4-v2-N150 | exp-B4-v2-N150-rep10 | 6a70f600b89eb8c66706ae9f | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f418b89eb8c667f9100c, rep 10, regen seed 420 | 1 → 420 | active |
| 2026-08-03 | exp-B4-v2-N300 | exp-B4-v2-N300-rep1 | 6a70f62bb89eb8c667071013 | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f41ab89eb8c667f9100d, rep 1, regen seed 421 | 1 → 421 | active |
| 2026-08-03 | exp-B4-v2-N300 | exp-B4-v2-N300-rep3 | 6a70f62bb89eb8c667071014 | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f41ab89eb8c667f9100d, rep 3, regen seed 423 | 1 → 423 | active |
| 2026-08-03 | exp-B4-v2-N300 | exp-B4-v2-N300-rep2 | 6a70f62bb89eb8c667071015 | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f41ab89eb8c667f9100d, rep 2, regen seed 422 | 1 → 422 | active |
| 2026-08-03 | exp-B4-v2-N300 | exp-B4-v2-N300-rep4 | 6a70f650b89eb8c6670860ec | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f41ab89eb8c667f9100d, rep 4, regen seed 424 | 1 → 424 | active |
| 2026-08-03 | exp-B4-v2-N300 | exp-B4-v2-N300-rep5 | 6a70f651b89eb8c667086121 | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f41ab89eb8c667f9100d, rep 5, regen seed 425 | 1 → 425 | active |
| 2026-08-03 | exp-B4-v2-N300 | exp-B4-v2-N300-rep6 | 6a70f654b89eb8c667086702 | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f41ab89eb8c667f9100d, rep 6, regen seed 426 | 1 → 426 | active |
| 2026-08-03 | exp-B4-v2-N300 | exp-B4-v2-N300-rep7 | 6a70f686b89eb8c66709b410 | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f41ab89eb8c667f9100d, rep 7, regen seed 427 | 1 → 427 | active |
| 2026-08-03 | exp-B4-v2-N300 | exp-B4-v2-N300-rep8 | 6a70f687b89eb8c66709b411 | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f41ab89eb8c667f9100d, rep 8, regen seed 428 | 1 → 428 | active |
| 2026-08-03 | exp-B4-v2-N300 | exp-B4-v2-N300-rep9 | 6a70f687b89eb8c66709b412 | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f41ab89eb8c667f9100d, rep 9, regen seed 429 | 1 → 429 | active |
| 2026-08-03 | exp-B4-v2-N300 | exp-B4-v2-N300-rep10 | 6a70f6bbb89eb8c6670b091a | 6a70f418b89eb8c667f9100a | duplicate-of 6a70f41ab89eb8c667f9100d, rep 10, regen seed 430 | 1 → 430 | active |
| 2026-08-03 | exp-B12-v2 | exp-B12-v2-rep1 | 6a70f6deb89eb8c6670b799a | 6a70f41cb89eb8c667f9100e | duplicate-of 6a70f41cb89eb8c667f9100f, rep 1, regen seed 1201 | 1 → 1201 | active |
| 2026-08-03 | exp-B12-v2 | exp-B12-v2-rep2 | 6a70f6deb89eb8c6670b799b | 6a70f41cb89eb8c667f9100e | duplicate-of 6a70f41cb89eb8c667f9100f, rep 2, regen seed 1202 | 1 → 1202 | active |
| 2026-08-03 | exp-B12-v2 | exp-B12-v2-rep3 | 6a70f6deb89eb8c6670b799c | 6a70f41cb89eb8c667f9100e | duplicate-of 6a70f41cb89eb8c667f9100f, rep 3, regen seed 1203 | 1 → 1203 | active |
| 2026-08-03 | exp-B12-v2 | exp-B12-v2-rep4 | 6a70f703b89eb8c6670c8194 | 6a70f41cb89eb8c667f9100e | duplicate-of 6a70f41cb89eb8c667f9100f, rep 4, regen seed 1204 | 1 → 1204 | active |
| 2026-08-03 | exp-B12-v2 | exp-B12-v2-rep5 | 6a70f703b89eb8c6670c8195 | 6a70f41cb89eb8c667f9100e | duplicate-of 6a70f41cb89eb8c667f9100f, rep 5, regen seed 1205 | 1 → 1205 | active |
| 2026-08-03 | exp-B12-v2 | exp-B12-v2-rep6 | 6a70f703b89eb8c6670c8196 | 6a70f41cb89eb8c667f9100e | duplicate-of 6a70f41cb89eb8c667f9100f, rep 6, regen seed 1206 | 1 → 1206 | active |
| 2026-08-03 | exp-B12-v2 | exp-B12-v2-rep7 | 6a70f728b89eb8c6670d8325 | 6a70f41cb89eb8c667f9100e | duplicate-of 6a70f41cb89eb8c667f9100f, rep 7, regen seed 1207 | 1 → 1207 | active |
| 2026-08-03 | exp-B12-v2 | exp-B12-v2-rep8 | 6a70f72cb89eb8c6670d8fa1 | 6a70f41cb89eb8c667f9100e | duplicate-of 6a70f41cb89eb8c667f9100f, rep 8, regen seed 1208 | 1 → 1208 | active |
| 2026-08-03 | exp-B12-v2 | exp-B12-v2-rep9 | 6a70f72cb89eb8c6670d9048 | 6a70f41cb89eb8c667f9100e | duplicate-of 6a70f41cb89eb8c667f9100f, rep 9, regen seed 1209 | 1 → 1209 | active |
| 2026-08-03 | exp-B12-v2 | exp-B12-v2-rep10 | 6a70f74eb89eb8c6670e8463 | 6a70f41cb89eb8c667f9100e | duplicate-of 6a70f41cb89eb8c667f9100f, rep 10, regen seed 1210 | 1 → 1210 | active |
| 2026-08-03 | exp-B13-v2 | exp-B13-v2-rep1 | 6a70f767b89eb8c6670eec0c | 6a70f41eb89eb8c667f91010 | duplicate-of 6a70f41eb89eb8c667f91011, rep 1, regen seed 1301 | 1 → 1301 | active |
| 2026-08-03 | exp-B13-v2 | exp-B13-v2-rep3 | 6a70f767b89eb8c6670eec0d | 6a70f41eb89eb8c667f91010 | duplicate-of 6a70f41eb89eb8c667f91011, rep 3, regen seed 1303 | 1 → 1303 | active |
| 2026-08-03 | exp-B13-v2 | exp-B13-v2-rep2 | 6a70f767b89eb8c6670eec0e | 6a70f41eb89eb8c667f91010 | duplicate-of 6a70f41eb89eb8c667f91011, rep 2, regen seed 1302 | 1 → 1302 | active |
| 2026-08-03 | exp-B13-v2 | exp-B13-v2-rep4 | 6a70f799b89eb8c667104639 | 6a70f41eb89eb8c667f91010 | duplicate-of 6a70f41eb89eb8c667f91011, rep 4, regen seed 1304 | 1 → 1304 | active |
| 2026-08-03 | exp-B13-v2 | exp-B13-v2-rep5 | 6a70f799b89eb8c66710463a | 6a70f41eb89eb8c667f91010 | duplicate-of 6a70f41eb89eb8c667f91011, rep 5, regen seed 1305 | 1 → 1305 | active |
| 2026-08-03 | exp-B13-v2 | exp-B13-v2-rep6 | 6a70f799b89eb8c66710463b | 6a70f41eb89eb8c667f91010 | duplicate-of 6a70f41eb89eb8c667f91011, rep 6, regen seed 1306 | 1 → 1306 | active |
| 2026-08-03 | exp-B13-v2 | exp-B13-v2-rep7 | 6a70f7bab89eb8c667119c6b | 6a70f41eb89eb8c667f91010 | duplicate-of 6a70f41eb89eb8c667f91011, rep 7, regen seed 1307 | 1 → 1307 | active |
| 2026-08-03 | exp-B13-v2 | exp-B13-v2-rep8 | 6a70f7bcb89eb8c667119fbe | 6a70f41eb89eb8c667f91010 | duplicate-of 6a70f41eb89eb8c667f91011, rep 8, regen seed 1308 | 1 → 1308 | active |
| 2026-08-03 | exp-B13-v2 | exp-B13-v2-rep9 | 6a70f7bcb89eb8c667119fbf | 6a70f41eb89eb8c667f91010 | duplicate-of 6a70f41eb89eb8c667f91011, rep 9, regen seed 1309 | 1 → 1309 | active |
| 2026-08-03 | exp-B13-v2 | exp-B13-v2-rep10 | 6a70f7e7b89eb8c66712fbcf | 6a70f41eb89eb8c667f91010 | duplicate-of 6a70f41eb89eb8c667f91011, rep 10, regen seed 1310 | 1 → 1310 | active |

## Summary counts — FINAL, verified against the live metasystem database (2026-07-25)

| Entity | Count | How verified |
|---|---|---|
| Chats | **60** | 30 standalone/attempt chats + 30 companion chats cloned by model duplication; all 60 confirmed via `GET /models/:id/chat` over every registered model (the 61st model, `exp-smoke-walker`, was hand-built by the harness and has no chat) |
| Models | **61** | `GET /models` — 61 campaign-prefixed models in the DB, exactly the 61 registered; 0 missing, 0 ghosts |
| Simulations | **1 180** | `GET /simulations` — 1 180 campaign-prefixed sims in the DB, exactly the 1 180 registered; 0 ghosts |
| Runs | **1 098** | `execution_runs` summed over all 1 180 sims (1 098 sims ran exactly once, 82 never ran — duplication bases and aborted-battery duplicates) |

Run outcomes (engine-reported): **1 075 finished · 15 stopped · 8 failed**; termination reasons
`condition_met` 1 002 · `max_steps` 73 · none-recorded 23 (the stopped/failed ones).
LLM-in-the-loop runs: **26** (EXP-E 22 + EXP-D E2 4) — the other **1 072 runs executed with no LLM
in the loop** and cost $0.

### Per-experiment breakdown (DB-verified)

| Group | Simulations | Runs |
|---|---|---|
| Smoke / harness pilot | 8 | 8 |
| EXP-A generation attempts | 7 | 7 |
| Calibration | 2 | 2 |
| EXP-B (RiMEA tests) | 215 | 204 |
| EXP-C (SFPE) | 36 | 35 |
| EXP-C-be (`best_effort` rerun) | 34 | 33 |
| EXP-D (docking + E1 + relational) | 91 | 88 |
| EXP-D E2 (LLM extension) | 9 | 7 |
| EXP-E (strategy / cost) | 45 | 31 |
| EXP-F (wildfire) | 540 | 534 |
| EXP-G (epidemic) | 193 | 149 |
| **Total** | **1 180** | **1 098** |

### Verification method and what it found (2026-07-25)

The registry was reconciled row-by-row against the live metasystem (MongoDB via the core REST API,
read-only, no entity created or modified). Two classes of defect were found and repaired here; both
were **registry bookkeeping errors, not data loss** — every number the article quotes comes from
`results/**` evidence files, none of which changed.

1. **51 simulations had run but were never registered** (D20 gap): the 50 `exp-G-r0-b*-rep*`
   duplicates of the R₀ index-tracing calibration (`harness/expg_battery.py:r0_scan` duplicates a
   sim per rep but never calls `register_simulation`), and one `exp-F-p0.45-rep25` sweep duplicate
   lost to the pre-lock registry append race also noted on the `exp-smoke-mini-rep1` row. All 51
   were recovered from the DB by name and are now listed above with their IDs, model, seed and run.
2. **44 run cells were wrong**: 30 claimed a run that never happened (the harness registers a row
   with `runs="1"` immediately after duplication, *before* executing — so the 29 `exp-G-lo-rep2…30`
   duplicates of the superseded first EXP-G lo battery and the `exp-E-archetype_decision-rep301`
   orphan were marked as run when the battery aborted first), and 14 were blank for runs that did
   happen (EXP-G β-calibration scan 6, EXP-G/EXP-E determinism pairs 4, EXP-D E2 rules-only
   reference 3, EXP-F completeness gate 1). Both directions are corrected.

The previously published count of 1 077 runs was a formula artifact: `harness/artifacts.py:_recount`
counted any non-empty runs cell as a run, so it added the 13 `none (base)` duplication bases and
inherited the 30 over-claims (fixed in the same commit as this finalization).

**D20 confirmed with zero exceptions:** every one of the 60 chats, 61 models, 1 180 simulations
and 1 098 runs ever created by the campaign is still present in the metasystem — the
reconciliation found **0 ghost rows** (nothing registered has been deleted) in any table.

### Reproducibility statement (ready for the article, outline §4.5)

> All experiments were executed on a single local IntelliSim deployment (core engine at commit
> `6bb5bd9` on `feature/experiment-enablers`, MongoDB 4.4, NetLogo 7.0.0 for the third-party
> baselines). Every entity the campaign created in the metasystem was retained and is inventoried
> by name and database identifier in `results/ARTIFACTS.md`: **60 chats, 61 models, 1 180
> simulations and 1 098 executed runs**, including all failed and
> superseded generation attempts. Nothing was deleted at any point, and the inventory was verified
> against the live database after the final experiment. Of the 1 098 runs, 1 072 executed with no
> LLM in the loop; 26 runs used run-time LLM consultation. Each reported figure traces to a
> `manifest.json` plus raw exports under `results/<experiment>/`, and every pass/fail criterion was
> registered in the protocol documents before execution.

## External evidence (non-metasystem)

| Date added | What | Location | Notes |
|---|---|---|---|
| 2026-07-24 (refreshed) | OpenAI billing exports (usage + cost, Chat Completions), window 2026-06-13→2026-07-24 | vendor exports (not included in this archive) | Independent ground-truth cross-check of campaign LLM spend; refreshed to include EXP-D E2. **gpt-4.1-mini reconciles EXACTLY (to the token)**: 3 427 billed req = 3 168 EXP-E + 259 EXP-D E2; 14 669 155 in / 105 096 out = engine sum; gpt-4o output ~24% under-counted by the engine. List price for the two integration levels reported in the article ≈ **$8.01** (4 093 requests, 15.33M input tok, 5 models). |
