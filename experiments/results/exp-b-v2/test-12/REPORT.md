# EXP-B v2 Test 12 (stretch) — bottleneck congestion localization — REPORT

Protocol: `32-rimea-protocol.md` §6 (qualitative; criteria UNCHANGED, D50). Date: 2026-08-03.
Engine: core `55a7a6b` (U10, clean). Model `exp-B12-v2-bottleneck` = committed as-run snapshot
+ U10 speed-density globals. 10 reps, gen seeds 1201–1210. Metrics: `metrics.json`
(`harness/expb_stats.py t12`; zone rects documented in the file — the original zones were
ad hoc and unrecorded, so v2 fixes them as constants: 6×7 cells upstream of each door).

## Results

| Metric | Zone 1 (upstream Room-1 door) | Zone 2 (upstream Room-2 exit) |
|---|---|---|
| Peak occupancy (mean over reps) | **41.7** (39–45) | **12.1** (11–13) |
| Ratio of mean peaks | **3.45** (v1: 2.9) | — |

Distributions do not overlap (zone-1 min 39 > zone-2 max 13) — sustained congestion forms
only upstream, in every rep, and the U10 coupling *strengthens* the signal (the queue packs
and holds longer).

## Verdict

**PASS (qualitative, as pre-registered):** congestion localizes at the upstream bottleneck.
