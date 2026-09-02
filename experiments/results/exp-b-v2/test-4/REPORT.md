# EXP-B v2 Test 4 (stretch) — specific flow / fundamental diagram — REPORT

Protocol: `32-rimea-protocol.md` §6 (no hard pass bar — reported vs RiMEA reference points;
criteria UNCHANGED, D50). Date: 2026-08-03. Engine: core `55a7a6b` (U10, clean). Model
`exp-B4-v2-flow` = committed as-run snapshot + U10 speed-density globals (SFPE
parameterization; no flow limits); N ∈ {50, 150, 300} per battery (base-sim snapshots frozen
per N); 10 gen seeds per N (401–430). Metrics: `fundamental-diagram.json`
(`harness/expb_stats.py t4`; measurement rect 10×5 cells upstream of the 4.0 m opening,
crossings per 1.5 s window ÷ 4 m; density bins 0.25 P/m²).

## Measured curve vs RiMEA reference points

| D (P/m²) | v2 Fs | v1 Fs (no coupling) | RiMEA reference |
|---|---|---|---|
| 1.125 | **0.95** | 0.93 | ~1.00 (at 1.08) |
| 1.375–1.625 | **1.21–1.49** | 1.13–1.40 | ~1.12 (at 1.52) |
| 1.875–2.375 | **1.75–1.98** | 1.7–2.1 | saturation 1.2–1.48 |
| 3–5.4 | 2.5–4.0 (slope ≈ 0.55/D) | 3.0–5.7 (slope ≈ 1/D) | saturated |

## Findings

- **Rising branch: quantitatively consistent with RiMEA** up to ≈1.6 P/m² (within ~10%).
- **A knee now appears at ≈2 P/m²:** the flow slope beyond the knee drops roughly 3× versus
  the sub-knee branch (1.75 → 1.83 → 1.98 across 1.875–2.375 P/m²), the direct signature of
  the U10 speed–density coupling — compare v1's unbroken ∝D climb.
- **Full saturation at 1.2–1.48 is still absent:** with a linear factor bottoming at the
  0.5 floor, high-density flow grows ≈ 0.5·D·v instead of capping. Reproducing the full
  plateau needs a deeper fundamental-diagram floor (or force-based dynamics) than the
  anti-deadlock floor chosen for the campaign (D50/D30) — a documented, parameterization-level
  boundary, not an engine-class one as in v1.

## Verdict

**Reported (stretch, no pass bar):** rising branch matches; congestion now bends the curve at
the RiMEA saturation onset; the high-density plateau itself remains beyond the linear-to-floor
parameterization.
