# The IntelliSim Experiment Campaign

This folder is the public record of the experiment campaign behind the article's empirical
sections: pre-registered protocols, the measurement harness, exported model definitions,
per-experiment reports, aggregated statistics, figures, and raw per-replication exports.

## Layout

| Path | What it is |
|---|---|
| `protocols/` | Pre-registered experiment protocols and model specifications (ODD), frozen before execution |
| `harness/` | Python measurement harness: API client, ensemble runner, per-experiment statistics, figure generation; `configs/` holds one YAML per battery, `netlogo-experiments/` the NetLogo BehaviorSpace definitions |
| `results/` | One folder per experiment (see table below) plus the consolidated `CAMPAIGN-STATISTICS.md`, `KEY-NUMBERS.md` and `figures/` (the figures used in the manuscript) |
| `ARTIFACTS.md` | Registry of every entity the campaign created in the metasystem (chats, models, simulations, runs) — nothing was deleted; verified against the live database |

## The experiments

| Folder | Question | In the article |
|---|---|---|
| `results/exp-a/` | How fast/reliably does natural language become a runnable simulation? | §Model Generation; generation timings and fidelity |
| `results/exp-b-v2/` | RiMEA v3.0.0 verification battery (core tests 1, 5, 6, 7, 10; stretch 4, 12, 13) | Table 2 |
| `results/exp-c-v2/` | SFPE hydraulic hand-calculation verification (single-room egress) | Table 3 (rows 1–4), Fig. 2a |
| `results/exp-d/` | Docking against a third-party NetLogo evacuation model | Table 3, Fig. 2b |
| `results/exp-e/` | Cost/behavior trade-off of the LLM execution strategies | Table 4 |
| `results/exp-f/` | Generality: wildfire percolation vs NetLogo Fire | Table 3, Fig. 3a |
| `results/exp-g/` | Generality: SIR epidemic vs analytic bound and NetLogo epiDEM | Table 3, Fig. 3b |

## How to read an experiment folder

1. `README.md` — a short orientation (this is the only file written after the campaign).
2. `REPORT.md` — the frozen results report: setup, pre-registered criteria, measured values, verdicts.
3. `stats.json` / `metrics.json` — the aggregated numbers the report and the article cite.
4. `setup/` or `reference-model/` — the exported IntelliSim model definitions (JSON) the runs used.
5. `raw/` (and per-condition subfolders) — per-replication exports (CSV, the larger ones
   gzipped) with seeds and `manifest.json` provenance; every number in the article traces back
   to these. Layouts vary slightly per experiment: exp-a nests by scenario (`evacuation/`),
   exp-b-v2 keeps per-test folders with per-test metrics.

The consolidated layer lives directly under `results/`: `KEY-NUMBERS.md` (each headline number
with its source file), `CAMPAIGN-STATISTICS.md`, and `figures/` with the three figures used in
the final manuscript (m1 = Fig. 1, m4 = Fig. 2, m5 = Fig. 3; of the six candidate figures m1–m6
generated during the campaign, the manuscript uses these three).

## Provenance

- **System version:** the code in this repository — core 0.1.2, front 0.1.2, provider SDK 0.1.1,
  OpenAI provider 0.1.1. The RiMEA and SFPE batteries (`exp-b-v2`, `exp-c-v2`) ran on the 0.1.2
  engine (core commit `55a7a6b`); earlier batteries record their exact engine commit in their
  run manifests.
- **Campaign snapshot:** experiment files exported at campaign-repository commit `bfca2d8`.
- **Baseline tooling:** NetLogo 7.0.0 (Fire, epiDEM Basic, and the third-party evacuation model).
- **LLM models invoked in the experiments reported here** (they are experimental data, named per
  experiment in the reports): gpt-4.1 (generation), gpt-4.1-mini (decision arms), gpt-4o
  (exploratory full-control arm); gpt-4.1-nano and gpt-4o-mini appear only in capability/smoke
  probes.
- **Statistics:** 30 replications per condition unless a protocol says otherwise, 95% CIs,
  TOST equivalence bounds and KS tests as pre-registered, Benjamini–Hochberg correction where
  families of tests are involved.

## Notes on naming and scope

- The `-v2` suffix marks final re-runs of the RiMEA/SFPE batteries on the 0.1.2 engine. The
  superseded first runs are not part of this archive but remain registered in `ARTIFACTS.md`.
- The generation benchmark (`exp-a`) covers three scenarios: evacuation lives in
  `exp-a/evacuation/`; the wildfire and epidemic generation attempts live with their scenarios,
  in `exp-f/generation/` and `exp-g/generation/`.
- Campaign documents (result reports, run manifests) reference the protocol files by their
  original repository paths of the form `experiments/<scenario>/...`; in this archive those
  protocol files live under `protocols/<scenario>/...`.
- Protocol, spec and report documents occasionally reference campaign-internal working files
  (RUNBOOK, STATUS, decision-register entries `D<n>`, article drafting notes) that are not part
  of this public archive; nothing needed to interpret the results depends on them.
- Third-party files included here (archived NetLogo Models Library models) carry their own
  licenses — see `../THIRD-PARTY-NOTICES.md`.
- Not included here: a Level-3 analysis-quality study, reported in a
  separate future article; vendor billing exports; and the third-party docking baseline model,
  which is available from its authors via DOI [10.25937/8bf3-h968](https://doi.org/10.25937/8bf3-h968).

## Reproducing

Launch the full stack (repository root `README.md`), install the harness dependencies
(`harness/pyproject.toml`), then drive a battery with its YAML config — see `harness/README.md`
and `harness/20-harness-spec.md`. NetLogo baselines run headless from the BehaviorSpace XMLs in
`harness/netlogo-experiments/`. LLM-dependent results reproduce statistically, not bit-for-bit;
rule-based batteries are deterministic given the recorded seeds.
