"""Hypothesis testing."""
from dataclasses import dataclass
from numpy.typing import ArrayLike
from scipy import stats
from cfaqm.core.validation import as_float_array
@dataclass(frozen=True)
class HypothesisTestResult:
    statistic: float; p_value: float; reject_null: bool; alpha: float

def one_sample_t_test(values: ArrayLike, *, population_mean: float=0.0, alpha: float=0.05) -> HypothesisTestResult:
    result=stats.ttest_1samp(as_float_array(values, ndim=1), popmean=population_mean)
    return HypothesisTestResult(float(result.statistic), float(result.pvalue), bool(result.pvalue < alpha), alpha)
