# EXP-A evacuation — attempt 2 — fidelity scoring

**Not scorable.** Turn 1 failed at the LLM-envelope parse step (`cannot unmarshal string into
... LLMShapeGeometry ... fill of type bool`); no draft materialized. Attempt stopped after one
turn under the D24 fix-and-rerun rule: the failure is the same defect class as attempt 1
(envelope type strictness — this time a string into a bool flag, which U6's numeric tolerance
did not cover), fixed as U6b (core `a62d30d`). Retained as evidence (D20), excluded from the
pre-registered post-fix N=5 battery (attempts 3–7).

- Iterations used: 1 (initial prompt only).
- Structural validity: 0 drafts; 1/1 turns internal parse error.
- Chat transcript: `chat-messages-raw.json`; failure screenshot in `screenshots/` (screenshots are not included in the public archive).
