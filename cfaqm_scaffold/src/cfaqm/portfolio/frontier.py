"""Efficient-frontier placeholders."""
import pandas as pd
from numpy.typing import ArrayLike

def efficient_frontier(expected_returns: ArrayLike, covariance: ArrayLike, *, n_points: int=25) -> pd.DataFrame:
    """Extension point for constrained frontier generation."""
    return pd.DataFrame(columns=['target_return','expected_return','volatility','success'])
