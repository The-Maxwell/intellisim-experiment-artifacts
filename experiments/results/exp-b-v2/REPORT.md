# EXP-B v2 — RiMEA battery on the U10 hydraulic engine — battery summary

Protocol: `experiments/30-evacuation/32-rimea-protocol.md`, all criteria and bands UNCHANGED
(D50: no goalpost moves). Date: 2026-08-03. Engine: core **`55a7a6b`**
(`feature/congestion-flow-limits`, clean; U10 congestion via environment globals). All nine
scored variant models recreated from the committed as-run snapshots + the U10 speed–density
globals (SFPE parameterization: onset 0.54 P/m², jam ≈3.44 P/m², floor 0.5; **no flow
limits** — RiMEA prescribes none) + collision defaults pinned. Same generation seeds as the
original battery (paired). Setup deltas: step caps T5 450→600 and T10 300→600 (headroom under
coupling; caps are not criteria); geometry-v1 Test 7 not re-run (superseded, unscored).
Analysis: **`harness/expb_stats.py`** (first committed EXP-B metrics code; the original
battery's numbers were ad hoc).

| Test | v2 measured | v2 verdict | v1 (engine `525dca0`) |
|---|---|---|---|
| 1 — corridor speed | 30.0–30.3 s; 1.3333 m/s exactly; 3/3 byte-identical | **PASS** | PASS (30.3 s) |
| 5 — reaction times | (a) 86.7% first-displacement (Wilson 82.4–90.1); walk-onset 93.0%; (b) KS p = 0.2185 | **(a) FAIL / (b) PASS** | (a) FAIL 86.3% / (b) PASS |
| 6 — corner | 0 penetrations; 30/30 complete; egress 77–81 steps | **PASS** | PASS (egress 65–70) |
| 7 — demographic speeds | 100% (212/212) within ±5%, max dev 1.33%; histogram exact | **PASS** | PASS (261/261, 1.36%) |
| 10 — assigned exits | 686/690 = 99.42%; 0 cross-exit errors; 4 head-on deadlocks | **FAIL** (as registered) | FAIL (686/690) |
| 4 (stretch) | rising branch ≈RiMEA to ~1.6 P/m²; **knee at ≈2 P/m²** (slope ÷3); full saturation still absent | reported | reported (no saturation at all) |
| 12 (stretch) | peak occupancy 41.7 vs 12.1 (ratio 3.45), no overlap, 10/10 | **PASS** | PASS (2.9×) |
| 13 (stretch) | two queues (39–45 / 26–28); stair-foot grows during inflow 10/10 | **PASS** | PASS |

**Reading.** The U10 coupling leaves every free-flow measurement untouched (T1 exact, T7
100%, T5 delay distribution clean) — the no-op-at-low-density property doing its job — while
visibly changing the congested regime: longer corner egress, stronger queue localization, and
a fundamental-diagram knee at the RiMEA saturation onset. The two remaining misses, T5(a) and
T10, keep their v1 root cause — the absence of lateral collision avoidance (jostling of
waiting agents; head-on deadlock) — which D50 declared out of scope for this upgrade. T5 v2
adds one honest nuance: coupling delays the first visible step of agents starting inside
standing knots by 1–2 steps (walk-onset 93.0% vs v1's 97.7%); the pre-registered criterion (a)
verdict is unchanged either way.
