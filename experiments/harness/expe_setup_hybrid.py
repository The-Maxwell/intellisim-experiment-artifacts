"""EXP-E hybrid model (35-strategy-study-protocol §2, Stretch): 10 individual "leaders"
(type=agent) + 90 archetype "members" (type=archetype), default_strategy type=hybrid, each
agent-def carrying its own decision strategy (verified: hybrid = per-agent strategy overrides).
Predicted logical consultations = 10 x D(T) + 1 x D(T) = 11 x D(T)."""
from __future__ import annotations
import copy, json, sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
from harness.intellisim_client import IntelliSimClient  # noqa: E402
from harness import artifacts  # noqa: E402
import harness.expe_setup as E  # noqa: E402

OUT = REPO / "results" / "exp-e" / "reference-model"


def build(c: IntelliSimClient) -> str:
    name = "exp-E-hybrid"
    dup = c._request("POST", f"/models/{E.FROZEN_V2}/duplicate", json={"name": name}).json()
    mid = dup.get("id") or (dup.get("model") or {}).get("id")
    mm = copy.deepcopy(c.get_model(mid).get("model", {}))
    mm["name"] = name
    cfg = mm["simulation_config"]["llm_simulation_execution_config"]
    cfg["target"] = dict(E.TARGET)
    cfg["default_strategy"] = {"type": "hybrid"}
    dec = {"type": "decision", "decision_frequency": 5, "use_for_decisions": True}
    leader = copy.deepcopy(mm["agents"][0]); member = copy.deepcopy(mm["agents"][0])
    leader["type"] = "agent"; leader["uid"] = "leader"; leader["name"] = "Leader"
    leader["initialization"]["population_count"] = 10
    leader["llm_config"] = {"target": dict(E.TARGET), "strategy": dict(dec)}
    member["type"] = "archetype"; member["uid"] = "member"; member["name"] = "Member"
    member["initialization"]["population_count"] = 90
    member["llm_config"] = {"target": dict(E.TARGET),
                            "strategy": {**dec, "archetype_mode": "distribution"}}
    mm["agents"] = [leader, member]
    uids = ["leader", "member"]
    mm["rules"] = E.decision_rules(uids) + [E.exit_rule(uids)]
    for tk in (mm.get("simulation_config", {}), mm):
        t = tk.get("termination") if isinstance(tk, dict) else None
        if t and t.get("target_uid") == "person":
            t["target_uid"] = ""; t.pop("target_uids", None)
    for w in mm.get("widgets", []):
        for src in [w.get("source")] + [s.get("source") for s in w.get("series", []) if isinstance(s, dict)]:
            if isinstance(src, dict) and src.get("agent_uids") == ["person"]:
                src["agent_uids"] = uids
    c.update_model(mid, mm)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "exp-E-hybrid.json").write_text(json.dumps(c.get_model(mid).get("model", {}), indent=1), encoding="utf-8")
    artifacts.register_model("EXP-E", name, mid, "hybrid: 10 individual leaders + 90 archetype members", "active")
    ids = json.loads((OUT / "model-ids.json").read_text(encoding="utf-8"))
    ids["exp-E-hybrid"] = mid
    (OUT / "model-ids.json").write_text(json.dumps(ids, indent=1), encoding="utf-8")
    print(f"exp-E-hybrid: {mid}", flush=True)
    return mid


if __name__ == "__main__":
    build(IntelliSimClient())
