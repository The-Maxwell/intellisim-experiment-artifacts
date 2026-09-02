# EXP-B v2 Test 10 — assigned exits — REPORT

Protocol: `32-rimea-protocol.md` §5, criteria UNCHANGED (D50). Date: 2026-08-03.
Engine: core `55a7a6b` (U10, clean). Model `exp-B10-v2-exits` = committed as-run V6
snapshot + U10 speed-density globals; step cap 300 → 600 (setup headroom, D50).
30 reps, gen seeds 2001–2030; 28/30 `condition_met`, 2/30 `max_steps`.
Metrics: `metrics.json` (`harness/expb_stats.py t10`).

## Results

- **Correct assigned exit: 686/690 = 99.42%** (Wilson 95% 98.5–99.8); **0 cross-exit
  errors**; 28/30 reps at 100%; 1 doorstep-spawn removal counted correct (v1
  convention). The same headline as v1 (686/690) under the same seeds.
- The 4 failures are again **head-on deadlock pairs** in the 2 `max_steps` reps —
  opposite-walking agents wedged on the shared exit row. Speed–density coupling slows
  them before contact but cannot side-step them; lateral collision avoidance remains the
  out-of-scope root cause, exactly as pre-declared in D50.

## Verdicts

| Criterion | Result | Verdict |
|---|---|---|
| 100% correct assignment (690/690) | 686/690 = 99.42%; 0 cross-exit errors; 4 deadlocked | **FAIL** (as pre-registered; root cause unchanged: no lateral avoidance) |
