"""Pre-registered statistics (harness spec §7; methodology: baselines §8).

Pure functions over arrays/DataFrames. Every reported statistic in REPORT.md
and the article must come from these (no notebook-only math). α = 0.05.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
from scipy import optimize, stats as sps


# ---- point estimates ---------------------------------------------------------

def mean_ci_t(x, level: float = 0.95) -> tuple[float, float, float]:
    """Student-t CI on the mean → (mean, lo, hi)."""
    x = np.asarray(x, dtype=float)
    n = len(x)
    m = float(np.mean(x))
    if n < 2:
        return m, math.nan, math.nan
    sem = sps.sem(x)
    lo, hi = sps.t.interval(level, df=n - 1, loc=m, scale=sem)
    return m, float(lo), float(hi)


def mean_ci_bca(x, level: float = 0.95, n_boot: int = 10_000, seed: int = 0) -> tuple[float, float, float]:
    """BCa bootstrap CI on the mean → (mean, lo, hi). For n < 30 / skewed samples."""
    x = np.asarray(x, dtype=float)
    res = sps.bootstrap((x,), np.mean, confidence_level=level, n_resamples=n_boot,
                        method="BCa", random_state=np.random.default_rng(seed))
    return float(np.mean(x)), float(res.confidence_interval.low), float(res.confidence_interval.high)


# ---- two-sample comparisons -----------------------------------------------------

def ks_two_sample(x, y) -> tuple[float, float]:
    """Two-sided two-sample Kolmogorov–Smirnov → (D, p)."""
    r = sps.ks_2samp(np.asarray(x, float), np.asarray(y, float), alternative="two-sided")
    return float(r.statistic), float(r.pvalue)


@dataclass
class TOSTResult:
    p_lower: float
    p_upper: float
    equivalent: bool
    ci90: tuple[float, float]
    margin_abs: float
    diff: float


def tost_means(x, y, margin: float, alpha: float = 0.05, relative: bool = False) -> TOSTResult:
    """Two one-sided Welch t-tests of H0: |mean(x)−mean(y)| ≥ margin.

    Equivalence iff BOTH one-sided tests reject (p_lower < α and p_upper < α),
    which is identical to the (1−2α) CI of the difference lying inside ±margin.
    relative=True interprets margin as a fraction of mean(y) (the baseline).
    """
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    m = margin * abs(float(np.mean(y))) if relative else margin
    nx, ny = len(x), len(y)
    diff = float(np.mean(x) - np.mean(y))
    se = math.sqrt(np.var(x, ddof=1) / nx + np.var(y, ddof=1) / ny)
    # Welch–Satterthwaite df
    vx, vy = np.var(x, ddof=1) / nx, np.var(y, ddof=1) / ny
    df = (vx + vy) ** 2 / (vx**2 / (nx - 1) + vy**2 / (ny - 1))
    t_lower = (diff + m) / se   # H0: diff ≤ −m vs H1: diff > −m
    t_upper = (diff - m) / se   # H0: diff ≥ +m vs H1: diff < +m
    p_lower = float(1 - sps.t.cdf(t_lower, df))
    p_upper = float(sps.t.cdf(t_upper, df))
    tcrit = sps.t.ppf(1 - alpha, df)
    ci90 = (diff - tcrit * se, diff + tcrit * se)  # (1−2α) CI
    equivalent = p_lower < alpha and p_upper < alpha
    return TOSTResult(p_lower, p_upper, equivalent, (float(ci90[0]), float(ci90[1])), m, diff)


# ---- sweeps ------------------------------------------------------------------------

def logistic_midpoint(param, response, n_boot: int = 2_000, seed: int = 0):
    """Fit f(p) = 1/(1+exp(−k(p−p0))) → (p0, k, (p0_lo, p0_hi)).

    `param`/`response` are sweep points (response ∈ [0,1]: percolation
    probability or burned fraction). Bootstrap CI on p0 by resampling points.
    """
    param = np.asarray(param, float)
    response = np.asarray(response, float)

    def f(p, p0, k):
        return 1.0 / (1.0 + np.exp(-k * (p - p0)))

    p0_init = float(param[np.argmin(np.abs(response - 0.5))])
    popt, _ = optimize.curve_fit(f, param, response, p0=[p0_init, 10.0], maxfev=10_000)
    p0, k = float(popt[0]), float(popt[1])

    rng = np.random.default_rng(seed)
    boots = []
    n = len(param)
    for _ in range(n_boot):
        idx = rng.integers(0, n, n)
        try:
            b, _ = optimize.curve_fit(f, param[idx], response[idx], p0=[p0, k], maxfev=5_000)
            boots.append(b[0])
        except Exception:  # noqa: BLE001 - failed resample fits are skipped
            continue
    if boots:
        lo, hi = np.percentile(boots, [2.5, 97.5])
    else:
        lo = hi = math.nan
    return p0, k, (float(lo), float(hi))


def bh_correct(pvals, alpha: float = 0.05) -> tuple[np.ndarray, np.ndarray]:
    """Benjamini–Hochberg FDR → (adjusted p-values, rejection mask)."""
    p = np.asarray(pvals, float)
    m = len(p)
    order = np.argsort(p)
    ranked = p[order]
    adj = ranked * m / (np.arange(m) + 1)
    adj = np.minimum.accumulate(adj[::-1])[::-1]
    adj = np.minimum(adj, 1.0)
    adjusted = np.empty(m)
    adjusted[order] = adj
    # rejection: largest k with p_(k) ≤ k/m·α; reject all ranks ≤ k
    thresh = (np.arange(m) + 1) / m * alpha
    below = ranked <= thresh
    k = np.max(np.nonzero(below)[0]) + 1 if below.any() else 0
    reject = np.zeros(m, dtype=bool)
    reject[order[:k]] = True
    return adjusted, reject


# ---- analytic references -------------------------------------------------------------

def sir_final_size(r0: float) -> float:
    """SIR final-size attack rate z solving z = 1 − exp(−R₀·z) (nontrivial root).

    Guard: R₀ ≤ 1 → z = 0. Anchors (independently verified by substitution):
    R₀ = 1.5/2.0/3.0 → z ≈ 0.583/0.797/0.941.
    """
    if r0 <= 1.0:
        return 0.0
    # root of g(z) = 1 − exp(−r0 z) − z on (ε, 1); g(ε)>0, g(1)<0 for r0>1
    return float(optimize.brentq(lambda z: 1.0 - math.exp(-r0 * z) - z, 1e-9, 1 - 1e-12))


def expected_llm_calls(strategy: str, n_agents: int, n_archetypes: int,
                       freq: int, steps: int) -> int:
    """Predicted Level-2 LLM call count per the prior article's cost model:
    decision-due steps = steps ÷ freq; × N (individual) or × A (archetype)."""
    due = steps // max(1, freq)
    if strategy.startswith("individual"):
        return due * n_agents
    if strategy.startswith("archetype"):
        return due * n_archetypes
    if strategy == "none":
        return 0
    raise ValueError(f"unknown strategy {strategy!r}")
