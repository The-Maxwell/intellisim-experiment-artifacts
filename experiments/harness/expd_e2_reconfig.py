"""EXP-D E2 feasibility reconfiguration (DECISIONS D40).

The N=300 archetype-decision prompt packs ~119k tokens/call (full member context) -> ~$3.5 per
full run, incompatible with the $5 cap and impractically slow. Reconfigure (capability demo, not
parity; analogous to the D31 scale-down):
  - E2 model (6a63aa76...): population_count 300 -> 60; decision_frequency 5 -> 10.
  - New rules-only reference at N=60 (duplicate the DOCKED model, ungated SGEM rules, N=60) so
    the "variance up / mean >= rules-only" comparison is apples-to-apples at the reduced scale.
"""
from __future__ import annotations
import copy, json, sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
from harness.intellisim_client import IntelliSimClient  # noqa: E402
from harness import artifacts  # noqa: E402

E2_MODEL = "6a63aa764ccaa6983ac98337"
DOCKED = "6a5fb7898318dd0f491888b8"
N = 60
OUT = REPO / "results" / "exp-d" / "extension" / "e2"


def main() -> int:
    c = IntelliSimClient()
    # 1) reconfigure E2 model: N=60, F=10
    mm = copy.deepcopy(c.get_model(E2_MODEL).get("model", {}))
    mm["agents"][0]["initialization"]["population_count"] = N
    mm["simulation_config"]["llm_simulation_execution_config"]["default_strategy"]["decision_frequency"] = 10
    c.update_model(E2_MODEL, mm)
    saved = c.get_model(E2_MODEL).get("model", {})
    (OUT / "model.json").write_text(json.dumps(saved, indent=1), encoding="utf-8")
    print("E2 reconfigured: N=%d F=%d ready=%s" % (
        saved["agents"][0]["initialization"]["population_count"],
        saved["simulation_config"]["llm_simulation_execution_config"]["default_strategy"]["decision_frequency"],
        (c.get_model(E2_MODEL).get("validation") or {}).get("simulation_ready")), flush=True)

    # 2) rules-only N=60 reference (duplicate docked, set N=60)
    dup = c._request("POST", f"/models/{DOCKED}/duplicate", json={"name": "exp-D-E2-ref-rules-n60"}).json()
    rid = dup.get("id") or (dup.get("model") or {}).get("id")
    rm = copy.deepcopy(c.get_model(rid).get("model", {}))
    rm["name"] = "exp-D-E2-ref-rules-n60"
    rm["agents"][0]["initialization"]["population_count"] = N
    c.update_model(rid, rm)
    artifacts.register_model("EXP-D", "exp-D-E2-ref-rules-n60", rid,
                             "rules-only N=60 reference for the E2 comparison (D40)", "active")
    (OUT / "ref-model-id.json").write_text(json.dumps({"exp-D-E2-ref-rules-n60": rid}, indent=1), encoding="utf-8")
    print("REF rules-only N=60 model:", rid,
          "ready=", (c.get_model(rid).get("validation") or {}).get("simulation_ready"), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
