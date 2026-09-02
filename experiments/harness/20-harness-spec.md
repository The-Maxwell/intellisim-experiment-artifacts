# Harness Spec — Python experiment harness + NetLogo runner

> **Purpose.** Design of the small Python package that drives every scripted part of the campaign: run ensembles against the IntelliSim REST API, run NetLogo baselines headless, normalize both into one tidy data schema, compute the pre-registered statistics, and render article figures. Build target: Phase 1 (see [`../RUNBOOK.md`](../RUNBOOK.md) §4, [`../STATUS.md`](../STATUS.md)). Quantitative targets and statistical methodology it implements live in [`../article/03-baselines-and-benchmarks.md`](../article/03-baselines-and-benchmarks.md) (esp. §8); engine prerequisites in [`../engine/10-engine-upgrades-spec.md`](../engine/10-engine-upgrades-spec.md).
>
> API facts below were verified against `intellisim.core` code on 2026-07-16 (`modules/simulations/api.go`, `run_api.go`, `run_dtos.go`, `dtos.go`, `analysis_api.go`, `analysis_dtos.go`, `responses.go`). Re-verify at build time — the engine tree moves fast and U1–U5 will change parts of this surface.

---

## 1. Scope & non-goals

**In scope (the harness does):**

- Drive **run ensembles** on existing IntelliSim simulations (seeded replications, pacing, polling, data pull) — EXP-B, C, D, E, F, G run batteries.
- Run **NetLogo 6.x headless** baselines via BehaviorSpace (Fire, epiDEM, evacuation docking target) and normalize their CSVs — EXP-D, F, G baselines.
- Provide the **determinism gate** (same sim + seed twice → identical series) used as Phase-1 acceptance and as a pre-battery check.
- Implement the **statistics** of baselines §8 (CI, KS, TOST, logistic midpoint, BH, SIR final-size solver) and the **figure rendering** for the inventory in [`../article/00-article-outline.md`](../article/00-article-outline.md) §4.
- Define and validate the **`timings.json` schema** (§9) that interactive Playwright UI sessions write for EXP-A.
- Enforce the **results/ layout + manifest contract** (§2) so every reported number traces to raw files (RUNBOOK §3).

**Non-goals (the harness does NOT):**

- **Not a replacement for metasystem features.** Level-1 generation, Level-2 execution, Level-3 analysis all run inside IntelliSim; the harness only orchestrates and observes via the public REST API. No engine logic is re-implemented (the one deliberate exception: analytic references like the SIR final-size solver, which exist precisely to be engine-independent).
- **No UI scripting.** EXP-A and all UI-workflow measurements are driven interactively through Playwright-based browser automation against `http://localhost:3000`. The harness's only involvement is the `timings.json` schema those sessions write and the downstream stats/figures that consume it.
- **No packaging ceremony.** Plain scripts + one `pyproject.toml` for dependency pinning inside this repo. Not published, no wheel, no CLI entry-point registration — invoked as `python -m harness.<module>` or plain `python harness/<script>.py` from the repo root, with a venv per [`../RUNBOOK.md`](../RUNBOOK.md) prerequisites (Python 3.10+).
- **No DB access.** MongoDB is reached only through the REST API. No direct driver connections (no `mongosh` on this machine anyway; see RUNBOOK §1).
- **No destructive operations, ever (D20).** The harness never deletes anything from the metasystem — no sims, models, chats, runs, or analyses, campaign-created or otherwise. No delete methods are implemented. Every entity the harness creates is appended as a row to `results/ARTIFACTS.md` (RUNBOOK §3).

---

## 2. Layout

```
harness/
  20-harness-spec.md      ← this file
  pyproject.toml          ← Python 3.10+; deps: requests, PyYAML, pandas, numpy, scipy, matplotlib
  README.md               ← 1-page: venv setup, module invocations, config pointers
  intellisim_client.py    ← thin REST client (§3)
  ensemble.py             ← ensemble runner (§4) + determinism gate entry point (§5)
  netlogo.py              ← NetLogo headless wrapper + CSV normalizer (§6)
  stats.py                ← statistics functions (§7)
  figures.py              ← article figure rendering (§8)
  timings_schema.py       ← timings.json validation helper (§9)
  configs/                ← per-experiment YAML configs (exp-b-test1.yaml, exp-c.yaml, exp-f-sweep.yaml, …)
  netlogo-experiments/    ← BehaviorSpace XML setup files (§6)
  notebooks/              ← optional exploratory notebooks (never the source of reported numbers)
```

Dependency policy: `requests`, `PyYAML`, `pandas`, `numpy`, `scipy`, `matplotlib` only. Retry/backoff is hand-rolled (a dozen lines) rather than a dependency. `statsmodels` may be added later only if the TOST implementation in §7 proves insufficient.

### 2.1 `results/` layout contract (mirrors RUNBOOK §3)

