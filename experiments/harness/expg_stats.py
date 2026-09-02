"""EXP-G analysis (51-protocol §5): analytic final-size check (A) + epiDEM docking (B).

IntelliSim points: lo/med/hi (beta 0.145/0.18/0.35 -> index R0 ~1.5/2.1/2.7).
epiDEM points:     chance 10/20/40%.
Docking pairs the ordered transmissibility levels (lo<->10, med<->20, hi<->40) since
R0-matching saturates (D35); the pairing + its caveat are reported, not hidden.
"""
import sys, json, collections
from pathlib import Path
import numpy as np
from scipy.optimize import brentq

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
from harness.stats import ks_two_sample, tost_means, mean_ci_t, bh_correct
from harness.netlogo import parse_table
import pandas as pd, gzip, io

OUT = REPO / "results" / "exp-g"
R0_INDEX = {"lo": 1.5, "med": 2.1, "hi": 2.7}  # registered (index-tracing, D35)

# ---- IntelliSim final-size per point ----
man = json.loads((OUT / "intellisim" / "manifest.json").read_text(encoding="utf-8"))
is_final = collections.defaultdict(list)
is_peak = collections.defaultdict(list)
for r in man["runs"]:
    if r.get("status") != "finished":
        continue
    is_final[r["point"]].append(r["final_size"])
    is_peak[r["point"]].append(r["peak_infected"] / r["n0"])

# ---- epiDEM final-size per chance ----
epi = json.loads((OUT / "netlogo" / "sweep" / "metrics.json").read_text(encoding="utf-8"))
epi_final = {int(k): v["final_vals"] for k, v in epi.items()}

pairs = [("lo", 10), ("med", 20), ("hi", 40)]
results = []
ks_ps = []
for point, chance in pairs:
    isv = np.array(is_final[point], float)
    ev = np.array(epi_final[chance], float)
    # analytic final size z solving z = 1 - exp(-R0 z)
    R0 = R0_INDEX[point]
    try:
        z = brentq(lambda z: 1 - np.exp(-R0 * z) - z, 1e-6, 1 - 1e-9)
    except Exception:
        z = float("nan")
    m_is, lo_is, hi_is = mean_ci_t(isv)
    D, p = ks_two_sample(isv, ev)
    tost = tost_means(isv, ev, margin=0.05, relative=False)
    ks_ps.append(p)
    results.append({
        "point": point, "R0_index": R0, "epidem_chance": chance,
        "intellisim_final_mean": round(m_is, 4), "intellisim_final_ci95": [round(lo_is, 4), round(hi_is, 4)],
        "intellisim_final_sd": round(float(isv.std(ddof=1)), 4), "intellisim_n": len(isv),
        "epidem_final_mean": round(float(ev.mean()), 4), "epidem_final_sd": round(float(ev.std(ddof=1)), 4), "epidem_n": len(ev),
        "analytic_z": round(z, 4),
        "analytic_A_direction_ok": bool(z >= m_is),   # spatial depresses => analytic >= observed
        "analytic_A_magnitude_ok": bool(abs(z - m_is) <= 0.15),
        "ks_D": round(D, 4), "ks_p": float(p),
        "tost_diff": round(tost.diff, 4), "tost_equivalent": bool(tost.equivalent),
    })

D_bh, rej = bh_correct(ks_ps, alpha=0.05)
is_means = [r["intellisim_final_mean"] for r in results]
epi_means = [r["epidem_final_mean"] for r in results]
summary = {
    "pairs": results,
    "ks_bh_adjusted_p": [round(float(x), 4) for x in D_bh],
    "ks_bh_reject": [bool(x) for x in rej],
    "P2_monotone_intellisim": bool(is_means[0] < is_means[1] < is_means[2]),
    "P2_monotone_epidem": bool(epi_means[0] < epi_means[1] < epi_means[2]),
    "analytic_A_all_magnitude_ok": all(r["analytic_A_magnitude_ok"] for r in results),
    "analytic_A_all_direction_ok": all(r["analytic_A_direction_ok"] for r in results),
    "docking_B_parity_points": sum(1 for i, r in enumerate(results) if not rej[i] and r["tost_equivalent"]),
}
(OUT / "stats.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
print(json.dumps(summary, indent=1))
