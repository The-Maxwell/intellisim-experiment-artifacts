# EXP-D — Docking against the CoMSES BNE evacuation ABM (SR baseline) — REPORT

Protocol: `experiments/30-evacuation/34-docking-protocol.md`. Target + all parameters:
`baseline-model/FACTSHEET.md` (D31). Engine: core `525dca0` (clean, manifests). Date: 2026-07-21.

**Status: COMPLETE (§1–§7)** — docking verdict: **partial docking with documented
differences** (TOST pass −8.4%, KS reject on spread, relational check pass). Extension study
§6 COMPLETE: **E1** (heterogeneous speeds, all 3 hypotheses pass) + **E2** (`archetype_decision`
LLM extension, all 4 exploratory expectations pass; feasibility-reconfigured per D40).

## 1. Baseline ensemble (NetLogo 7.0.0 headless, D22)

Pure **Shortest Route** mode, Narrow Corridors-Horizontal (width 4), N=300, seeds 20001–20030
(`harness/netlogo-experiments/exp-d-baseline.xml`; raw: `baseline/raw/`). Pilot (seeds
19901–19903): 822/839/832 ticks, clean load under NetLogo 7 (auto-conversion from the 6.x
format), monotone drains.

Main 30/30: **egress 833.6 ± 5.6 ticks (mean 416.78 s, 95% CI [415.75, 417.82] s, range
411.5–422.0 s)**; all monotone 300→0; 0 censored (`baseline/metrics.json`).
**TOST ±15% equivalence band (on the baseline mean): [354.3, 479.3] s.**

**Route probe** (1 rep, seed 19999, `baseline/route-probe/`): occupancy of the top/bottom
passage bands is **0 for the entire run**; the central band peaks at 238 — the baseline's
hop-count SR routes **every** spawn-strip agent through the central corridor (matches the
Chebyshev-distance argument in §3 below).

## 2. IntelliSim reproduction — Path A (protocol §3.2)

- **Turn 1** (fresh companion chat, gpt-4.1, prompt: `intellisim/generation/prompt.md`,
  neutral ODD-style, no IntelliSim jargon): model `exp-D-bne-corridor`
  (`6a5fb7898318dd0f491888b8`), **valid + simulation-ready in one turn**. Cost (chat status
  endpoint): 3 035 prompt + 1 287 completion tokens, 1 call, 14.5 s.
  Correct unprompted: 69×21 world, both barrier blocks cell-exact, **unfilled (passable) exit
  zone at (68,8) 1×5**, `position in`-based removal + distance≤1 removal, termination
  `population == 0`, N=300, remaining-count monitor widget.
- **Logged refinement edits** (`intellisim/generation/edit-log.json`, machine-readable):
  - **E1** `collision_mode: block → (empty=none)` — baseline has no agent–agent exclusion
    (multi-occupancy points).
  - **E2** placement `uniform → at_shape(spawn_strip)` — baseline spawns in columns 0..11 only.
  - **E3** dropped the vestigial `speed` property — engine movement speed is an action literal.
  - **E4** added 3 unfilled markers: `spawn_strip` (0,0) 12×21; `zone_corridor` (28,8) 41×4;
    `gate_mid` (28,8) 1×4 (aim point (28,10)).
  - **E5** replaced the LLM's 2 movement/speed rules (a `custom` if-expression the engine
    cannot evaluate + a `move_toward` with `speed: 0`) with **10 tiered movement rules** =
    2 route stages × 5 SGEM tiers (§3).
- Post-edit validation: `simulation_ready: true`. Base sim `exp-D-bne-corridor-base`
  (`6a5fb9ab8318dd0f491888bc`), gen seed 290, steps cap 2500: 300 agents, spawn strictly in
  columns 0..11, max cell occupancy 5 (multi-occupancy live).

## 3. Parameter matching & differences table (protocol §3.3 — mandatory)

Units (D31): 1 cell = 1 patch = 0.7 m; 1 step = 1 tick = 0.5 s (speed-anchored; the baseline
declares no absolute time scale). 1:1 grid mapping — zero geometry rounding.

