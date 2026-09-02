# EXP-C (v2) — SFPE Closed-Form Verification

**Question:** does a single-room egress simulation reproduce the SFPE hydraulic hand
calculation end to end?

**Setup:** one room, 100 occupants, one 1.2 m door (effective width 0.90 m); handbook
parameters — boundary-layer exit flow 1.17 P/s, commanded walking speed 1.15 m/s. 30
replications, rule-based engine 0.1.2 with the hydraulic speed–density and exit-service
mechanisms; protocol frozen in `../../protocols/30-evacuation/33-sfpe-protocol.md`. This is a
**verification** that the implementation reproduces the closed form with handbook inputs — not
an independent, parameter-free validation. The superseded first run (which failed ×6.6/×8.7 on
the earlier engine) is not in this archive.

**Key results (article Table 2, rows 1–4) — all four criteria PASS:**
- Drain time **84.6 s** in the hand-calc band 72.6–98.3 s.
- Specific door flow **1.30 P/(m·s)** in 1.0–1.4 (target band 1.2–1.3 holds).
- Free walking speed **1.24 m/s** in 1.19–1.34.
- Total egress **85.6 s** in 73.5–99.5 s. Zero wall penetrations in all runs.

**Contents:** `REPORT.md`, `metrics.json` (aggregates), `determinism-gate.json`,
`setup/` (exported model JSON + entity ids), `pilot/`, `pilot2/`, `raw/` (30 per-replication
exports with `manifest.json`, `model-snapshot.json`, `tidy.csv`).

**Article anchor:** Table 2 rows 1–4, Fig. 1a (cumulative egress vs hand-calc band).
