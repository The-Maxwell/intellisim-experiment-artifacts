# EXP-B (v2) — RiMEA Verification Battery

**Question:** does the simulation engine pass the standard pedestrian-dynamics verification
tests of the RiMEA 3.0.0 guideline?

**Setup:** core tests 1, 5, 6, 7, 10 plus stretch tests 4, 12, 13, each with a pre-registered
acceptance criterion frozen in `../../protocols/30-evacuation/32-rimea-protocol.md`. 30
replications per test (Test 1: 3 deterministic integrity replications; stretch tests: 10 per
variant), rule-based engine
(no LLM), engine 0.1.2 (`55a7a6b`). The `-v2` suffix: this is the final battery, re-run with the
same seeds after the engine gained congestion/flow mechanics; the superseded first run is not in
this archive.

**Key results (article Table 1):**
- **T1 PASS** — 40 m corridor in 30.3 s (band 26–34 s; free speed 1.333 m/s).
- **T5 FAIL/PASS** — 86.7% of agents displaced on time vs ≥99% required (93.0% by walk-onset);
  reaction-time distribution itself passes (KS p = 0.22).
- **T6 PASS** — 0 corner-cutting wall penetrations in 30/30 runs.
- **T7 PASS** — 100% of qualifying speed observations (212 of 1,500 after the pre-registered
  pairwise-distance filter) within the ±5% criterion; max deviation 1.33%.
- **T10 FAIL** — 99.42% of agents reached their assigned exit (686/690; 4 deadlocked, 0 wrong
  exits) vs the 100% criterion.
- Stretch: **T12 PASS**, **T13 PASS**, T4 fundamental diagram reported (knee near 2 P/m²).

**Contents:** `REPORT.md` (battery verdict), `setup/` (8 exported model JSONs + entity ids),
`test-*/` (per-test REPORT.md, metrics.json, raw per-replication exports; `test-4/` splits into
`N50/`, `N150/`, `N300/` plus `fundamental-diagram.json`).

**Article anchor:** Table 1, §"RiMEA Verification Battery".