SGEM tier approximation (Eq. S5 → piecewise-constant, on Moore-neighbourhood counts; baseline
counts include self, IntelliSim `proximity` excludes self ⇒ thresholds shifted by 1; radius
1.45 ≡ Chebyshev ≤ 1 on integer positions):

| Baseline N₉ (incl. self) | ρ (P/m²) | Eq. S5 V | IntelliSim tier (neighbours excl. self → speed) |
|---|---|---|---|
| ≤17 | ≤3.85 | 1.0 | ≤16 → 1.0 |
| 18–23 | 4.08–5.22 | 0.94–0.62 (quad) | 17–22 → 0.74 (midpoint) |
| 24–29 | 5.44–6.58 | 0.57–0.36 (quad) | 23–28 → 0.43 (midpoint) |
| 30–35 | 6.80–7.94 | 0.31–0.20 (quad) | 29–34 → 0.20 (midpoint) |
| ≥36 | ≥8.16 | 1/14 | ≥35 → 0.0714 |

Differences table:

| Dimension | Baseline (NetLogo) | IntelliSim realization | Expected effect |
|---|---|---|---|
| Space | 69×21 patches, continuous turtle positions, patch-membership counting | 69×21 integer cell grid + U4 sub-cell remainder | none material (counting is patch/cell-quantized on both sides) |
| Collision physics | none — multi-occupancy allowed | `collision_mode` empty (none) — multi-occupancy allowed | none (matched) |
| Speed–density | SGEM Eq. S5, continuous quadratic in 4<ρ<8 | 5 piecewise tiers (table above), proximity-count conditions | small ± bias inside the quadratic band (tier midpoints); none at free/jam extremes |
| Speed integration | `fd speed` along continuous heading, per tick | `move_toward` vector integration + U4 remainder, per step | none material (both realize commanded speed exactly; EXP-B T1 0.0% dev) |
| Route choice | per-tick nw hop-count shortest path (Dijkstra) to a random exit node | 2-stage waypoint: outside `zone_corridor` → `gate_mid` (28,10); inside → `exit_zone` (68,10) | none for route TOPOLOGY (route probe: baseline uses only the central corridor; Chebyshev argument: central strictly shortest from every spawn cell); micro-trajectories differ (hop-grid vs straight-line) |
| Exit choice / removal | die on exit node reach, on exit patch, or Euclidean <1 to a random exit node (checked after moving, same tick) | rules: `position in exit_zone` OR `distance ≤ 1 to exit_zone`, evaluated in the next step's rule phase (before movement) | ≤1 tick delay per agent; edge-to-edge distance slightly more generous than node-center — offsetting, ~0 net |
| Exit-node draw randomness | per-tick random `one-of` 5 exit nodes (jitters heading) | deterministic aim at exit-zone middle cell (68,10) | slightly straighter IntelliSim trajectories; negligible at corridor scale |
| RNG structure | global NetLogo RNG, seed per rep (placement + tie-breaks + inert utility draws) | placement-only RNG (generation seed per rep, D16); movement deterministic | IntelliSim within-ensemble spread comes from placement only — baseline adds tie-break noise; expect slightly narrower IntelliSim SD |
| Tick↔step | 1 tick (0.5 s) | 1 step (0.5 s) | none (matched by construction) |

## 4. IntelliSim pilot (§3.4)

First pilot attempt (`intellisim/pilot/`, 3 reps seeds 291–293): all 3 runs were stopped at
~step 342 by the **harness poll timeout** — `computed_timeout_s` assumes ~20 ms/step engine
overhead while this model computes ~0.5 s/step (300 agents × proximity-tier rules) →
217.5 s timeout vs ~380 s actual. Harness artifact, not an engine defect; the 6 spent sims
are retained per D20 (the built-in per-rep retry produced one legitimate full run,
`…29a2`: 766 steps `condition_met`). Fix: explicit `poll.timeout_s: 3600`; rerun as
`pilot2/` (same seeds, fresh duplicates).

