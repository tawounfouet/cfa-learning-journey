"""Linear factor models."""
from dataclasses import dataclass
import numpy as np
from numpy.typing import ArrayLike, NDArray
from cfaqm.models.regression import fit_ols
@dataclass(frozen=True)
class FactorModelResult: alpha: float; exposures: NDArray[np.float64]; r_squared: float
def fit_factor_model(asset_returns: ArrayLike, factor_returns: ArrayLike) -> FactorModelResult:
    r=fit_ols(factor_returns, asset_returns)
    return FactorModelResult(float(r.coefficients[0]), np.asarray(r.coefficients[1:]), r.r_squared)
