# EXP-D baseline target fact sheet — CoMSES BNE evacuation ABM (D23)

> Protocol §1.1 (`experiments/30-evacuation/34-docking-protocol.md`). This filled sheet is the
> **single source** for EXP-D §3–§4 parameters. Facts below are read from the downloaded archive
> (`extracted/` — code, ODD+D PDF, CITATION.cff) and the CoMSES release page; nothing is quoted
> from memory. Downloaded + verified 2026-07-21.
>
> **Note (public archive):** the downloaded CoMSES archive (`comses-bne-2.0.0.zip`, `extracted/`)
> is third-party GPL-3.0 code and is **not redistributed** here — retrieve it via
> DOI [10.25937/8bf3-h968](https://doi.org/10.25937/8bf3-h968). The SHA-256 below identifies the
> exact file used.

| Field | Value |
|---|---|
| Name / authors / year / source key | **"A Bayesian Nash Equilibrium (BNE)-informed ABM for pedestrian evacuation in different constricted spaces"** — Wang, Yiyu (ORCID 0000-0002-1804-2335); Ge, Jiaqi (0000-0001-6491-3851); Comber, Alexis (0000-0002-3652-7846), University of Leeds; 2023. Register keys **[CoMSES-BNE]** (code) + **[Wang2023-JASSS]** (companion paper, JASSS 26(3):6, DOI 10.18564/jasss.5037 — verified against jasss.org 2026-07-21). Author order confirmed from `CITATION.cff` |
| Exact version / URL / license / local copy path | **v2.0.0** (released 2023-10-11), DOI **10.25937/8bf3-h968** → comses.net codebase `e6f64320-2ab4-41ca-a98c-2639254e7b7f`, **GPL-3.0**. Local copy: `results/exp-d/baseline-model/comses-bne-2.0.0.zip` (SHA-256 `d9f0e5efc639812edc07bf05c6ba855bee9b3ea8a91bfa50f4cf262f71e4899c`) + `extracted/`. NetLogo requirement: CoMSES metadata says **6.2.2**; the `.nlogo` file's own version stamp says **6.3.0** (code stamp authoritative for format). Campaign runs it under **NetLogo 7.0.0 headless** (D22) with on-the-fly conversion — pilot must confirm clean load. Extension: `nw` (bundled) |
| ODD description available? | **Yes** — `extracted/docs/BNE-informed ABM_ODD-D documentation.pdf` (ODD+D per Müller et al. 2013, 13 pp; text extract in `odd-text-extract.txt`) |
| Space: world size, patch physical size, wrapping | Code: `min/max-pxcor −34..34`, `min/max-pycor −10..10` ⇒ **69×21 = 1449 patches**, **no wrapping** (both wrap flags off). (ODD §1.2 text says "68*20 = 1360" — discrepancy noted; the code is authoritative.) **Patch = 0.7 m × 0.7 m**: declared implicitly by the density formula `count / (0.7² · patches)` in `set-speed` and by ODD §4.1 ("average step length of adults is around 0.7 meter"). World ≈ 48.3 m × 14.7 m |
| Time: tick semantics; declared tick↔seconds mapping | ODD §1.2 explicitly declares **no absolute temporal scale**. Speed-anchored mapping (protocol §3.3, logged in D31): default `Moving-speed` 1.0 patch/tick is the free-moving reference speed = **1.4 m/s** (ODD §4.1) ⇒ **1 tick = 0.7 m ÷ 1.4 m/s = 0.5 s** (consistent with ODD's "average response time of about 0.5 second") |
| Agents: N, placement, attributes | `Number-of-Evacuees` slider (published experiments: 2000; **EXP-D: 300**, see D31). Placement: uniform-random over patches with `pxcor ≤ min-pxcor + round(70·Initial-position/100)` — at the fixed 15% that is **x ≤ −23**, a 12-column × 21-row strip (252 patches ≈ 123.5 m²; no barriers there; at N=300 initial density ≈ 2.43 P/m² < 4 ⇒ free-moving at setup). **Multi-occupancy allowed; agents are points** (no radius/footprint, no agent–agent exclusion). Random initial headings. Per-agent `speed` recomputed every tick by the **SGEM speed–density relation** (Lo et al. 2004, [Lo2004]): `V = Moving-speed` at ρ≤4 P/m²; `V = Moving-speed·(0.03ρ²−0.64ρ+3.36)/1.4` at 4<ρ<8; `V = Moving-speed/14` at ρ≥8, where ρ = evacuees on the agent's patch + Moore neighbours ÷ (0.49 m² · passable patch count) |
| Behavior rules (movement, exit choice, interaction) — SR mode summary | `nw`-extension node network: one node per passable patch, links to Moore neighbours. Each tick each SR evacuee: (1) `set-speed` (SGEM above); (2) `find-shortest-path` — from the node on its patch, face the neighbouring node minimising **hop count** (`nw:turtles-on-path-to`) to one **randomly chosen** exit node (`one-of exits`, re-drawn every tick); (3) `fd speed`. **No agent–agent interaction of any kind** — crowding acts only through the SGEM speed term. (`Expected-Comfort-Utility` still executes every tick in SR mode but does not influence SR movement.) Removal (`already-go-out` + in-pathfinding check): die on reaching an exit node / standing on an exit patch / Euclidean distance < 1 to a randomly-picked exit node |
| Exit(s): count, position, width | **1 exit**, east edge (`pxcor = 34`): patches with `abs pycor ≤ round(Exit-width/2)`. At the fixed `Exit-width = 4` ⇒ **5 patches, y ∈ −2..2 = 3.5 m realized** (slider-vs-realized quantization documented; mirrors the door-quantization theme from EXP-A) |
| Termination + egress-time definition | `go` stops when **`not any? evacuees`**; egress time = tick count at stop. (The archive's embedded BehaviorSpace experiments use `count evacuees ≤ 2` — NOT used by EXP-D; we pre-register remaining = 0 with a 5000-tick cap.) Per-tick metric: `count evacuees` (remaining occupants) |
| Stochastic elements + seed control | Setup: initial locations, initial headings (and behavioural-model allocation in mixed modes — inert in pure SR). Run-time (SR): per-tick random exit-node draw (`one-of exits`), `min-one-of` tie-breaking, and inert `Expected-Comfort-Utility` draws. Seed control: BehaviorSpace `random-seed` per rep — **EXP-D: 20001…20030** |
| Parameter table (every slider/global, value fixed for EXP-D) | See below |
| Published results to reproduce | JASSS 26(3):6 experiments sweep %BNE 0–100 in the **mixed** modes (evac time + mean U_ec, 50 reps/point; outputs at Mendeley 9v4byyvgxh/1); ODD Table S4 gives the settings. A standalone pure-SR corridor figure is **not** published ⇒ nothing to reproduce numerically; docking is a two-sided same-configuration comparison (protocol §2), with the published parameter values documented here |

## EXP-D fixed configuration (pre-registered; D31)

| Slider / global | Published (ODD Table S4) | EXP-D value | Note |
|---|---|---|---|
| Moving-pattern | BNE mixed with SR/RF | **"Shortest Route"** | D23: dock the SR baseline mode |
| Barriers-mode | Horizontal/Vertical/Squares | **"Narrow Corridors-Horizontal"** | Corridor archetype (published Exp. 1 scenario) |
| Corridor-width | 1–5 (swept) | **4** | Published Exp. 1 max + the archive's embedded BehaviorSpace value |
| Number-of-Evacuees | 2000 | **300** | Scale-down, D31: IntelliSim-side feasibility; parity needs identical params, not the published N |
| Exit-width | 4 | **4** | ⇒ 5 exit patches (3.5 m) realized |
| Moving-speed | 1.0 | **1.0** | = 1.4 m/s free speed under the unit mapping |
| Initial-position | 15% | **15** | Spawn strip x ≤ −23 |
| Probability-competing | 50% | **50** | No effect on SR movement (kept at default) |
| Percent-of-BNE_evacuees | 0–100 swept | **50 (unused)** | Inert in pure SR mode |
| Percent-of-RFleaders | 20% | **20 (unused)** | Inert in pure SR mode |
| Radius | 2 | **2 (unused)** | RF-only vision |
| Barriers-side-length | 11–7 (squares) | **10 (unused)** | Not read in Horizontal mode |
| weight-Ud / weight-Uec | 2.00 / 2.00 | **2.00 / 2.00 (unused)** | BNE-only utilities |

**Ensemble pre-registration:** 30 reps per side (protocol §3.1 allows 30 minimum; equal-size ensembles per §2). NetLogo seeds **20001…20030**; IntelliSim generation seeds **201…230** (D16 semantics — the reproduction is stochastic at initialization only unless §3.2 finds otherwise). Tick cap 5000.

## Geometry sketch — "Narrow Corridors-Horizontal", width 4 (from `horizontal-corridors 4`)

Two blockades spanning x ∈ [−5, 30]: top block rows y ∈ [2, 8], bottom block rows y ∈ [−8, −3].
This leaves **three** horizontal corridors through the barrier span (ODD §3.2 confirms "three
narrow corridors"): central rows −2..1 (4 rows = 2.8 m), top edge rows 9..10 (2 rows = 1.4 m),
bottom edge rows −10..−9 (2 rows = 1.4 m). Open areas: west of x=−5 (spawn side) and east of
x=30 (exit side). Exit patches at x=34, y −2..2.

## Unit mapping for the IntelliSim reproduction (D31; differences table will restate)

Experiment-local units (deviation from the campaign's D11 0.4 m/0.3 s convention, per protocol
§3.3 "map the baseline via its declared patch/tick meaning"): **1 IntelliSim cell = 1 patch =
0.7 m; 1 step = 1 tick = 0.5 s** — a 1:1 grid mapping (69×21 cells) that eliminates geometry
rounding entirely; speed 1.0 cells/step = 1.4 m/s. Both sides convert to seconds via ×0.5 for
all statistics.
