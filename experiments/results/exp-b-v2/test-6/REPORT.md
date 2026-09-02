# EXP-B v2 Test 6 — rounding a corner — REPORT

Protocol: `32-rimea-protocol.md` §3, criteria UNCHANGED (D50). Date: 2026-08-03.
Engine: core `55a7a6b` (U10, clean). Model `exp-B6-v2-corner` = committed as-run V4
snapshot + U10 speed-density globals + collision defaults pinned. 30 reps, gen seeds
1601–1630. Metrics: `metrics.json` (`harness/expb_stats.py t6`).

## Results

- **Wall penetrations: 0** across 30 reps (geometric post-check vs all 6 wall rects).
- **Completion: 30/30 `condition_met`**; egress 77–81 steps (median 79 ≈ 23.7 s) vs
  65–70 in v1 — the 20-agent knot now slows itself in the 2 m corridor (speed–density
  coupling working as designed; both criteria are unaffected by the longer egress).
- **Freezes (stationary > 10 steps mid-route): 0.**

## Verdicts

| Criterion | Result | Verdict |
|---|---|---|
| 0 penetration events | 0 | **PASS** |
| 30/30 complete | 30/30 | **PASS** |
