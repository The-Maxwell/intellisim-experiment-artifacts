# EXP-F — Generality: Wildfire Percolation

**Question:** outside the evacuation domain, does an IntelliSim wildfire model reproduce the
percolation behavior of the canonical NetLogo Fire model?

**Setup:** 61×61 forest grid, tree densities swept across 17 points around the percolation
threshold (theory p_c ≈ 0.5927), 30 replications per density per tool → **1,020 runs**
(IntelliSim + NetLogo Fire, NetLogo 7.0.0). Rule-based execution; frozen models in
`reference-model/`. Protocol: `../../protocols/40-wildfire/41-protocol.md`. The five
natural-language generation attempts for this scenario are in `generation/` (API-driven;
reported separately from the evacuation generation battery).

**Key results (article Table 2):**
- Percolation midpoints **0.5909 (IntelliSim) vs 0.5956 (NetLogo)** — offset **0.0046**,
  well inside the pre-registered 0.02 bound; both flank the theoretical p_c.
- Per-density KS tests (BH-corrected): **17/17 non-rejections** (floor was 14).

**Contents:** `REPORT.md`, `stats.json`, `generation/` (attempt transcripts + model drafts),
`intellisim/` (`pilot-61/`, `sweep-61/`, `determinism/` with raw exports),
`netlogo/` (`pilot/`, `pilot-61/`, `sweep-61/`), `completeness-gate/`, `analysis/` (burned-fraction curves,
KS/TOST table), `reference-model/` (frozen model JSONs + edit log), `figures/`.

**Article anchor:** Table 2, Fig. 3a (burned fraction vs density, both tools).
