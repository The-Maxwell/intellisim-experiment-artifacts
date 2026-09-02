"""Known-value unit tests for stats.py (harness spec §10 step 5)."""

import math
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from harness import stats  # noqa: E402


def test_sir_final_size_anchors():
    # Anchors verified independently by substitution into z = 1 − e^(−R0·z).
    assert stats.sir_final_size(1.5) == pytest.approx(0.583, abs=0.001)
    assert stats.sir_final_size(2.0) == pytest.approx(0.797, abs=0.001)
    assert stats.sir_final_size(3.0) == pytest.approx(0.941, abs=0.001)
    assert stats.sir_final_size(1.0) == 0.0
    assert stats.sir_final_size(0.5) == 0.0
    # Self-consistency: the returned z satisfies its own equation.
    z = stats.sir_final_size(2.5)
    assert z == pytest.approx(1 - math.exp(-2.5 * z), abs=1e-9)


def test_bh_correct_textbook_vector():
    # p = [.01,.02,.165,.205,.396], m=5, α=.05: thresholds .01,.02,.03,.04,.05
    # → the first two ranked p-values are rejected.
    adjusted, reject = stats.bh_correct([0.01, 0.02, 0.165, 0.205, 0.396], alpha=0.05)
    assert list(reject) == [True, True, False, False, False]
    # Adjusted p: monotone, bounded by 1, first = .01*5/1=.05.
    assert adjusted[0] == pytest.approx(0.05)
    assert all(adjusted <= 1.0)


def test_tost_means_hand_case():
    rng = np.random.default_rng(7)
    x = rng.normal(100.0, 5.0, 40)
    y = rng.normal(100.5, 5.0, 40)
    # Wide margin (±10) → clearly equivalent.
    r = stats.tost_means(x, y, margin=10.0)
    assert r.equivalent
    # CI-inclusion equivalence: both-reject ⇔ 90% CI inside ±margin.
    assert r.ci90[0] > -10 and r.ci90[1] < 10
    # Tiny margin (±0.01) → cannot demonstrate equivalence.
    r2 = stats.tost_means(x, y, margin=0.01)
    assert not r2.equivalent
    # relative margin: 15% of baseline mean ≈ ±15 → equivalent.
    r3 = stats.tost_means(x, y, margin=0.15, relative=True)
    assert r3.equivalent
    assert r3.margin_abs == pytest.approx(0.15 * abs(np.mean(y)))


def test_tost_matches_ci_inclusion():
    rng = np.random.default_rng(11)
    for margin in (0.5, 1.0, 2.0, 5.0):
        x = rng.normal(50, 3, 35)
        y = rng.normal(50.8, 3, 35)
        r = stats.tost_means(x, y, margin=margin)
        ci_inside = r.ci90[0] > -r.margin_abs and r.ci90[1] < r.margin_abs
        assert r.equivalent == ci_inside


def test_ks_two_sample():
    rng = np.random.default_rng(3)
    same_a = rng.normal(0, 1, 200)
    same_b = rng.normal(0, 1, 200)
    _, p_same = stats.ks_two_sample(same_a, same_b)
    assert p_same > 0.05
    shifted = rng.normal(1.5, 1, 200)
    d, p_diff = stats.ks_two_sample(same_a, shifted)
    assert p_diff < 0.001 and d > 0.3


def test_mean_ci_t_known():
    # Symmetric CI around the sample mean; hand-checkable width for n=4, s=2:
    # sem = 1, t(0.975, df=3) ≈ 3.182.
    x = [8.0, 10.0, 10.0, 12.0]  # mean 10, sd ≈ 1.633, sem ≈ 0.8165
    m, lo, hi = stats.mean_ci_t(x)
    assert m == pytest.approx(10.0)
    assert hi - m == pytest.approx(m - lo)
    assert hi - m == pytest.approx(3.182 * 0.8165, abs=0.01)


def test_mean_ci_bca_runs():
    rng = np.random.default_rng(5)
    x = rng.exponential(2.0, 20)  # skewed, small n — the BCa use case
    m, lo, hi = stats.mean_ci_bca(x, n_boot=2000, seed=1)
    assert lo < m < hi


def test_logistic_midpoint_recovers_p0():
    p = np.linspace(0.3, 0.9, 25)
    true_p0, true_k = 0.59, 25.0
    resp = 1 / (1 + np.exp(-true_k * (p - true_p0)))
    p0, k, (lo, hi) = stats.logistic_midpoint(p, resp, n_boot=200, seed=2)
    assert p0 == pytest.approx(true_p0, abs=0.005)
    assert lo <= p0 <= hi


def test_expected_llm_calls():
    assert stats.expected_llm_calls("individual_decision", 100, 3, 5, 300) == 60 * 100
    assert stats.expected_llm_calls("archetype_decision", 100, 3, 5, 300) == 60 * 3
    assert stats.expected_llm_calls("none", 100, 3, 5, 300) == 0
