# EXP-D — Docking Against a Third-Party Model

**Question:** does an IntelliSim evacuation model, built to the same specification, reproduce
the results of an independently authored NetLogo evacuation ABM?

**Setup:** baseline = the BNE-informed pedestrian evacuation ABM ("A Bayesian Nash Equilibrium
(BNE)-informed ABM for pedestrian evacuation in different constricted spaces") by Wang, Ge &
Comber, version 2.0.0 (CoMSES; not redistributed here — available via DOI
[10.25937/8bf3-h968](https://doi.org/10.25937/8bf3-h968); our description of it is in
`baseline-model/FACTSHEET.md`). 300 agents, 30 replications per side, primary metric total
egress time, TOST equivalence bounds ±15%; plus a relational scaling check (population ×2) and
an extension study (E1 heterogeneous demographic speeds, E2 an LLM decision layer). Protocol:
`../../protocols/30-evacuation/34-docking-protocol.md`.

**Key results (article Table 2):**
- Mean egress **381.6 s vs 416.8 s** (Δ = −8.4%): **TOST PASS** — mean equivalence within ±15%.
- **KS D = 1.00** — distributional equivalence rejected. Verdict: **partial docking with
  documented differences** (mean parity, different spread mechanics).
- Relational scaling check, population ×2: **×1.092 vs ×1.061** egress growth (both sublinear).
- E1 heterogeneous speeds raise the across-run spread of total egress time from 1.53 to
  12.62 s; the E2 LLM decision layer more than doubles per-agent egress spread and lengthens
  mean egress by 84%.

**Contents:** `REPORT.md`, `stats.json`, `baseline/` (NetLogo BehaviorSpace runs),
`intellisim/` + `intellisim-relational/` (our runs), `extension/`, `figures/`.

**Article anchor:** Table 2, Fig. 1b (egress ECDFs), §"Docking Against a Third-Party Model".
