"""Conditional Value at Risk."""
import numpy as np
from numpy.typing import ArrayLike
from cfaqm.core.validation import as_float_array
from cfaqm.risk.var import historical_var
def historical_cvar(returns: ArrayLike, *, confidence_level: float=0.95) -> float:
    x=as_float_array(returns, ndim=1); var=historical_var(x, confidence_level=confidence_level); tail=x[x <= -var]
    return float(-tail.mean()) if tail.size else var
