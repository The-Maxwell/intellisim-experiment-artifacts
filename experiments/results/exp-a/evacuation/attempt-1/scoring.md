# EXP-A evacuation — attempt 1 — fidelity scoring

**Not scorable.** No model draft ever materialized: all 3 dialogue turns failed at the LLM-envelope parse step (`cannot unmarshal number 1.2/0.1 into ... LLMShapeGeometry ... width.value of type uint64`) before any structural content reached the model. The fidelity checklist (protocol §4) requires an inspectable draft; every item would be vacuously 0.

| # | Element | Score | Note |
|---|---|---|---|
| 1–8 | all | — | no draft (parse failure at every turn) |

- Iterations used: 3 of 6 (initial + 2 identical resends per the UI's "Try sending your message again" hint); stopped early because the failure is systematic (same error class every turn, no error feedback to the LLM → no convergence path).
- Structural validity: 0 drafts; 0 saves attempted; 3/3 turns internal parse errors.
- Classification: **engine-enabler defect** (Level-1 envelope numeric strictness), NOT generation quality — see DECISIONS.md **D24**; fix U6 on core `feature/experiment-enablers`. This attempt is retained as evidence (D20) and excluded from the pre-registered post-fix N=5 battery (attempts 2–6).
