# EXP-A — Model Generation from Natural Language

**Question:** how fast and how reliably does a plain-language description become a valid model
and a runnable simulation through the real IntelliSim UI?

**Setup:** 15 generation attempts, 5 per scenario; generation model gpt-4.1. The evacuation
battery (this folder) was driven interactively through the real web UI with Playwright-based
browser automation. The wildfire and epidemic attempts (`../exp-f/generation/`,
`../exp-g/generation/`) were API-driven with server-side timestamps and are reported per
scenario, not pooled with the evacuation battery. Each attempt records per-phase timestamps
(`timings.json`), the chat transcript, a 16-point fidelity scoring sheet, and every model draft.

**Key results (evacuation battery, attempts 5–9):**
- Median **81.5 s (1.4 min)** to a valid model; median **157.9 s (2.6 min)** to a runnable
  simulation (range 2.4–8.5 min) — an order of magnitude under the 30-minute criterion.
- **5/5 attempts structurally valid**; first-turn fidelity median **15/16**.
- **≈ $0.013** per generated model (token usage recorded on the wildfire/epidemic/docking
  generation calls).

Attempts 1–4 predate the frozen protocol and are retained as evidence only — they are never
counted in the reported battery.

**Contents:** `evacuation/REPORT.md` (frozen report), `evacuation/reference/model.json` (the
frozen reference model all evacuation batteries descend from), `evacuation/attempt-N/`
(transcript, scoring, timings, model drafts).

**Article anchor:** §"Model Generation from Natural Language".
