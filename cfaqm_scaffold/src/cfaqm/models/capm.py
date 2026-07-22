"""CAPM estimation."""
from dataclasses import dataclass
import numpy as np
from numpy.typing import ArrayLike
from cfaqm.models.regression import fit_ols
@dataclass(frozen=True)
class CAPMResult: alpha: float; beta: float; r_squared: float
def fit_capm(asset_excess_returns: ArrayLike, market_excess_returns: ArrayLike) -> CAPMResult:
    r=fit_ols(np.asarray(market_excess_returns).reshape(-1,1), asset_excess_returns)
    return CAPMResult(float(r.coefficients[0]), float(r.coefficients[1]), r.r_squared)
