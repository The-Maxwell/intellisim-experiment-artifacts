"""EXP-E setup (35-strategy-study-protocol §1): author the LLM-decision model variants
from the frozen V2 reference, snapshot + register them.

Variants (strategy type is only none|full|decision|hybrid; individual-vs-archetype is the
agent's `type` field — verified in core selectStrategy):
  exp-E-decision      person type=archetype, pop 100   -> archetype_decision A=1
  exp-E-individual    person type=agent,     pop 100   -> individual_decision
  exp-E-A2            person_a/person_b type=archetype, 50 each -> archetype_decision A=2

Decision menu is DERIVED from the `decision`-condition values on enabled rules. Label->action:
  proceed_to_exit      -> move_toward exit_door speed 1.0
  follow_crowd         -> move_toward (nearest neighbour) speed 1.0   (empty target_uid)
  wait_briefly         -> set has_exited=false (no-op hold)
  seek_alternate_route -> set has_exited=false (no-op; single-exit room, per protocol)
plus the frozen exit_when_at_door removal rule. move_towards_exit_door is removed (LLM drives movement).
"""
from __future__ import annotations
import copy, json, sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
from harness.intellisim_client import IntelliSimClient  # noqa: E402
from harness import artifacts  # noqa: E402

FROZEN_V2 = "6a5bb24f06d0910a77424b0c"
TARGET = {"provider_uid": "openai", "model_uid": "gpt-4.1-mini"}
OUT = REPO / "results" / "exp-e" / "reference-model"

DECISION_STRATEGY = {
    "type": "decision", "decision_frequency": 5,
    "use_for_decisions": True, "archetype_mode": "distribution",
}


def decision_rules(applies_to: list[str]) -> list[dict]:
    def dcond(label): return [{"type": "decision", "operator": "eq", "value": label}]
    hold = [{"type": "set_property", "property_uid": "has_exited", "value": False}]
    return [
        {"id": "decide_proceed_to_exit", "name": "Proceed to exit", "priority": 1,
         "applies_to": applies_to, "conditions": dcond("proceed_to_exit"),
         "actions": [{"type": "move_toward", "target_uid": "exit_door", "speed": 1.0}],
         "enabled": True, "execute_once": False, "cooldown_steps": 0},
        {"id": "decide_follow_crowd", "name": "Follow crowd", "priority": 1,
         "applies_to": applies_to, "conditions": dcond("follow_crowd"),
         "actions": [{"type": "move_toward", "target_uid": "", "speed": 1.0}],
         "enabled": True, "execute_once": False, "cooldown_steps": 0},
        {"id": "decide_wait_briefly", "name": "Wait briefly", "priority": 1,
         "applies_to": applies_to, "conditions": dcond("wait_briefly"),
         "actions": hold, "enabled": True, "execute_once": False, "cooldown_steps": 0},
        {"id": "decide_seek_alternate_route", "name": "Seek alternate route", "priority": 1,
         "applies_to": applies_to, "conditions": dcond("seek_alternate_route"),
         "actions": hold, "enabled": True, "execute_once": False, "cooldown_steps": 0},
    ]


def exit_rule(applies_to: list[str]) -> dict:
    return {"id": "exit_when_at_door", "name": "Exit when at the exit door", "priority": 2,
            "applies_to": applies_to,
            "conditions": [{"type": "position", "operator": "in", "target_uid": "exit_door"},
                           {"type": "property", "property_uid": "has_exited", "operator": "eq", "value": False}],
            "actions": [{"type": "set_property", "property_uid": "has_exited", "value": True},
                        {"type": "modify_property", "property_uid": "evacuated_count",
                         "modifier": "increment", "target_uid": "environment"},
                        {"type": "remove_agent"}],
            "enabled": True, "execute_once": False, "cooldown_steps": 0}


def set_exec(mm: dict) -> None:
    cfg = mm["simulation_config"]["llm_simulation_execution_config"]
    cfg["target"] = dict(TARGET)
    cfg["default_strategy"] = dict(DECISION_STRATEGY)


def build_variant(c: IntelliSimClient, name: str, mutate) -> str:
    dup = c._request("POST", f"/models/{FROZEN_V2}/duplicate", json={"name": name}).json()
    mid = dup.get("id") or (dup.get("model") or {}).get("id")
    mm = copy.deepcopy(c.get_model(mid).get("model", {}))
    mm["name"] = name
    set_exec(mm)
    mutate(mm)
    c.update_model(mid, mm)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{name}.json").write_text(json.dumps(c.get_model(mid).get("model", {}), indent=1), encoding="utf-8")
    artifacts.register_model("EXP-E", name, mid, "LLM-decision variant of frozen V2", "active")
    print(f"{name}: {mid}", flush=True)
    return mid


def mut_archetype(mm):
    a = mm["agents"][0]
    a["type"] = "archetype"
    a["uid"] = "person"
    mm["rules"] = decision_rules(["person"]) + [exit_rule(["person"])]


def mut_individual(mm):
    a = mm["agents"][0]
    a["type"] = "agent"
    a["uid"] = "person"
    mm["rules"] = decision_rules(["person"]) + [exit_rule(["person"])]


def mut_a2(mm):
    base = copy.deepcopy(mm["agents"][0])
    a, b = copy.deepcopy(base), copy.deepcopy(base)
    for ag, uid, nm in ((a, "person_a", "Person A"), (b, "person_b", "Person B")):
        ag["type"] = "archetype"
        ag["uid"] = uid
        ag["name"] = nm
        ag["initialization"]["population_count"] = 50
    mm["agents"] = [a, b]
    uids = ["person_a", "person_b"]
    mm["rules"] = decision_rules(uids) + [exit_rule(uids)]
    # re-point person references: termination (empty target = all archetypes) + widgets
    for term_key in (mm.get("simulation_config", {}), mm):
        t = term_key.get("termination") if isinstance(term_key, dict) else None
        if t and t.get("target_uid") == "person":
            t["target_uid"] = ""
            t.pop("target_uids", None)
    for w in mm.get("widgets", []):
        for src in [w.get("source")] + [s.get("source") for s in w.get("series", []) if isinstance(s, dict)]:
            if isinstance(src, dict) and src.get("agent_uids") == ["person"]:
                src["agent_uids"] = uids


def main() -> int:
    c = IntelliSimClient()
    ids = {
        "exp-E-decision": build_variant(c, "exp-E-decision", mut_archetype),
        "exp-E-individual": build_variant(c, "exp-E-individual", mut_individual),
        "exp-E-A2": build_variant(c, "exp-E-A2", mut_a2),
    }
    (OUT / "model-ids.json").write_text(json.dumps(ids, indent=1), encoding="utf-8")
    print("MODEL IDS:", json.dumps(ids), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
