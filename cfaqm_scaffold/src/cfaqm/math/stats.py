"""Descriptive statistics."""
import numpy as np
from numpy.typing import ArrayLike
from cfaqm.core.validation import as_float_array

def arithmetic_mean(values: ArrayLike) -> float: return float(np.mean(as_float_array(values, ndim=1)))
def geometric_mean(values: ArrayLike) -> float:
    x=as_float_array(values, ndim=1)
    if np.any(x <= -1): raise ValueError("returns must be greater than -1")
    return float(np.prod(1+x)**(1/x.size)-1)
def sample_variance(values: ArrayLike) -> float: return float(np.var(as_float_array(values, ndim=1), ddof=1))