```
results/
  _smoke/                       ← Phase-1 pilot artifacts (§10)
  exp-<id>/                     ← e.g. exp-b-test1, exp-c, exp-f
    raw/                        ← everything pulled from APIs / NetLogo, untouched
      manifest.json             ← REQUIRED — no manifest → the result does not exist
      <sim_id>-rep<k>-steps.csv(.jsonl)   ← per-run step export (U3) or paged-JSON dump
      <sim_id>-rep<k>-series-<property>.json
      <sim_id>-rep<k>-simulation.json     ← final GET /simulations/:id body (statistics, token_usage, execution runs)
      model-snapshot.json                 ← GET /simulations/:id/model-snapshot of the base sim
      netlogo/<experiment>-table.csv      ← raw BehaviorSpace table output (baseline experiments)
      tidy.csv                            ← normalized tidy data (§6.3) derived from the above
    figures/                    ← rendered by figures.py (F<n>-<slug>.pdf + .png)
    REPORT.md                   ← write-up: protocol doc + deviations + tables + verdicts vs pre-registered criteria
```

### 2.2 `manifest.json` schema (written by ensemble.py; hand-written for manual work items)

```jsonc
{
  "schema_version": 1,
  "experiment": "exp-c",                          // results/<experiment>/ folder name
  "protocol_doc": "experiments/30-evacuation/33-sfpe-protocol.md",  // repo-relative
  "protocol_commit": "<git rev-parse HEAD of intellisim.experiments at run time>",
  "created_at": "2026-07-23T14:05:00+03:00",      // ISO-8601 with offset
  "engine_commit": "<git rev-parse HEAD of ../intellisim.core at run time>",
  "engine_dirty": false,                          // git status --porcelain non-empty → true (warn loudly)
  "model_id": "<mongo hex id>",
  "model_snapshot_path": "raw/model-snapshot.json",
  "base_sim_id": "<mongo hex id>",                // the sim the ensemble started from
  "sim_ids": ["<id1>", "<id2>"],                  // every sim touched (base + duplicates)
  "seeds": [424201, 424202, "..."],               // effective per-rep seeds, rep order
  "config_path": "harness/configs/exp-c.yaml",    // repo-relative copy of the driving config
  "harness_args": "python -m harness.ensemble configs/exp-c.yaml",
  "runs": [                                       // one row per rep, ALWAYS appended (incl. failures)
    {
      "rep": 1,
      "sim_id": "<id>",
      "seed": 424201,
      "run_seq": 1,                               // ExecutionRun.Seq used for this rep
      "status": "finished",                       // finished | stopped | failed | harness_error
      "final_step": 367,                          // last recorded step
      "termination_reason": "condition_met",      // from U2, when available
      "active_duration_ms": 12345,
      "files": {
        "steps": "raw/<sim_id>-rep1-steps.csv",
        "simulation": "raw/<sim_id>-rep1-simulation.json"
      },
      "token_usage_total": { "prompt_tokens": 0, "completion_tokens": 0, "reasoning_tokens": 0, "total_tokens": 0, "calls": 0 },
      "error": null                               // populated on failure (APIError body or exception string)
    }
  ],
  "netlogo": {                                    // present only for baseline pulls
    "netlogo_version": "6.4.0",
    "model_path": "<abs path>",
    "experiment_name": "fire-density-sweep",
    "setup_file": "harness/netlogo-experiments/fire.xml",
    "table_csv": "raw/netlogo/fire-density-sweep-table.csv"
  },
  "notes": ""
}
```

Rules: `runs[]` is append-only (failures recorded, never dropped); `seeds[]` must equal the per-rep effective seeds in order; `engine_dirty: true` is allowed for pilots but blocks a full battery (abort with an explicit message). The manifest is (re)written atomically (write temp + rename) after every rep so a crashed battery is resumable.

---

## 3. REST client (`intellisim_client.py`)

Single class `IntelliSimClient` over `requests.Session`. Base URL `http://localhost:8080/api/v1/intellisim` (constructor-overridable).

### 3.1 Auth

- Mint a browserless bearer: `POST http://localhost:9090/token` with form body `grant_type=client_credentials` → JWT for the auth-mock's **active persona** (RUNBOOK §2). Sent as `Authorization: Bearer <token>` on every call.
- Cache the token; on any `401`, re-mint once and retry the request; second `401` → hard fail (stack misconfigured).
- Admin-only endpoints are not needed by the harness; if one ever is, it requires `AUTH_ADMIN_ENABLED=true` in core `.env` + dev-admin persona (RUNBOOK §2).

### 3.2 Error handling & retry/backoff

- All error bodies are the `APIError` envelope `{code, message, fields?}`; `validation_failed` is always HTTP 422. The client raises a typed `IntelliSimAPIError(status, code, message, fields)` carrying the envelope.
- **Retry policy:** idempotent `GET`s retry up to 3× on connection errors / 5xx with exponential backoff (0.5 s, 1 s, 2 s + jitter). **State-changing `POST`/`PUT`/`DELETE` are never auto-retried** (a lost-response `POST /run` may have started the run; the ensemble layer handles that case by re-polling status instead — §4.4). Token mint is retryable.
- Default request timeout 30 s (file downloads 300 s).

### 3.3 Operations (verified against code 2026-07-16)

