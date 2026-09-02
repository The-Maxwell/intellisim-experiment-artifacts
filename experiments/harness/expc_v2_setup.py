"""EXP-C v2 setup (D50): author `exp-C-v2-room100` — the frozen V2 reference room
(6a5bb24f06d0910a77424b0c, D27) upgraded to the U10 hydraulic parameterization so the
SFPE closed-form criteria (33-sfpe-protocol.md §6, bands UNCHANGED) are re-evaluated
against an engine that implements the hand calc's two mechanisms.

Delta vs the frozen reference (everything else byte-identical):
  - move_towards_exit_door speed 1.0 -> 0.91 cells/step (= 1.213 m/s; aligns the model's
    commanded speed with the hand calc's unimpeded-speed assumption, band 1.19-1.34 m/s).
  - environment.global_properties += the U10 congestion convention keys:
        congestion.speed_density.radius            = 2.0   cells
        congestion.speed_density.onset_density     = 0.086 agents/cell^2  (SFPE 0.54 P/m^2)
        congestion.speed_density.jam_density       = 0.55  agents/cell^2  (SFPE ~3.44 P/m^2)
        congestion.speed_density.min_speed_factor  = 0.5   (no-starvation: 0.5*0.91 > 0.351)
        congestion.flow_limit.exit_door            = 0.351 agents/step (= 1.17 P/s * 0.3 s)

Also creates the ensemble base sim (steps cap 900, matching the original battery).
Never deletes anything (D20). Registers model + base sim + companion chat in ARTIFACTS.
"""
from __future__ import annotations
import copy, json, sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
from harness.intellisim_client import IntelliSimClient  # noqa: E402
from harness import artifacts  # noqa: E402

REFERENCE = "6a5bb24f06d0910a77424b0c"  # exp-evac-V2-reference (frozen, D27)
NAME = "exp-C-v2-room100"
OUT = REPO / "results" / "exp-c-v2" / "setup"

CONGESTION_GLOBALS = [
    ("congestion.speed_density.radius", 2.0, "U10 density kernel radius (cells)"),
    ("congestion.speed_density.onset_density", 0.086, "U10 onset density (agents/cell^2; SFPE 0.54 P/m^2)"),
    ("congestion.speed_density.jam_density", 0.55, "U10 jam density (agents/cell^2; SFPE ~3.44 P/m^2)"),
    ("congestion.speed_density.min_speed_factor", 0.5, "U10 speed-factor floor (anti-deadlock, D30)"),
    ("congestion.flow_limit.exit_door", 0.351, "U10 exit service rate (agents/step; 1.17 P/s x 0.3 s)"),
]


def mutate(mm: dict) -> None:
    mm["name"] = NAME
    mm["description"] = (
        "EXP-C v2 (D50): frozen V2 reference + U10 hydraulic parameterization "
        "(speed-density coupling + exit_door flow limit 0.351/step) + commanded speed 0.91."
    )
    speed_edits = 0
    for r in mm["rules"]:
        for a in r.get("actions", []):
            if a.get("type") == "move_toward" and a.get("target_uid") == "exit_door":
                a["speed"] = 0.91
                speed_edits += 1
    assert speed_edits == 1, f"expected exactly one move_toward exit_door action, got {speed_edits}"
    gp = mm["environment"].setdefault("global_properties", [])
    existing = {p["uid"] for p in gp}
    for uid, val, desc in CONGESTION_GLOBALS:
        assert uid not in existing, uid
        gp.append({
            "uid": uid, "name": uid, "type": "number",
            "description": desc, "default_value": val, "immutable": True,
        })


def main() -> int:
    c = IntelliSimClient()
    dup = c._request("POST", f"/models/{REFERENCE}/duplicate", json={"name": NAME}).json()
    mid = dup.get("id") or (dup.get("model") or {}).get("id")
    full = c.get_model(mid)
    mm = copy.deepcopy(full.get("model", {}))
    mutate(mm)
    c.update_model(mid, mm)

    saved = c.get_model(mid)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "model.json").write_text(json.dumps(saved, indent=1), encoding="utf-8")
    validation = saved.get("validation") or {}
    print("MODEL:", mid, "simulation_ready:", validation.get("simulation_ready"), flush=True)
    artifacts.register_model(
        "EXP-C-v2", NAME, mid,
        f"duplicate-of {REFERENCE} + U10 congestion globals + speed 0.91 (D50)")
    chat_id = saved.get("chat_id")
    if chat_id:
        artifacts.append_row("chat", [artifacts.today(), "EXP-C-v2", f"{NAME} (companion)",
                                      chat_id, f"cloned by model duplicate of {REFERENCE}", "active"])

    sim = c.create_simulation(mid, name="exp-C-v2-base", steps=900, seed=424201,
                              description="EXP-C v2 ensemble base (duplicated per rep, D50)")
    sid = sim.get("id") or (sim.get("simulation") or {}).get("id")
    c.generate_simulation(sid, kind="full", seed=424201)
    status = c.wait_until(sid, {"ready", "generation_failed"}, timeout_s=600)
    print("BASE SIM:", sid, "status:", status, flush=True)
    artifacts.register_simulation("EXP-C-v2", "exp-C-v2-base", sid, NAME,
                                  "ensemble base, full-generated seed 424201 (D50)", runs="0")
    (OUT / "ids.json").write_text(json.dumps({"model_id": mid, "base_sim_id": sid}, indent=1),
                                  encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
