"""Volatility indicators."""
import numpy as np
import pandas as pd
def rolling_volatility(returns: pd.Series, *, window: int=20, periods_per_year: int=252) -> pd.Series: return returns.astype(float).rolling(window).std(ddof=1)*np.sqrt(periods_per_year)