| Method | Path | Purpose / notes |
|---|---|---|
| `get_llms()` | `GET /llms` | Readiness check: OpenAI provider registered, target models advertised |
| `get_model(id)` | `GET /models/:id` | Reference model definition |
| `update_model(id, body)` | `PUT /models/:id` | Rarely needed (e.g. authoring U2 termination in the model). **Gotcha:** body is wrapped — `{"model": {...}}` (RUNBOOK §2) |
| `create_simulation(...)` | `POST /simulations` | Body `{model_id (req), name?, description?, steps?, seed?, llm_generation_target?, llm_execution_target?}` |
| `get_simulation(id)` | `GET /simulations/:id` | Status poll + final pull: carries `status`, `seed`, `statistics`, `token_usage` (§3.6), `execution_runs` (incl. `seq`, `active_duration_ms`, and post-U2 `termination_reason`) |
| `update_simulation(id, body)` | `PUT /simulations/:id` | **Full replace** (`UpdateSimulationRequest`: name req, description, steps, seed, llm targets, agents, environment, widgets). The seed helper (§3.4) must GET-then-echo. TODO-VERIFY at build: exact response→request field echo mapping (strip read-only fields) |
| `generate_simulation(id, scope, seed=None, target=None)` | `POST /simulations/:id/generate` | 202 async. Body `{scope: {kind: full\|environment\|agents, agent_uids?, parts?}, llm_generation_target?, seed?}`. Omitted seed → engine rolls a fresh JS-safe one; supplied seed pins the world. Wait via poll until `status == ready` (or `generation_failed`) |
| `duplicate_simulation(id, name=None)` | `POST /simulations/:id/duplicate` | Copies the INITIAL world (post-2026-07-09 engine); duplicate keeps the same `seed` → change it before running (§4.2) |
| `run(id, llm_execution_target=None, seed=None)` | `POST /simulations/:id/run` | 202. Body today: `{llm_execution_target?}`. `seed` is **forward-compat for U1 step 2** (`RunRequest.seed`) — the client sends it only when set; until U1 lands engine-side it must stay `None`. 409 `run_in_flight` if already running/paused; 422 `not_runnable` from `ValidateRunnable` |
| `control(id, action, speed_ms=None)` | `POST /simulations/:id/control` | `action ∈ {pause, resume, stop, set_speed}`; `speed_ms` required for `set_speed` (0–10000), optional piggyback otherwise. Headless pacing: `set_speed` 10–25 ms right after run start (RUNBOOK §5) |
| `get_steps(id, from_=0, to=None, page=1, page_size=500)` | `GET /simulations/:id/steps?from&to&page&page_size` | Replay pages `{items, has_more}`; omitted `to` = last recorded step. Server default page_size is 20 — the client always passes its own (500) and loops on `has_more` |
| `export_steps(id, format="csv", from_=None, to=None)` | `GET /simulations/:id/steps/export?format=csv\|jsonl&from&to` | **U3 — design target.** Streams flattened rows `step, type, uid, reference_id, x, y, state, decision, <property columns>, statistics(json, env rows)`. Written straight to disk. **Fallback if U3 is late:** `export_steps_fallback()` assembles the same flattened CSV client-side from paged `get_steps` (slower; identical downstream schema so nothing else changes) |
| `results_summary(id)` | `GET /simulations/:id/results/summary` | Property inventory (entries tagged `entity_type: agent\|shape`) — used to autodiscover series to pull |
| `results_series(id, property, aggregation, agents=None, entity_type=None, from_=None, to_=None)` | `GET /simulations/:id/results/series?property&aggregation&agents&entity_type&from&to` | Aggregated per-step series (`agents` repeats as an array param; server also accepts `agents[]`) |
| `get_model_snapshot(id)` | `GET /simulations/:id/model-snapshot` | Frozen source-model (full `ModelResponse`) → `raw/model-snapshot.json` in the manifest |
| `create_analysis(id, context_message, language, llm_target, name=None, selection=None)` | `POST /simulations/:id/analyses` | 202 async. Body: `{name?, context_message (req, ≤4000), language: en\|uk (req), llm_target (req), selection?: {step_from?, step_to?, …}}`. Wait via `list_analyses` poll until `completed`/`failed` |
| `list_analyses(id)` / `get_analysis(id, aid)` | `GET /simulations/:id/analyses`, `GET …/:aid` | analysis bookkeeping (incl. per-analysis token usage + warnings) |
| `download_analysis_pdf(id, aid, path)` | `GET /simulations/:id/analyses/:aid/file` | PDF stream from GridFS (`?download=1` for attachment disposition) |

Not used by the harness: WebSocket step stream + `POST /:id/stream-ticket` (live UI concern), `GET /:id/agents/:agentId`, SSE (see §3.5).

### 3.4 Seed control (U1) — RESOLVED 2026-07-18 (D21)

**Investigation result (core `dev` @ a6514f3):** PUT is **not** legal on a finished sim (`Editable()` = ready | generation_failed) and a finished sim can **never** be re-run (`ValidateRunnable` requires status `ready`; no status path leads back to `ready`) → **a simulation runs at most once**. Seed setting therefore always happens on a fresh **`ready` duplicate** before its only run.

`set_run_seed(sim_id, seed)` — the default and only implemented path:

1. **PUT-seed path** (`seed_mode: put`, D21 default): `GET /simulations/:id` → echo the editable fields into `UpdateSimulationRequest` with only `seed` changed → `PUT`. Legal because the duplicate is `ready`; PUT never regenerates, so the echoed agents/placement stay byte-identical; the run RNG reads `sim.Seed` at run start (`runtime.go:214`). Caveat (record in manifest): after PUT-seed the duplicate's stored seed describes its **run dynamics**, not its world's generation — world provenance = source sim ID (ARTIFACTS.md row).
2. **Run-body path** (`seed_mode: run_body`): forward-compat only — `RunRequest.seed` is NOT implemented engine-side (U1 step 2 deferred per D21; revisit only if the pilot exposes a blocker). The client keeps the flag but must reject configs selecting it until the engine supports it.

### 3.5 Progress: polling, not SSE

SSE (`GET /simulations/:id/events`: `generation.*`, `run.progress`, `run.completed`, `analysis.*`) exists but the harness **polls** instead — simpler, restart-proof, and rate-friendly:

- `wait_until(sim_id, statuses, interval_s=2, timeout_s=…)` polls `GET /simulations/:id`.
- Terminal run statuses: `finished | stopped | failed`; non-terminal: `queued | running | paused`. Generation: wait for `ready` vs `generation_failed`.
- Default timeout computed, not guessed: `steps × (step_delay_ms + per_step_overhead_ms) / 1000 × 3 + 60 s` (LLM runs: multiply by a config factor, default 10×). Timeout → `control(stop)` + mark rep `harness_error` (never leave a zombie run occupying the concurrency cap).

### 3.6 Token usage fields

From `GET /simulations/:id` → `token_usage` (`SimulationTokenUsageDTO`): `{total, by_model[], by_agent[], by_purpose[], by_generation[], by_run[]}`; each entry is `{provider_uid, model_uid, effort, prompt_tokens, completion_tokens, reasoning_tokens, total_tokens, calls, latency_ms}`. `by_run` is indexed by `ExecutionRun.Seq − 1` — the ensemble stores the **per-rep** `by_run[seq-1]` slice in the manifest row plus the full object in `…-simulation.json`. `reasoning_tokens ⊆ completion_tokens` (breakdown, never a summand). EXP-E's measured `calls` vs N×F / A×F predictions come from `by_purpose[].calls` + `by_run[].calls`. Analyses carry their own usage on the analysis record.

---

## 4. Ensemble runner (`ensemble.py`)

### 4.1 Input — per-experiment YAML (`harness/configs/*.yaml`)

```yaml
experiment: exp-c                     # results/<experiment>/
protocol_doc: experiments/30-evacuation/33-sfpe-protocol.md

# World source: exactly one of
base_sim_id: "665f0c…"                # existing prepared sim (usual case)
model_id: null                        # else create a fresh sim from this model first

n_reps: 30
seed_base: 424200                     # rep k uses seed_base + k (k = 1..n_reps) …
seed_list: []                         # … unless an explicit list is given (len == n_reps)

rep_mode: duplicate                   # the ONLY mode (D21: a sim runs at most once — in_place is impossible)
seed_mode: put                        # put (D21 default) | run_body (forward-compat; engine-side U1 step 2 not implemented)
regenerate_per_rep: false             # true → per-rep POST /generate {scope: full, seed} for fresh
                                      # placement (docking mode, matches NetLogo per-rep setup);
                                      # false → identical initial world, only run RNG varies
# (no delete option — D20: campaign entities are never deleted; duplicates stay and are registered in results/ARTIFACTS.md)

run:
  llm_execution_target: null          # optional per-run override (EXP-E uses this)
  step_delay_ms: 10                   # applied via control set_speed immediately after run start

concurrency: 2                        # ≤ SIMULATIONS_MAX_CONCURRENT_RUNS (4) minus safety margin; default 2
poll:
  interval_s: 2
  timeout_s: null                     # null → computed per §3.5
  llm_factor: 10                      # timeout multiplier when llm_execution_target set / model uses LLM

collect:
  export_format: csv                  # csv | jsonl | paged   (paged = U3 fallback, §3.3)
  series:                             # optional extra aggregated pulls
    - {property: "evacuated", aggregation: "sum"}
  statistics: true                    # keep final GET /simulations/:id body (always on in practice)
  token_usage: true

output_dir: results/exp-c             # created if absent
```

### 4.2 Rep acquisition — `duplicate` only (D21)