**Pilot2 (canonical): 3/3 `condition_met`**, monotone 300→0, egress **765/761/763 steps
(382.5/380.5/381.5 s)** vs baseline pilot 411–419.5 s — full drain ✓, monotone ✓, same
order of magnitude ✓ (−8.5%). Determinism evidence across duplicates: seed 291 gave egress
step 766 in two independent sims (pilot rep-1 retry and pilot2 rep-1).

## 5. IntelliSim ensemble + statistics (§3.5)

Main ensemble (`intellisim/raw/`, 30 reps, gen seeds 201–230, engine `525dca0` clean):
**30/30 `condition_met`, 0 censored, all drains monotone 300→0.**

| Side | n | mean egress (s) | 95% CI | SD | range |
|---|---|---|---|---|---|
| NetLogo baseline | 30 | 416.78 | [415.75, 417.82] | 2.78 | 411.5–422.0 |
| IntelliSim reproduction | 30 | 381.63 | [381.06, 382.20] | 1.53 | 378.5–385.0 |

| Test (pre-registered) | Result | Verdict |
|---|---|---|
| Two-sample KS, α=0.05 | D = 1.0, p = 1.7×10⁻¹⁷ | **reject** (distributions disjoint) |
| TOST ±15% of baseline mean (±62.52 s), two one-sided Welch α=0.05 | diff = −35.15 s (−8.43%), 90% CI [−36.12, −34.18] | **equivalence PASS** |
| **Docking parity** (KS fail-to-reject AND TOST) | — | **NOT met → partial docking with documented differences** (pre-registered fallback, §3.5) |

Interpretation: the mean egress bias (−8.4%) sits comfortably inside the equivalence margin,
but the ENSEMBLE SPREADS differ (SD 1.53 vs 2.78 s, disjoint supports) — exactly the
RNG-structure row of the differences table (§3): IntelliSim rep-to-rep variation comes from
initial placement only, while the baseline adds per-tick random exit-node draws and tie-break
noise. KS on 30+30 fully-separated samples rejects regardless of the small absolute gap
(entire IntelliSim range 378.5–385.0 s lies −6.5% to −9% from the baseline range).
Mean-bias attribution (differences table): piecewise tier midpoints under the quadratic SGEM
band + straight-line trajectories (vs hop-grid geodesics) + removal-timing differences.

Figures: `figures/exp-d-remaining-curves.{pdf,png}` (normalized-time overlay, mean ± 1.96 SD
envelopes), `figures/exp-d-egress-hist.{pdf,png}` (distributions + TOST band). Stats:
`stats.json`.

### Relational check (§3.5 partial-docking requirement) — double N (300 → 600), 10 reps/side

NetLogo (seeds 20101–20110, `baseline/relational-n600/`): egress **884.6 ticks = 442.3 s**
(SD 1.85 s), ratio vs N=300 mean = **×1.061** — strongly sub-linear response.
IntelliSim (seeds 501–510, model `exp-D-bne-corridor-n600` = docked model with only
`population_count` changed): **10/10 `condition_met`**, egress **416.80 s** (95% CI
[414.97, 418.63], SD 2.56, range 413.5–420.5), ratio vs the N=300 IntelliSim mean =
**×1.092**.

| Side | N=300 mean | N=600 mean | response to ×2 N |
|---|---|---|---|
| NetLogo | 416.78 s | 442.30 s | **×1.061** (+6.1%) |
| IntelliSim | 381.63 s | 416.80 s | **×1.092** (+9.2%) |

**Relational check: PASS** — same direction (both increase), comparable relative magnitude
(both single-digit-% sub-linear responses to a doubled population; neither side anywhere
near ×2). Combined with the TOST equivalence on means, the pre-registered **"partial docking
with documented differences"** outcome is fully supported [Axtell1996]: the reproduction
matches the baseline's mean egress within −8.4% (margin ±15%) and reproduces its systemic
response to a population change; the KS rejection is attributed to the documented
RNG-structure difference (placement-only variation vs per-tick stochastic exit-node draws).

