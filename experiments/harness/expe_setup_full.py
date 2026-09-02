"""EXP-E archetype_full model (35-strategy-study-protocol §2, Optional exploratory): the frozen
V2 rules (move_toward exit + exit-removal, kept as the LLM-failure fallback) + person type=archetype
+ default_strategy type=full. Full control needs simulation_execution -> target gpt-4o.
Predicted logical consultations = 1 x D(T) (same as archetype_decision) but heavier completions."""
from __future__ import annotations
import copy, json, sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
from harness.intellisim_client import IntelliSimClient  # noqa: E402
from harness import artifacts  # noqa: E402
import harness.expe_setup as E  # noqa: E402

OUT = REPO / "results" / "exp-e" / "reference-model"
FULL_TARGET = {"provider_uid": "openai", "model_uid": "gpt-4o"}  # needs simulation_execution


def build(c: IntelliSimClient) -> str:
    name = "exp-E-archetype_full"
    dup = c._request("POST", f"/models/{E.FROZEN_V2}/duplicate", json={"name": name}).json()
    mid = dup.get("id") or (dup.get("model") or {}).get("id")
    mm = copy.deepcopy(c.get_model(mid).get("model", {}))
    mm["name"] = name
    mm["agents"][0]["type"] = "archetype"   # keep uid 'person', frozen rules unchanged
    cfg = mm["simulation_config"]["llm_simulation_execution_config"]
    cfg["target"] = dict(FULL_TARGET)
    cfg["default_strategy"] = {"type": "full", "decision_frequency": 5, "archetype_mode": "distribution"}
    c.update_model(mid, mm)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "exp-E-archetype_full.json").write_text(json.dumps(c.get_model(mid).get("model", {}), indent=1), encoding="utf-8")
    artifacts.register_model("EXP-E", name, mid, "archetype_full (frozen V2 rules + type=archetype + strategy full, gpt-4o)", "active")
    ids = json.loads((OUT / "model-ids.json").read_text(encoding="utf-8"))
    ids["exp-E-archetype_full"] = mid
    (OUT / "model-ids.json").write_text(json.dumps(ids, indent=1), encoding="utf-8")
    print(f"exp-E-archetype_full: {mid}", flush=True)
    return mid


if __name__ == "__main__":
    build(IntelliSimClient())
