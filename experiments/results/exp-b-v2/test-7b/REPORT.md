# EXP-B v2 Test 7 — demographic speed distribution — REPORT

Protocol: `32-rimea-protocol.md` §4, criteria UNCHANGED (D50). Date: 2026-08-03.
Engine: core `55a7a6b` (U10, clean). Model `exp-B7-v2-speeds` = committed as-run
geometry-v2 snapshot (5 × 1-cell strips, 6-row separation) + U10 speed-density globals.
30 reps, gen seeds 1701–1730; 30/30 finished. Metrics: `metrics.json`
(`harness/expb_stats.py t7b`).

## Results

- Qualifying observations: **212/1500** (1288 dropped by the pre-registered ≥3-cell
  min-pairwise filter — slightly fewer than v1's 261: the coupling compresses same-strip
  platoons a little, keeping more pairs under 3 cells; the filter guarantees every
  SCORED observation is a free walker, for whom the density factor is exactly 1).
- **Within ±5% of class speed: 212/212 = 100%**; per-class max deviation 0.0–1.33%
  (5 classes 1.60/1.45/1.30/1.15/1.00 m/s; per-class n 37–46).
- Realized-class histogram among qualifying = assignment (nearest-class = own class for
  every observation).

## Verdicts

| Criterion | Result | Verdict |
|---|---|---|
| (a) ≥95% within ±5% | 100% (212/212) | **PASS** |
| (b) histogram exact | exact | **PASS** |
