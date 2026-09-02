"""Phase-1 pilot check 1 (harness spec §10): client smoke against the live stack.

Creates the trivial rules-only smoke model + base simulation (exp-smoke- prefix),
runs the base sim once (its one-and-only run, D21), exports steps, pulls the
results summary — and registers everything in results/ARTIFACTS.md (D20).

Usage: python -m harness.smoke_setup
Prints the base sim id (input for the determinism gate + mini-ensemble config).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from harness import artifacts
from harness.intellisim_client import IntelliSimClient

REPO_ROOT = Path(__file__).resolve().parent.parent
SMOKE_DIR = REPO_ROOT / "results" / "_smoke"

SMOKE_MODEL = {
    "name": "exp-smoke-walker",
    "description": "Phase-1 harness pilot: 5 random walkers, rules-only (D20: kept forever)",
    "is_spatial": True,
    "spatial_cell_size": 0,
    "llm_config": {},
    "simulation_config": {"update_mode": "sequential"},
    "agents": [{
        "uid": "walker",
        "name": "Walker",
        "type": "archetype",
        "move_type": "movable",
        "properties": [
            {"uid": "energy", "name": "Energy", "type": "number", "default_value": 100},
        ],
        "states": ["idle"],
        "initialization": {
            "population_count": 5,
            "initial_state": "idle",
            "placement": {"type": "random"},
        },
    }],
    "environment": {
        "uid": "environment",
        "width": 60,
        "height": 60,
        "torus": False,
        "shapes": [],
        "global_properties": [],
    },
    "rules": [{
        "id": "wander",
        "name": "Wander",
        "description": "random-heading walk every step (heading from the run RNG)",
        "priority": 1,
        "applies_to": ["walker"],
        "conditions": [],
        "actions": [{"type": "move", "speed": 1}],
        "enabled": True,
    }],
    "interactions": [],
    "events": [],
    "images": [],
    "widgets": [],
}


def main() -> int:
    SMOKE_DIR.mkdir(parents=True, exist_ok=True)
    log_lines: list[str] = []

    def log(msg: str) -> None:
        print(msg)
        log_lines.append(msg)

    client = IntelliSimClient()

    llms = client.get_llms()
    n_models = sum(len(p.get("models") or []) for p in (llms if isinstance(llms, list) else llms.get("items") or []))
    log(f"GET /llms ok — {n_models} provider models advertised"
        + (" (provider not running: rules-only pilot needs none)" if n_models == 0 else ""))

    created = client.create_model(SMOKE_MODEL)
    model_id = created["id"]
    body = dict(SMOKE_MODEL)
    body["name"] = created.get("name") or SMOKE_MODEL["name"]
    updated = client.update_model(model_id, body)
    log(f"model exp-smoke-walker created + filled: {model_id}"
        f" (validation errors: {len((updated.get('validation') or {}).get('errors') or [])})")
    artifacts.register_model("exp-smoke", "exp-smoke-walker", model_id,
                             "hand-built by harness smoke_setup (rules-only random walkers)",
                             status="active")

    sim = client.create_simulation(model_id, name="exp-smoke-base", steps=40, seed=42424)
    sim_id = sim["id"]
    log(f"simulation exp-smoke-base created: {sim_id} (seed 42424, steps 40)")
    sim = client.wait_until(sim_id, {"ready", "generation_failed"}, timeout_s=120)
    if sim["status"] != "ready":
        log(f"FATAL: generation failed: {sim.get('status_text')}")
        return 1
    log("generation ready (deterministic, no LLM)")
    artifacts.register_simulation("exp-smoke", "exp-smoke-base", sim_id, model_id,
                                  "created from exp-smoke-walker, generation seed 42424",
                                  runs="1 → 42424", status="final")

    client.run(sim_id)
    client.control(sim_id, "set_speed", speed_ms=10)
    sim = client.wait_until(sim_id, {"finished", "stopped", "failed"}, timeout_s=180)
    run = (sim.get("execution_runs") or [{}])[-1]
    log(f"base run: status={sim['status']} steps={sim.get('current_step')} "
        f"termination_reason={run.get('termination_reason')} "
        f"active_ms={run.get('active_duration_ms')}")

    (SMOKE_DIR / "smoke-simulation.json").write_text(json.dumps(sim, indent=2), encoding="utf-8")
    client.export_steps(sim_id, str(SMOKE_DIR / "smoke-steps.csv"), format="csv")
    n_lines = sum(1 for _ in open(SMOKE_DIR / "smoke-steps.csv", encoding="utf-8"))
    log(f"steps export: smoke-steps.csv ({n_lines} lines)")

    summary = client.results_summary(sim_id)
    log(f"results summary ok: {json.dumps(summary)[:200]}")

    (SMOKE_DIR / "client-smoke.log").write_text("\n".join(log_lines) + "\n", encoding="utf-8")
    print(f"\nBASE_SIM_ID={sim_id}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
