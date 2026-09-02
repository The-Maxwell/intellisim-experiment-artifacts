# EXP-B v2 Test 1 — speed in corridor — REPORT

Protocol: `32-rimea-protocol.md` §1, criteria UNCHANGED (D50). Date: 2026-08-03.
Engine: core `55a7a6b` (U10, clean). Model `exp-B1-v2-corridor` = committed as-run V1
snapshot + U10 speed-density globals (single agent ⇒ density 0, factor exactly 1.0 —
the no-op-at-low-density regression guard). 3 integrity reps, gen seeds 1101–1103.
Metrics: `metrics.json` (`harness/expb_stats.py t1`).

| Rep | T (s) | Realized speed | termination |
|---|---|---|---|
| 1–3 (identical) | 30.0 (t(1) from env stats; run finalizes at step 101 = 30.3 s, same as v1's final-step convention) | 1.333333 m/s, 0.0% deviation | condition_met |

Exports byte-identical 3/3 (SHA-256/16 `3adc0c0f749fef8f`). Physics identical to the
original battery (final step 101 in both) — the coupling globals are provably inert for
a lone walker.

## Verdicts

| Criterion | Result | Verdict |
|---|---|---|
| 26 s ≤ T ≤ 34 s | 30.0–30.3 s, 3/3 | **PASS** |
| U4 fidelity ≤ 5% | 0.0% | **PASS** |
