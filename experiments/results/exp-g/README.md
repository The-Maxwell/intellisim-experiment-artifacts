# EXP-G — Generality: SIR Epidemic

**Question:** does an IntelliSim epidemic model reproduce SIR final-size behavior — against the
analytic well-mixed bound and against NetLogo epiDEM Basic?

**Setup:** 200 agents on a 50×50 torus, contact radius 1.5, three calibrated R₀ levels
(1.5 / 2.1 / 2.7), 30 replications per point per tool; calibration scans in `calibration/`.
Protocol: `../../protocols/50-epidemic/51-protocol.md`. The five natural-language generation
attempts for this scenario are in `generation/` (API-driven; reported separately from the
evacuation generation battery).

**Key results (article Table 2) — reported honestly as a negative quantitative result:**
- Direction check vs the analytic final-size bound: **3/3 PASS** (final size grows with R₀,
  bounded by the well-mixed solution z = 0.583 / 0.822 / 0.916).
- Magnitude: **0/3 within ±0.15** of the bound; epiDEM docking KS non-reject 1/3, TOST 0/3 →
  **quantitative docking not achieved**. Final sizes 0.123 / 0.115 / 0.429 vs epiDEM
  0.057 / 0.070 / 0.129. The divergence is traced to transmission construction and
  initial-seed mismatch in the report — not tuned away.

**Contents:** `REPORT.md`, `stats.json`, `generation/`, `calibration/` (R₀ scans),
`intellisim/` (`point-{lo,med,hi}/` raw exports + determinism gate), `netlogo/` (sweep +
chance scan), `reference-model/` (frozen model JSON + edit log), `figures/`.

**Article anchor:** Table 2, Fig. 3b (final size vs R₀: IntelliSim, epiDEM, analytic bound).
