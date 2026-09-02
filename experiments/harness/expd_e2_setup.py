"""EXP-D E2 setup (34-docking-protocol §4 E2): author the archetype_decision LLM extension
of the docked BNE-corridor model (`exp-D-bne-corridor`, 6a5fb7898318dd0f491888b8).

Delta vs the docked rules-only model (everything else unchanged):
  - pedestrian agent type=agent -> archetype (archetype scope; ArchetypeMode=distribution).
  - The 10 SGEM tiered movement rules (move_approach_* / move_corridor_*) are GATED on
    decision == proceed_to_exit (a `decision` condition appended to each rule's conditions),
    so the docked speed-density routing runs ONLY when the LLM chooses to proceed.
  - Add the EXP-E DecisionMenu label->action rules (strategy-study §3 mapping):
        proceed_to_exit      -> (the gated SGEM 2-stage routing above)
        follow_crowd         -> move_toward nearest neighbour (empty target_uid), speed 1.0
        wait_briefly         -> hold (set_property color=default; no movement)
        seek_alternate_route -> hold (single central corridor => no true alternate route, so a
                                no-op hold, matching EXP-E's documented single-exit rationale)
  - Removal rules (remove_on_exit / remove adjacent) and termination stay ungated/unchanged.
  - exec config: model-level target gpt-4.1-mini + default_strategy decision/freq 5/distribution
    (D38: run WITHOUT a per-run override; the model-level target validates via the
    strategy-derived simulation_decisions capability).

The decision menu is DERIVED from the `decision`-condition values on enabled rules -> all four
labels present. Base model = the docked model, unchanged except this delta (protocol §4).
"""
from __future__ import annotations
import copy, json, sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
from harness.intellisim_client import IntelliSimClient  # noqa: E402
from harness import artifacts  # noqa: E402

DOCKED = "6a5fb7898318dd0f491888b8"          # exp-D-bne-corridor (docked rules-only)
NAME = "exp-D-E2-decision"
TARGET = {"provider_uid": "openai", "model_uid": "gpt-4.1-mini"}
OUT = REPO / "results" / "exp-d" / "extension" / "e2"
DECISION_STRATEGY = {
    "type": "decision", "decision_frequency": 5,
    "use_for_decisions": True, "archetype_mode": "distribution",
}


def dcond(label):
    return {"type": "decision", "operator": "eq", "value": label}


def menu_rules(applies_to):
    hold = [{"type": "set_property", "property_uid": "color", "value": "#8B5CF6"}]
    return [
        {"id": "decide_follow_crowd", "name": "Follow crowd", "priority": 5,
         "applies_to": applies_to, "conditions": [dcond("follow_crowd")],
         "actions": [{"type": "move_toward", "target_uid": "", "speed": 1.0}],
         "enabled": True, "execute_once": False, "cooldown_steps": 0},
        {"id": "decide_wait_briefly", "name": "Wait briefly", "priority": 5,
         "applies_to": applies_to, "conditions": [dcond("wait_briefly")],
         "actions": hold, "enabled": True, "execute_once": False, "cooldown_steps": 0},
        {"id": "decide_seek_alternate_route", "name": "Seek alternate route", "priority": 5,
         "applies_to": applies_to, "conditions": [dcond("seek_alternate_route")],
         "actions": copy.deepcopy(hold), "enabled": True, "execute_once": False, "cooldown_steps": 0},
    ]


def mutate(mm):
    a = mm["agents"][0]
    assert a["uid"] == "pedestrian", a["uid"]
    a["type"] = "archetype"
    # gate the SGEM movement rules on proceed_to_exit
    gated = 0
    for r in mm["rules"]:
        if any(act.get("type") == "move_toward" for act in r.get("actions", [])):
            r.setdefault("conditions", []).append(dcond("proceed_to_exit"))
            gated += 1
    assert gated == 10, gated
    mm["rules"] += menu_rules(["pedestrian"])
    cfg = mm["simulation_config"]["llm_simulation_execution_config"]
    cfg["target"] = dict(TARGET)
    cfg["default_strategy"] = dict(DECISION_STRATEGY)


def main() -> int:
    c = IntelliSimClient()
    dup = c._request("POST", f"/models/{DOCKED}/duplicate", json={"name": NAME}).json()
    mid = dup.get("id") or (dup.get("model") or {}).get("id")
    mm = copy.deepcopy(c.get_model(mid).get("model", {}))
    mm["name"] = NAME
    mutate(mm)
    c.update_model(mid, mm)
    OUT.mkdir(parents=True, exist_ok=True)
    saved = c.get_model(mid).get("model", {})
    (OUT / "model.json").write_text(json.dumps(saved, indent=1), encoding="utf-8")
    artifacts.register_model("EXP-D", NAME, mid,
                             "E2 archetype_decision LLM extension of the docked BNE-corridor model", "active")
    print("E2 MODEL:", mid, "simulation_ready:",
          (c.get_model(mid).get("validation") or {}).get("simulation_ready"), flush=True)
    (OUT / "model-id.json").write_text(json.dumps({"exp-D-E2-decision": mid}, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
