"""Time value of money."""
import numpy as np
from numpy.typing import ArrayLike

def future_value(present_value: ArrayLike, rate: ArrayLike, periods: ArrayLike):
    return np.asarray(present_value)*np.power(1+np.asarray(rate), np.asarray(periods))
def present_value(future_value: ArrayLike, rate: ArrayLike, periods: ArrayLike):
    return np.asarray(future_value)/np.power(1+np.asarray(rate), np.asarray(periods))
def annuity_present_value(payment: float, rate: float, periods: int) -> float:
    if rate == 0: return float(payment*periods)
    return float(payment*(1-(1+rate)**(-periods))/rate)
