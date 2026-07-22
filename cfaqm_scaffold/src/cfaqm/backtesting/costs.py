"""Transaction-cost models."""
from dataclasses import dataclass
import pandas as pd
@dataclass(frozen=True)
class LinearCostModel:
    basis_points: float=0.0
    def estimate(self, turnover: pd.Series) -> pd.Series: return turnover.abs().astype(float)*self.basis_points/10000
