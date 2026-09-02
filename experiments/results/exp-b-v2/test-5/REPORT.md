# EXP-B v2 Test 5 — reaction times — REPORT

Protocol: `32-rimea-protocol.md` §2, criteria UNCHANGED (D50). Date: 2026-08-03.
Engine: core `55a7a6b` (U10, clean). Model `exp-B5-v2-reaction-room` = committed as-run
V3 snapshot + U10 speed-density globals + collision defaults pinned. 30 reps, gen seeds
1501–1530; step cap 450 → 600 (setup headroom, D50). 30/30 `condition_met`.
Metrics: `metrics.json` (`harness/expb_stats.py t5`).

## Results

**(b) Delay distribution — PASS.** Pooled 300 assigned delays vs uniform[34,333]:
KS D = 0.0602, p = 0.2185; realized range 36.0–331.9 steps.

**(a) Mechanism fidelity — FAIL on the pre-registered metric (unchanged root cause).**
Pre-registered first-nonzero-displacement metric: **260/300 = 86.7%** (Wilson 95%
82.4–90.1) vs ≥99% — statistically indistinguishable from the original battery's 86.3%;
the jostling of standing agents by walkers squeezing past is a collision-response
property, untouched by U10 (lateral avoidance remains out of scope, as pre-declared).
Walk-onset metric: 279/300 = 93.0% (offsets: 0 ×269, +1 ×9, **+2 ×15, +4 ×3**, −1 ×1,
far-early ×3). New v2 nuance, honestly reported: the +2/+4 late onsets are agents whose
timer expires while standing inside a knot of neighbours — the density factor scales
their first sub-cell steps, so the first visible cell move lands 1–2 steps (0.3–0.6 s)
late. The far-early observations are the same chained-push class as v1.

## Verdicts

| Criterion | Result | Verdict |
|---|---|---|
| (a) k̂ = k for ≥99% (±1 step) | 86.7% raw | **FAIL** (as pre-registered; jostling — same root cause as v1) |
| (b) delays uniform (KS p > 0.05) | p = 0.2185 | **PASS** |
