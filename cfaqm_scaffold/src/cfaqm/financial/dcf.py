"""Discounted cash-flow analysis."""
import numpy as np
import numpy_financial as npf
from numpy.typing import ArrayLike
from cfaqm.core.validation import as_float_array

def npv(rate: float, cashflows: ArrayLike, *, start_at_zero: bool=True) -> float:
    x=as_float_array(cashflows, ndim=1)
    if start_at_zero: return float(np.sum(x/np.power(1+rate, np.arange(x.size))))
    return float(npf.npv(rate, x))
def irr(cashflows: ArrayLike) -> float: return float(npf.irr(as_float_array(cashflows, ndim=1)))
