"""Value at Risk."""
import numpy as np
from numpy.typing import ArrayLike
from cfaqm.core.validation import as_float_array, validate_confidence_level
def historical_var(returns: ArrayLike, *, confidence_level: float=0.95) -> float:
    x=as_float_array(returns, ndim=1); c=validate_confidence_level(confidence_level)
    return float(-np.quantile(x, 1-c))