Operational note (evidence retained, not a protocol deviation): during the relational
battery the local stack was twice torn down mid-run by the session environment (background
task reaping). The engine's crash-reconcile marked the orphaned runs `failed` on restart,
and the battery's resume logic re-ran the affected reps on fresh duplicates (same generation
seeds → identical worlds); 6 spent duplicates retained per D20. Manifest rows for the
aborted attempts carry the connection errors verbatim.

## 6. Extension study (§4)

### E1 — heterogeneous demographic speeds (COMPLETE, 2026-07-22)

Model `exp-D-E1-heterospeed` (`6a5fbdf38318dd0f49308d38`): 3 archetypes 60/180/60 @
1.6/1.33/1.1 m/s (tier speeds scaled per class), total-population termination. 30 reps,
gen seeds 601–630 (`extension/e1/raw/`, engine `525dca0`): **30/30 `condition_met`**.
(The first battery launch was wound down mid-flight on user instruction — 3 spent duplicates
retained per D20 — and rerun to completion the next day, same seeds.)

| Pre-registered hypothesis (one-sided, α=0.05, exploratory) | Docked | E1 | Verdict |
|---|---|---|---|
| (a) egress-time SD ↑ | 1.53 s | **12.62 s** (F=68.4, p<10⁻⁶) | **PASS** |
| (b) per-agent egress p95 ↑ | 380.6 s | **452.9 s** (Welch p<10⁻⁶) | **PASS** |
| (c) mean total egress ≥ docked | 381.63 s | **453.18 s** [448.5, 457.9] (+18.8%, p<10⁻⁶) | **PASS** |

