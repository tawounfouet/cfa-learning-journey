"""Covariance estimators."""
import pandas as pd
def sample_covariance(returns: pd.DataFrame, *, periods_per_year: int=252) -> pd.DataFrame: return returns.astype(float).cov()*periods_per_year
