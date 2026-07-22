"""Return transformations."""
import numpy as np
import pandas as pd

def simple_returns(prices: pd.Series) -> pd.Series: return prices.astype(float).pct_change().dropna()
def log_returns(prices: pd.Series) -> pd.Series:
    p=prices.astype(float); return np.log(p/p.shift(1)).dropna()
def annualized_return(returns: pd.Series, periods_per_year: int=252) -> float:
    r=returns.dropna().astype(float)
    return float((1+r).prod()**(periods_per_year/len(r))-1)
