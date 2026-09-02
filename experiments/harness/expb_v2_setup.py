"""EXP-B v2 setup (D50): rebuild the nine scored RiMEA variant models from their
COMMITTED as-run snapshots (drift-proof vs the live DB) with the U10 speed-density
globals added (same SFPE parameterization as EXP-C v2; NO flow limits — RiMEA
prescribes none) and the U5 collision defaults pinned explicitly, then create the
ensemble base sims. Test-7 geometry v1 is not re-run (superseded, unscored).

Step-cap deltas vs the originals (setup changes, logged in DECISIONS):
  T5 450 -> 600, T10 300 -> 600 — under speed-density coupling crowded-phase egress
  lengthens and the original caps left too little headroom; caps are not criteria.
"""
from __future__ import annotations
import json, sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
from harness.intellisim_client import IntelliSimClient  # noqa: E402
from harness import artifacts  # noqa: E402

OUT = REPO / "results" / "exp-b-v2" / "setup"

SD_GLOBALS = [
    ("congestion.speed_density.radius", 2.0, "U10 density kernel radius (cells)"),
    ("congestion.speed_density.onset_density", 0.086, "U10 onset density (agents/cell^2; SFPE 0.54 P/m^2)"),
    ("congestion.speed_density.jam_density", 0.55, "U10 jam density (agents/cell^2; SFPE ~3.44 P/m^2)"),
    ("congestion.speed_density.min_speed_factor", 0.5, "U10 speed-factor floor (anti-deadlock, D30)"),
]

# key, snapshot path (relative to results/exp-b), v2 name, base-sim steps cap
TESTS = [
    ("t1", "test-1/raw/raw/model-snapshot.json", "exp-B1-v2-corridor", 300),
    ("t5", "test-5/raw/model-snapshot.json", "exp-B5-v2-reaction-room", 600),
    ("t6", "test-6/raw/model-snapshot.json", "exp-B6-v2-corner", 300),
    ("t7b", "test-7b/raw/model-snapshot.json", "exp-B7-v2-speeds", 300),
    ("t10", "test-10/raw/model-snapshot.json", "exp-B10-v2-exits", 600),
    ("t4", "test-4/N50/raw/model-snapshot.json", "exp-B4-v2-flow", None),  # 3 base sims below
    ("t12", "test-12/raw/model-snapshot.json", "exp-B12-v2-bottleneck", 600),
    ("t13", "test-13/raw/model-snapshot.json", "exp-B13-v2-stair", 900),
]
T4_BATTERIES = [(50, 400), (150, 600), (300, 900)]  # (population, steps cap)


def load_model(rel: str) -> dict:
    d = json.load(open(REPO / "results" / "exp-b" / rel, encoding="utf-8"))
    return d.get("model", d)


def mutate(mm: dict, name: str) -> None:
    mm["name"] = name
    mm["description"] = ((mm.get("description") or "").strip() + " | EXP-B v2 (D50): "
                         "U10 speed-density globals (SFPE parameterization), collision defaults pinned.").strip(" |")
    env = mm["environment"]
    gp = env.setdefault("global_properties", [])
    existing = {p["uid"] for p in gp}
    for uid, val, desc in SD_GLOBALS:
        assert uid not in existing, uid
        gp.append({"uid": uid, "name": uid, "type": "number",
                   "description": desc, "default_value": val, "immutable": True})
    if env.get("collision_mode") == "block" and not env.get("collision_config"):
        env["collision_config"] = {"max_iterations": 4}  # engine defaults, pinned (revert)


def make_base(c: IntelliSimClient, mid: str, name: str, steps: int, seed: int) -> str:
    sim = c.create_simulation(mid, name=name, steps=steps, seed=seed,
                              description=f"EXP-B v2 ensemble base ({name}, D50)")
    sid = sim.get("id") or (sim.get("simulation") or {}).get("id")
    c.wait_until(sid, {"ready", "generation_failed"}, timeout_s=600)
    st = c.get_simulation(sid)
    st = st.get("simulation", st)
    assert st.get("status") == "ready", (sid, st.get("status"))
    artifacts.register_simulation("EXP-B-v2", name, sid, mid,
                                  f"ensemble base, created+auto-generated seed {seed} (D50)", runs="0")
    return sid


def main() -> int:
    c = IntelliSimClient()
    OUT.mkdir(parents=True, exist_ok=True)
    ids: dict[str, dict] = {}
    # t1's shell was already created by the first (aborted) run — reuse it (D20).
    pre_created = {"t1": "6a70f389b89eb8c667f87881"}
    for key, rel, name, steps in TESTS:
        mm = load_model(rel)
        mutate(mm, name)
        mid = pre_created.get(key)
        if not mid:
            created = c.create_model(mm)
            mid = created.get("id") or (created.get("model") or {}).get("id")
        # POST /models creates the shell; the content lands via PUT (wrapped body).
        c.update_model(mid, mm)
        saved = c.get_model(mid)
        ready = (saved.get("validation") or {}).get("simulation_ready")
        print(f"{key}: model {mid} ({name}) simulation_ready={ready}", flush=True)
        assert ready, (key, mid)
        artifacts.register_model("EXP-B-v2", name, mid,
                                 f"recreated from committed as-run snapshot results/exp-b/{rel} + U10 globals (D50)")
        (OUT / f"model-{key}.json").write_text(json.dumps(saved, indent=1), encoding="utf-8")
        entry: dict = {"model_id": mid}
        if key == "t4":
            for pop, cap in T4_BATTERIES:
                mm2 = json.loads(json.dumps(c.get_model(mid).get("model", {})))
                assert mm2["agents"][0]["uid"] == "person" or mm2["agents"], "unexpected t4 agents"
                mm2["agents"][0]["initialization"]["population_count"] = pop
                c.update_model(mid, mm2)
                entry[f"base_sim_id_N{pop}"] = make_base(c, mid, f"exp-B4-v2-base-N{pop}", cap, 424210 + pop)
                print(f"  t4 N{pop}: base {entry[f'base_sim_id_N{pop}']}", flush=True)
        else:
            entry["base_sim_id"] = make_base(c, mid, f"{name}-base", steps, 424200)
            print(f"  base {entry['base_sim_id']}", flush=True)
        ids[key] = entry
    (OUT / "ids.json").write_text(json.dumps(ids, indent=1), encoding="utf-8")
    print(json.dumps(ids, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
