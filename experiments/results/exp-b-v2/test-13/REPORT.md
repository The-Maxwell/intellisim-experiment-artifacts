# EXP-B v2 Test 13 (stretch) — congestion before a "stair" — REPORT

Protocol: `32-rimea-protocol.md` §6 (qualitative; criteria UNCHANGED, D50). Date: 2026-08-03.
Engine: core `55a7a6b` (U10, clean). Model `exp-B13-v2-stair` = committed as-run snapshot +
U10 speed-density globals. 10 reps, gen seeds 1301–1310. Metrics: `metrics.json`
(`harness/expb_stats.py t13`; zone rects fixed as documented constants — door 6×7 upstream of
x=26, stair foot 6×5 at x 39–44; the growth check is "stair-foot peak comes after the
door-queue peak and above its level at that moment", the protocol's grows-during-inflow made
precise — fixed-fraction sampling of the max_steps-capped window misses the drain phase).

## Results

- **Two queues in every rep:** door-queue peak 39–45; stair-foot peak 26–28.
- **Stair-foot queue grows while inflow continues in 10/10 reps** (e.g. 2 → 27 between the
  door-queue peak and the stair-foot peak), then drains — the expected growth-then-drain
  signature, strengthened vs v1 (peaks 24–28 there).
- Drainage: 147/150 per rep with the usual 3 wedged stragglers (same collision-geometry class
  as v1 and as T12); all runs end `max_steps` by design.

## Verdict

**PASS (qualitative, as pre-registered):** both queues form; the stair-foot queue grows over
time while inflow continues.