Per-class mean egress (rep-level examples): fast ≈ 160–180 s, medium ≈ 260–310 s, slow ≈
424–436 s — total egress is dictated by the slow 20%, exactly the demographic-tail effect the
extension was designed to demonstrate (capability demo, NOT a validated realism claim, per
§4's Larooij armor). Metrics: `extension/e1/metrics.json`.

### E2 — `archetype_decision` LLM extension (COMPLETE, 2026-07-24)

Model `exp-D-E2-decision` (`6a63aa764ccaa6983ac98337`) = the docked model + the EXP-E
DecisionMenu {proceed_to_exit, follow_crowd, wait_briefly, seek_alternate_route}: the 10 SGEM
tiered movement rules are **gated on `decision == proceed_to_exit`**, so the docked speed-density
routing runs only when the LLM chooses to proceed; `follow_crowd` → move toward the nearest
neighbour; `wait_briefly` / `seek_alternate_route` → hold (the single central corridor has no
true alternate route — the EXP-E single-exit rationale). Strategy `decision`, ArchetypeMode
`distribution`, target **gpt-4.1-mini** (model-level; run without a per-run override, D38).
Framing per §4: a **capability demonstration of the metasystem, NOT a validated-realism claim**
([Larooij2025] armor).

**Cost-driven reconfiguration (D40).** The engine packs the full member roster into every
archetype-decision prompt: at N=300 each consultation was **~119k prompt tokens/call** → a single
run cost **~$3.53**, incompatible with the user's $5 cap (and 5 reps ≈ $18). Per protocol §6 /
the risk table (trim reps / raise F) and analogous to the D31 feasibility scale-down, E2 was
reconfigured to **N=60, DecisionFrequency 10, 3 reps** (seeds 651–653), step cap 1000, with a
matching **rules-only N=60 reference** (`exp-D-E2-ref-rules-n60` `6a63b1824ccaa6983acc495d`,
3 reps, gen seeds 671–673) so the comparison is same-scale. Going-forward E2 spend: **$0.93** for
the 3 N=60 reps (185 calls, 2.28M prompt + 13.9k completion tokens, gpt-4.1-mini $0.40/$1.60 per
1M; ~210 s active/run); the stopped N=300 discovery pilot cost ~$3.53 separately. All « $5.

| Metric | rules-only N=60 ref | E2 archetype_decision N=60 |
|---|---|---|
| runs `condition_met` | 3/3 | 3/3 |
| mean total egress (s) | 166.5 (SD 0.71) | **306.5** (SD **61.78**; 256 / 393.5 / 270) |
| within-run per-agent egress SD (s) | 19.86 | **44.92** |
| decision-label share | — (rules-only) | proceed 67.2 % / follow 20.1 % / wait 6.4 % / alt 6.3 % |

| Pre-registered expectation (§4 E2, exploratory) | Verdict |
|---|---|
| (a) egress-time variance ↑ vs rules-only | **PASS** — per-agent egress SD 44.9 s vs 19.9 s (×2.3); across-rep total-egress SD 61.8 s vs 0.71 s |
| (b) mean total egress ≥ rules-only | **PASS** — 306.5 s vs 166.5 s (+84 %) |
| (c) non-degenerate label mix (no single label > 90 %) | **PASS** — max share 67.2 % (all four labels present) |
| (d) LLM fallback rate < 5 % | **PASS (proxy)** — no engine fallback counter; 3/3 `condition_met`, every decision step recorded labels, no execution errors |

**Interpretation.** Attaching LLM archetype decisions to the docked corridor model makes egress
both **longer and far more variable** than the identical rules-only routing: `wait_briefly` holds
and `follow_crowd` herding delay a distribution-sampled fraction of the population each decision
window, so run-to-run total egress swings 256–393 s (rules-only is a near-constant 166 s) and the
per-agent egress spread roughly doubles. This is the intended capability demonstration — the same
docked physics, now driven by a language model that introduces hesitation and crowd-following —
not a claim that these behaviours match real evacuees. Outputs: `extension/e2/stats.json`,
`extension/e2/run-{651,652,653}/`, `extension/e2/ref-rules-n60/`, harness
`expd_e2_{setup,reconfig,battery,ref,stats}.py`.

## 7. Docking verdict (summary for the article)

**Partial docking with documented differences** (pre-registered fallback, [Axtell1996];
Wilensky–Rand level-2 claim scoped accordingly):

1. **TOST equivalence on mean egress: PASS** — −35.15 s (−8.43%) against a ±15% margin;
   90% CI [−36.12, −34.18] s entirely inside ±62.52 s.
2. **KS on distributions: reject** (D = 1.0) — attributed to the documented RNG-structure
   difference (IntelliSim reps vary by initial placement only; the baseline adds per-tick
   random exit-node draws + tie-break noise), not to a mean-level disagreement.
3. **Relational check: PASS** — doubling N produces the same-direction, comparably-small
   sub-linear response on both sides (×1.092 vs ×1.061).
4. Both sides: 100% clean drains, monotone remaining-count curves, zero censoring
   (30+30 reps + 10+10 relational reps).

Level-1 datum: the docked model was generated **valid + simulation-ready in one turn**
(gpt-4.1, 4 322 tokens, 14.5 s) from a neutral ODD-style description, then refined with 5
logged mechanical edits (no behavioral re-authoring by hand: the LLM's own removal rules,
termination, geometry, and exit stayed).

## 8. Deviations

- **D31**: N=300 (published 2000) — feasibility scale-down, pre-registered before any runs;
  experiment-local units 0.7 m / 0.5 s; 30 reps/side.
- Generation driven via the REST API instead of the Playwright UI (mechanics-only deviation;
  creation timing is not measured in EXP-D; UI-driving automation was not used for this run).
- **D40**: E2 feasibility scale-down — N 300→60, DecisionFrequency 5→10, reps 5→3 (protocol §6
  levers), with a same-scale rules-only N=60 reference, because the archetype-decision prompt
  packs ~119k tokens/call at N=300 (~$3.53/run, incompatible with the user's $5 cap). Capability
  demo, not parity; all four E2 expectations still pass. The stopped N=300 discovery pilot
  (~$3.53) and its spent sims are retained per D20.
