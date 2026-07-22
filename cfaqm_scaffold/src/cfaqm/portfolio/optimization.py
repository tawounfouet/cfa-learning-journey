"""Minimum-variance optimization."""
from dataclasses import dataclass
import numpy as np
from numpy.typing import ArrayLike, NDArray
from scipy.optimize import minimize
from cfaqm.core.validation import as_float_array
@dataclass(frozen=True)
class OptimizationResult:
    weights: NDArray[np.float64]; expected_return: float; volatility: float; success: bool

def minimum_variance(expected_returns: ArrayLike, covariance: ArrayLike) -> OptimizationResult:
    mu=as_float_array(expected_returns, ndim=1); cov=as_float_array(covariance, ndim=2); n=len(mu)
    result=minimize(lambda w: float(w@cov@w), np.full(n,1/n), method='SLSQP', bounds=[(0,1)]*n, constraints=[{'type':'eq','fun':lambda w:np.sum(w)-1}])
    w=np.asarray(result.x); return OptimizationResult(w, float(w@mu), float(np.sqrt(w@cov@w)), bool(result.success))