*(The former `in_place` mode was removed 2026-07-18: the U1 investigation proved a simulation runs at most once — `ValidateRunnable` requires status `ready` and terminal statuses are never editable — so one-sim-N-runs cannot exist. This also kills the old multi-run `GET /steps` scoping question: every sim's step history belongs to exactly one run.)*

- **`duplicate`**: per rep `POST /:id/duplicate` (name `<base>-rep<k>`; no Editable gate on the source — a finished base sim duplicates fine, copying its INITIAL world) → set seed (§3.4; the duplicate inherits the base seed — identical trajectory otherwise!) → optional `regenerate_per_rep` with pinned seed → run → collect. Duplicates are **kept permanently** and registered in `results/ARTIFACTS.md` (D20). Entity-per-rep isolation; friendly to concurrency (engine allows 1 run per sim, ≤4 global).

`regenerate_per_rep: true` is the **docking mode**: NetLogo BehaviorSpace re-runs `setup` per rep (fresh random placement), so like-for-like docking reps need fresh placement too. Constraint: the model must not use LLM for generation in this mode (deterministic, free regen from the pinned seed); the protocols' docking models are strategy-placed, so this holds — assert it (`UsesLLMForGeneration` visible via model snapshot) and abort if violated.

All entities created by the runner are named with the `exp-<EXPID>-` prefix (RUNBOOK §3).

### 4.3 Algorithm

```
load config; git-capture engine_commit (+dirty), protocol_commit
resolve base sim (create from model_id if given; wait ready)
pull + store model-snapshot.json
plan reps: [(k, seed_k, expected files)]
resume scan: skip reps whose raw files exist AND manifest row says finished AND files non-empty (§4.5)
worker pool (concurrency):
  for each pending rep:
    acquire rep duplicate (§4.2)                # includes seed set / regenerate
    POST run (+ llm_execution_target)           # 409 run_in_flight → wait & retry once (§4.4)
    control set_speed(step_delay_ms)
    wait_until terminal (§3.5)
    collect: steps export → raw/…-steps.csv|jsonl
             series pulls → raw/…-series-*.json
             final GET sim → raw/…-simulation.json (statistics + token_usage + execution_runs)
    append manifest row (atomic rewrite)
finalize: normalize all raw pulls → raw/tidy.csv (§6.3 schema, tool="intellisim")
          print battery summary (finished/failed/skipped, wall time, token totals)
```

### 4.4 Failure policy

Per rep: **retry once** (fresh acquisition — a new duplicate, same seed), then record a failure row (`status: failed|harness_error`, `error` populated) and continue — **never silently drop a rep**. A lost `POST /run` response re-polls status before assuming failure (§3.2). Battery-level abort on 3 consecutive failures (stack almost certainly down). Reported n per condition = finished reps; failure counts go in `REPORT.md`.

### 4.5 Resumability

Re-running the same config skips reps whose manifest row is `finished` and whose files exist with plausible sizes (>0 bytes; steps row count ≥ final_step). Everything else (missing, failed, harness_error) is re-attempted with the same seed. `--force-rep k` / `--fresh` CLI flags override.

---

## 5. Determinism gate

`python -m harness.ensemble --determinism-check --sim <id> [--seed S] [--steps N]`

1. Preconditions: sim is rules-only (`llm_execution_target` unset and model execution strategies all `none` — asserted from the model snapshot), stack up.
2. Create **two duplicates** of the sim with the identical seed (§3.4 PUT-seed on each) and run each once — a sim itself runs at most once (D21), so "same sim twice" means a same-seed duplicate pair.
3. Pull both step series and compare a **canonical projection**: per step → sorted agent rows `(id, x, y, state, sorted properties)` + shape rows + env statistics; run-metadata (timestamps, durations, run seq) excluded. Compare SHA-256 of the canonical JSON; on mismatch print the first divergence (step, entity, field, values).
4. PASS = identical hashes. This is the Phase-1 acceptance gate (RUNBOOK §4 Phase 1 item 2) and **must be run before every battery** (baselines §8 "determinism checks"); ensemble.py runs it automatically when a config sets `determinism_gate: true` (default true for rules-only batteries).

Note "byte-identical" in campaign docs means this canonical-projection identity — wall-clock fields legitimately differ.

---

## 6. NetLogo runner (`netlogo.py`)

### 6.1 Invocation (Windows)

Wraps NetLogo headless BehaviorSpace (installed: **NetLogo 7.0.0** at `C:\Program Files\NetLogo\`, D22 — model files are the 7.x `.nlogox` XML format):

```
"C:\Program Files\NetLogo\netlogo-headless.bat" ^
  --model "<abs path to .nlogox>" ^
  --setup-file "<abs path to harness\netlogo-experiments\<study>.xml>" ^
  --experiment <experiment-name> ^
  --table "<abs path to results\<exp>\raw\netlogo\<name>-table.csv>" ^
  --threads 4
```

`netlogo.py` shells this out (paths quoted, absolute; NetLogo install dir + version from a `netlogo` section in the YAML config or `NETLOGO_HOME` env var), captures stdout/stderr to a log next to the CSV, and records the invocation in the manifest `netlogo` block. Library models (Fire, epiDEM Basic) are copied out of the NetLogo installation's models library into `results/<exp>/raw/netlogo/` first, so the exact `.nlogo` used is archived (the EXP-D third-party model is archived under `results/exp-d/baseline-model/` per RUNBOOK §4 Phase 1 item 4).

### 6.2 BehaviorSpace experiment XML — skeleton + per-study definitions

Skeleton (`harness/netlogo-experiments/<study>.xml`), placeholders in caps:

```xml
<?xml version="1.0" encoding="us-ascii"?>
<experiments>
  <experiment name="EXPERIMENT_NAME" repetitions="REPS" runMetricsEveryStep="EVERY_STEP">
    <setup>random-seed (SEED_BASE + behaviorspace-run-number)
setup</setup>
    <go>go</go>
    <exitCondition>EXIT_REPORTER_OR_OMIT</exitCondition>
    <metric>METRIC_REPORTER_1</metric>
    <metric>METRIC_REPORTER_2</metric>
    <steppedValueSet variable="PARAM" first="F" step="S" last="L"/>
    <!-- or: -->
    <enumeratedValueSet variable="PARAM">
      <value value="V1"/>
      <value value="V2"/>
    </enumeratedValueSet>
  </experiment>
</experiments>
```

Seeding: `random-seed (SEED_BASE + behaviorspace-run-number)` before `setup` makes every rep reproducible and distinct; `SEED_BASE` mirrors the IntelliSim-side `seed_base` so rep k is identifiable on both sides (not the *same* stream — different RNGs — just labeled consistently). `behaviorspace-run-number` and the run seed are recorded into the manifest.

Per-study experiments (metric definitions per baselines §6/§7 and the protocol docs; **TODO-VERIFY the exact NetLogo reporter expressions against the installed model source at Phase-1 setup — model-library variable names differ across NetLogo versions**):

| Study | Experiment | Sweep | Reps/point | `runMetricsEveryStep` | Metrics to record |
|---|---|---|---|---|---|
| **Fire** (EXP-F) | `fire-density-sweep` | `density` coarse 40→80 step 5 (9 pts) + refine 55→65 step 1 (11 pts, 3 overlap) = **17 distinct points** — two `<experiment>` blocks or one enumerated set | 30 | `false` (end-of-run scalars) | `burned_fraction` = burned trees ÷ initial trees (model globals); `percolated` = fire reached the right world edge (boolean reporter — add to a model copy if absent) |
| **epiDEM Basic** (EXP-G) | `epidem-3pt` | 3 transmissibility points (low/med/high per `50-epidemic/51-protocol.md`), other params fixed to the protocol's configuration | 30 | `true` (per-tick series) | per-tick `s_count`, `i_count`, `r_count`; derived post-hoc: final size, peak I, peak time |
| **Evacuation docking** (EXP-D) | `evac-docking` (+`evac-extension` variant) | baseline parameter set (per `34-docking-protocol.md`) | 30–50 | `true` | per-tick remaining occupants / cumulative egress; per-agent egress times if the model exposes them, else derived from the per-tick series; total egress time |

### 6.3 CSV normalization → tidy schema

BehaviorSpace `--table` CSVs (6-line header, one row per run for end-of-run metrics; one row per step when `runMetricsEveryStep`) are parsed by `netlogo.py normalize` into the **same tidy schema the IntelliSim pulls are normalized to** — the single merge point for all docking statistics:

| Column | Type | Meaning |
|---|---|---|
| `run_id` | str | Unique per run: `<tool>-<experiment>-<rep>[-p<param>]` |
| `tool` | str | `intellisim` \| `netlogo` |
| `scenario` | str | `evacuation` \| `wildfire` \| `epidemic` |
| `param` | float | Swept-parameter value; header named per scenario in per-study files — `param_p` (tree density fraction, wildfire), `param_r0` (transmissibility point, epidemic), empty for single-condition evacuation — and renamed to `param` when concatenating across scenarios |
| `rep` | int | Replication index (1-based) |
| `seed` | int | Effective RNG seed (IntelliSim run seed / NetLogo `random-seed` value) |
| `metric` | str | e.g. `burned_fraction`, `percolated`, `s_count`, `i_count`, `r_count`, `final_size`, `peak_i`, `peak_time`, `egress_time`, `remaining_agents`, `cumulative_egress`, `evac_total_time` |
| `step` | int? | Tick for per-step metrics; empty for end-of-run scalars |
| `value` | float | The measurement (booleans as 0/1) |

Written as `results/<exp>/raw/tidy.csv`. Unit note: NetLogo ticks vs IntelliSim steps are aligned in the protocol docs (evacuation: D11 mapping, 1 step = 0.3 s); normalization stores native steps/ticks — unit conversion happens in stats/figures, parameterized per protocol, never baked into raw data.

---

## 7. Stats module (`stats.py`)

Pure functions over tidy DataFrames / arrays; every reported statistic in `REPORT.md` and the article must come from these (no notebook-only math). Methodology source: [`../article/03-baselines-and-benchmarks.md`](../article/03-baselines-and-benchmarks.md) §8; experiment mapping per §§2–7 there.

| Function | Inputs → outputs | Method | Used by |
|---|---|---|---|
| `mean_ci_t(x, level=0.95)` | sample → `(mean, lo, hi)` | Student-t CI | All experiments' point estimates (≥30 reps: EXP-B/C/D/F/G) |
| `mean_ci_bca(x, level=0.95, n_boot=10_000, seed=…)` | sample → `(mean, lo, hi)` | BCa bootstrap (`scipy.stats.bootstrap(method="BCa")`) | n < 30 or skewed samples — EXP-E (5 reps/strategy), skewed egress tails in EXP-C/D |
| `ks_two_sample(x, y)` | two samples → `(D, p)` | `scipy.stats.ks_2samp` (two-sided) | EXP-D egress-time distributions; EXP-F burned-fraction per density point; EXP-G final-size distributions |
| `tost_means(x, y, margin, alpha=0.05, relative=False)` | two samples + margin → `(p_lower, p_upper, equivalent: bool, ci90)` | Two one-sided Welch t-tests of H0: |Δ| ≥ margin at α = 0.05 each; **equivalence iff both reject**. Equivalent CI-inclusion form also returned: 90% CI of Δ (= 1−2α) entirely inside ±margin. `relative=True` interprets margin as a fraction of the baseline mean | EXP-D (±15% of baseline mean, D14); EXP-F/G fractions (±0.05 absolute); EXP-C vs hand-calc band (margin from baselines §3) |
| `logistic_midpoint(param, response, n_boot=2_000)` | sweep points (param, mean response or 0/1 outcomes) → `(p0, k, p0_ci)` | Fit `f(p) = 1/(1+exp(−k(p−p0)))` via `scipy.optimize.curve_fit`; bootstrap CI on p0 | EXP-F percolation-probability and burned-fraction transition curves — per tool, then Δp0 = IntelliSim − NetLogo (headline number) |
| `bh_correct(pvals, alpha=0.05)` | p-values → adjusted p / rejection mask | Benjamini–Hochberg FDR | Within each experiment family (e.g. EXP-F's 17 per-density KS tests; EXP-B multi-test battery) |
| `sir_final_size(r0)` | R₀ → attack rate z | Solve `ln(s∞) = R₀(s∞−1)` for s∞ ∈ (0,1) via `scipy.optimize.brentq` (nontrivial root; guard R₀ ≤ 1 → z = 0); returns `z = 1 − s∞`. Sanity anchors R₀ = 1.5/2.0/3.0 → z ≈ 0.583/0.797/0.941 (verify numerically — baselines §7 ⚠) | EXP-G analytic benchmark (and the F11 reference curve) |
| `expected_llm_calls(strategy, n_agents, n_archetypes, freq, steps)` | → predicted call count | N×F (individual) / A×F (archetype) per decision-due steps: `steps ÷ freq × N or A` (per prior-article Table 2 cost model) | EXP-E predicted-vs-measured (measured from `token_usage.by_purpose[].calls`) |
| *(stretch)* `energy_test_pca(ts_a, ts_b, n_components, n_perm)` | two run×time matrices → p | Energy distance test on PCA components, permutation p; per the [Fachada2025] template | EXP-D/F stretch (D14) — implement only if time allows |

Conventions: report exact p-values, test statistic, n per group, CI level; α = 0.05 pre-registered; every equivalence claim = TOST (KS fail-to-reject alone is never equivalence evidence — baselines §8).

---

## 8. Figures module (`figures.py`)

**The figure inventory (what to draw, numbering, target sections) lives in [`../article/00-article-outline.md`](../article/00-article-outline.md) §4 — this module implements it; do not duplicate the list here.** One function per data figure (`fig_f4_expa_timing(...)`, `fig_f10_wildfire_scurves(...)`, …), each taking tidy CSVs from `results/<exp>/raw/` and writing to `results/<exp>/figures/`.

Article-grade matplotlib conventions (a shared `figures.style()` applies them):

- **Output:** every figure saved as vector **PDF** (submission) + **PNG at 300 dpi** (review/draft), same basename `F<n>-<slug>`.
- **Sizes:** single-column ≈ 90 mm and double-column ≈ 190 mm widths (Elsevier); font sizes legible at print size (≈8–9 pt labels, ≈7–8 pt ticks); fonts embedded in PDFs (`pdf.fonttype: 42`).
- **Palette:** colorblind-safe (Okabe–Ito). Fixed semantic assignments held constant across ALL figures: IntelliSim = one fixed color, NetLogo baseline = another, analytic/hand-calc reference = black dashed; pass-bands as light shaded regions.
- **Labels:** US-English, units in parentheses (`Egress time (s)`, `Tree density p (–)`); no in-figure titles (captions live in the article); legends only when >1 series.
- **Uncertainty:** 95% CI error bars or shaded bands everywhere a mean is plotted; n stated in the caption.
- **Distributions:** ECDF preferred (KS-friendly), violin as the alternative; KS/TOST annotations rendered from `stats.py` outputs, never typed by hand.
- Deterministic rendering: figures regenerate byte-stable from `raw/` + a fixed rng seed for jitter; a top-level `python -m harness.figures --all` rebuilds every figure from disk (Phase-4 requirement).
- Diagram-only figures in the inventory (architecture, levels, 2×2 map) are **not** figures.py's job — they are drawn/redrawn manually (source noted in the outline).

---

## 9. `timings.json` schema — EXP-A Playwright UI sessions

Interactive UI-measurement sessions (Playwright-driven browser automation, per `protocols/30-evacuation/31-generation-protocol.md`) write **one file per generation attempt**: `results/exp-a*/raw/attempt-<attempt_id>/timings.json`. `timings_schema.py` validates files and computes derived durations (consumed by `stats.py`/`figures.py` for F4/T5).

```jsonc
{
  "schema_version": 1,
  "attempt_id": "exp-a-evac-03",            // exp-a-<scenario>-<nn>, unique
  "scenario": "evacuation",                  // evacuation | wildfire | epidemic
  "stages": [                                // append-only, chronological; ts_iso with offset
    {"name": "prompt_sent",     "ts_iso": "2026-07-21T10:00:00+03:00"},
    {"name": "draft_ready",     "ts_iso": "…"},   // first complete model draft visible in editor
    {"name": "valid_save",      "ts_iso": "…"},   // model saves with no readiness-blocking validation errors
    {"name": "sim_generated",   "ts_iso": "…"},   // simulation generated to status ready
    {"name": "smoke_run_done",  "ts_iso": "…"}    // short smoke run finished without engine errors
  ],
  "dialogue_turns": 3,                       // user messages sent in the model chat (initial prompt = 1)
  "tokens": {                                // from the built-in accounting (model + sim token_usage)
    "prompt": 0, "completion": 0, "reasoning": 0, "total": 0
  },
  "cost_usd_estimate": 0.0,                  // tokens × price sheet in the EXP-A protocol; the token counts are primary
  "model_id": "<id>", "sim_id": "<id>",      // traceability
  "screenshots_dir": "screenshots/",         // relative to the attempt folder (D8: screenshots double as figures)
  "outcome": "success",                      // success | invalid_model | gave_up (protocol defines)
  "notes": ""                                // manual edits made, anomalies, deviations
}
```

**Derivation rules** (implemented once in `timings_schema.py`, used everywhere):

- Stage duration = `ts(stage) − ts(previous stage)` in the listed canonical order; stages must be strictly increasing in time (validator error otherwise).
- `total_time = ts(smoke_run_done) − ts(prompt_sent)`; **time-to-model** (the headline metric) `= ts(valid_save) − ts(prompt_sent)`; time-to-runnable `= ts(sim_generated) − ts(prompt_sent)`.
- A failed attempt truncates `stages` at the last reached stage and sets `outcome`; failed attempts count in pass-rate denominators, and their partial durations are reported separately (never mixed into success medians).
- Aggregation over attempts: median + min–max (n = 5 per scenario is too small for CIs; state this in the article per baselines §9).
- `reasoning ⊆ completion` (engine invariant) — validator asserts `total = prompt + completion` and `reasoning ≤ completion`.

---

## 10. Build & verify plan

**Implementation order** (each step usable on its own; TDD where logic is nontrivial — stats functions get unit tests against known values):

1. `pyproject.toml` + venv + `intellisim_client.py` (auth, ops, polling, error envelope).
2. Determinism gate (§5) — needs only client + canonical projection.
3. `ensemble.py` (config, rep loop, manifest, resume) with the U3 **fallback** collector; swap in `export_steps` when U3 lands.
4. `netlogo.py` + Fire experiment XML (+ epiDEM XML).
5. `stats.py` (+ unit tests: `sir_final_size` against the §7 anchors after independent numeric verification; TOST against a hand-computed example; BH against a textbook vector).
6. `figures.py` style + the first two data figures (F10 wildfire S-curves, F6 SFPE egress) as templates; remaining figures added per-experiment in Phases 2–4.
7. `timings_schema.py` validator (needed before EXP-A in Phase 2).

**Phase-1 pilot checklist** (gate to declare "Harness" done in [`../STATUS.md`](../STATUS.md); artifacts under `results/_smoke/`):

| # | Check | Expected artifact(s) in `results/_smoke/` |
|---|---|---|
| 1 | **Client smoke vs live stack:** mint token; `GET /llms` lists provider models; `get_model`, `create_simulation` (prefix `exp-smoke-`), `generate` wait-ready, tiny run (≤50 steps, rules-only, `set_speed 10`), steps pull, `results_summary` | `client-smoke.log`, `smoke-simulation.json`, `smoke-steps.csv` |
| 2 | **Determinism gate:** trivial rules-only sim, same seed twice → PASS | `determinism-gate.json` (hashes + verdict) |
| 3 | **3-rep mini-ensemble:** trivial sim, `n_reps: 3` (duplicate mode — the only mode, D21); resume works (re-run after completion skips finished reps) | `mini-ensemble/raw/manifest.json` + 3 step exports + `tidy.csv` |
| 4 | **NetLogo Fire smoke:** 1 density point × 3 reps headless; CSV parses; normalization produces tidy rows | `netlogo/fire-smoke-table.csv`, `netlogo/tidy.csv`, invocation log |

Exit criteria: all four checks green; manifest schema validated; a dated log line + status flip in `STATUS.md`; any deviations (e.g. U1 outcome forcing `rep_mode` default, U3 late → fallback in use) recorded in [`../DECISIONS.md`](../DECISIONS.md).

**Open TODOs tracked here:** TODO-VERIFY response→`UpdateSimulationRequest` echo mapping (§3.3); TODO-VERIFY multi-run step scoping for `in_place` mode (§4.2); TODO-VERIFY NetLogo reporter expressions per study (§6.2); TODO-VERIFY `sir_final_size` anchors numerically before article use (§7).
