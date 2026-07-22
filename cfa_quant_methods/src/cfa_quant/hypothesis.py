"""Tests d'hypothèses classiques."""

from __future__ import annotations

import numpy as np
from scipy import stats


def one_sample_t_test(values, hypothesized_mean: float = 0.0, alternative: str = "two-sided"):
    statistic, p_value = stats.ttest_1samp(values, popmean=hypothesized_mean, alternative=alternative)
    return {"statistic": float(statistic), "p_value": float(p_value)}


def two_sample_t_test(sample_a, sample_b, equal_var: bool = False, alternative: str = "two-sided"):
    statistic, p_value = stats.ttest_ind(
        sample_a,
        sample_b,
        equal_var=equal_var,
        alternative=alternative,
    )
    return {"statistic": float(statistic), "p_value": float(p_value)}


def paired_t_test(sample_a, sample_b, alternative: str = "two-sided"):
    statistic, p_value = stats.ttest_rel(sample_a, sample_b, alternative=alternative)
    return {"statistic": float(statistic), "p_value": float(p_value)}


def variance_ratio_test(sample_a, sample_b) -> dict[str, float]:
    a = np.asarray(sample_a, dtype=float)
    b = np.asarray(sample_b, dtype=float)
    f_statistic = np.var(a, ddof=1) / np.var(b, ddof=1)
    dfn, dfd = len(a) - 1, len(b) - 1
    p_value = 2 * min(stats.f.cdf(f_statistic, dfn, dfd), 1 - stats.f.cdf(f_statistic, dfn, dfd))
    return {"f_statistic": float(f_statistic), "p_value": float(p_value)}


def decision(p_value: float, alpha: float = 0.05) -> str:
    return "reject_h0" if p_value < alpha else "fail_to_reject_h0"
