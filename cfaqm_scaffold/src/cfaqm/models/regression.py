"""Ordinary least squares."""
from dataclasses import dataclass
import numpy as np
from numpy.typing import ArrayLike, NDArray
from cfaqm.core.validation import as_float_array
@dataclass(frozen=True)
class OLSResult:
    coefficients: NDArray[np.float64]; residuals: NDArray[np.float64]; r_squared: float

def fit_ols(X: ArrayLike, y: ArrayLike, *, fit_intercept: bool=True) -> OLSResult:
    x=as_float_array(X, ndim=2, name="X"); target=as_float_array(y, ndim=1, name="y")
    design=np.column_stack([np.ones(x.shape[0]), x]) if fit_intercept else x
    coef=np.linalg.lstsq(design, target, rcond=None)[0]; residuals=target-design@coef
    total=np.sum((target-target.mean())**2); rss=np.sum(residuals**2)
    return OLSResult(coef, residuals, float(1-rss/total) if total else 1.0)
