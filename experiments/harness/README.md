# Harness — quick reference

Spec: `20-harness-spec.md` (authoritative). Python 3.10+; deps: requests, PyYAML,
pandas, numpy, scipy, matplotlib (+pytest for the stats tests). The system
Python on this machine has all of them — no venv required (pins documented in
`pyproject.toml`).

Run everything **from the repo root** (`intellisim.experiments/`):

```powershell
# stats unit tests
python -m pytest harness/tests/test_stats.py -q

# determinism gate (pilot check 2; needs stack: mongod + core + auth-mock)
python -m harness.ensemble --determinism-check --sim <base_sim_id> [--seed S]

# ensemble battery
python -m harness.ensemble configs/<exp>.yaml

# NetLogo Fire smoke (pilot check 4; NETLOGO_HOME overrides C:\Program Files\NetLogo)
python -m harness.netlogo --smoke

# validate EXP-A timings files
python -m harness.timings_schema results/exp-a/raw/attempt-*/timings.json
```

Stack (RUNBOOK §1): mongod; core from `intellisim.core` on branch
`feature/experiment-enablers` (`.env` is PowerShell-format — load with
`Invoke-Expression (Get-Content .env -Raw)`); auth-mock (`npm start`, port 9090).
Rules-only work needs NO OpenAI provider.

D20: the harness never deletes metasystem entities and registers everything it
creates in `results/ARTIFACTS.md` (automatic; `harness/artifacts.py`).
