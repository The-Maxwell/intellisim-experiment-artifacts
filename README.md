# IntelliSim — Experiment Artifacts

Public companion archive for the article **"An LLM-Driven Metasystem for Agent-Based Modeling:
Architecture, Execution Strategies, and Experimental Validation on Emergency Scenarios"**
(Pryshchepa V., Zadorozhnii A. — Springer LNNS, MODS 2026; DOI to appear).

IntelliSim is a meta-system that turns natural-language descriptions into runnable agent-based
models and executes them with a configurable depth of LLM involvement — from pure rule-based
simulation to full LLM control of every agent. This repository contains the complete source code
of the system at the exact versions used in the article, plus the experiment protocols, the
measurement harness, exported model definitions, and the results behind every reported number.

## Contents

| Folder | Version | Tech | Purpose |
|---|---|---|---|
| `intellisim.core/` | 0.1.2 | Go 1.26, Echo v5, MongoDB, gRPC | Core backend: REST/SSE/WebSocket API, simulation engine (6 LLM execution strategies), rule engine, model generation, LLM bridge, results analysis |
| `intellisim.front/` | 0.1.2 | Vue 3, TypeScript, PrimeVue, PixiJS | Web UI: chat-based model creation, model editor, live simulation canvas, widget dashboard, analysis view |
| `intellisim.llm.provider.go.sdk/` | 0.1.1 | Go, gRPC, Protobuf | Public SDK for LLM providers; owns the `llmbridge.v1` proto contract |
| `intellisim.openai.llm.provider/` | 0.1.1 | Go | OpenAI adapter microservice (gRPC client of the core) |
| `intellisim.auth.mock/` | — | Node.js | Dev-only OIDC provider (auto-approving; issues real JWTs) |
| `experiments/` | — | — | Article experiments: protocols, harness, exported models, results — see [`experiments/EXPERIMENTS.md`](experiments/EXPERIMENTS.md) |

Architecture in one paragraph: the frontend talks to the core over REST + SSE + WebSocket
(port 8080). The core persists to MongoDB and exposes a gRPC bridge (port 50051) that LLM
provider processes connect to; the OpenAI provider translates bridge invocations into OpenAI
API calls. Authentication is OIDC: in development the mock server (port 9090) issues tokens.
The frontend dev server runs on port 3000.

## Prerequisites

Install and verify these yourself before launching:

- **Go 1.26+**
- **Node.js 20.19+ or 22.12+** (with npm; required by Vite 7)
- **MongoDB 5.0+** running locally (the core creates time-series collections, which require 5.0+)
- **An OpenAI API key** (the article's experiments used gpt-4.1, gpt-4.1-mini and gpt-4o)

To reproduce the experiments you additionally need Python 3.10+ (requests, PyYAML, pandas,
numpy, scipy, matplotlib — see `experiments/harness/pyproject.toml`) and NetLogo 7.0.0 for the
baselines.

## Running IntelliSim locally

Keep the five folders as siblings — the Go modules reference the SDK by relative path
(`replace ... => ../intellisim.llm.provider.go.sdk`). All services read configuration from the
**process environment**; they do not load `.env` files themselves. Start each service in its own
terminal, in this order:

**1. MongoDB** — ensure it listens on `localhost:27017`.

**2. Auth mock** (port 9090):

```sh
cd intellisim.auth.mock
npm install
npm start
```

**3. Core backend** (HTTP 8080, gRPC 50051). `intellisim.core/.env-list` lists the commonly
tuned variables; everything else has sensible defaults in the module config structs. The three
below are the required minimum.

PowerShell:

```powershell
cd intellisim.core
$env:MONGO_HOST="localhost:27017"; $env:MONGO_DATABASE="intellisim"; $env:AUTH_SERVER="http://localhost:9090"
go run ./cmd/intelli-sim
```

bash:

```sh
cd intellisim.core
export MONGO_HOST=localhost:27017 MONGO_DATABASE=intellisim AUTH_SERVER=http://localhost:9090
go run ./cmd/intelli-sim
```

**4. OpenAI provider** (connects to the core's gRPC port). Variable reference:
`intellisim.openai.llm.provider/.env.example`.

PowerShell:

```powershell
cd intellisim.openai.llm.provider
$env:OPENAI_API_KEY="<your key>"
go run ./cmd/openai-provider
```

bash:

```sh
cd intellisim.openai.llm.provider
export OPENAI_API_KEY=<your key>
go run ./cmd/openai-provider
```

**5. Frontend** (port 3000):

```sh
cd intellisim.front
npm install
npm run dev
```

Open http://localhost:3000 — login is auto-approved as the `dev-user` persona
(see `intellisim.auth.mock/README.md` for the admin persona and scripted tokens).

## Experiments

`experiments/` contains everything behind the article's empirical sections: pre-registered
protocols, the Python measurement harness with per-battery YAML configs, NetLogo baseline
experiment definitions, exported IntelliSim model definitions (JSON), per-experiment reports,
aggregated statistics, figures, and raw per-replication exports. Start at
[`experiments/EXPERIMENTS.md`](experiments/EXPERIMENTS.md).

## License

Copyright (c) 2026 Vladyslav Pryshchepa.

Licensed under the [PolyForm Noncommercial License 1.0.0](LICENSE) — free to use, modify and
share for **noncommercial purposes** such as scientific research, academic study and teaching.

**Commercial use requires a separate license.** Contact vlad.prishhepa@gmail.com.

A small number of third-party files (archived NetLogo Models Library baselines, DejaVu fonts)
remain under their own licenses — see [`THIRD-PARTY-NOTICES.md`](THIRD-PARTY-NOTICES.md).

## Citation

If you use this software or data, please cite the article above — see [`CITATION.cff`](CITATION.cff).
