"""Risk-adjusted ratios."""
import numpy as np
import pandas as pd
def sharpe_ratio(returns: pd.Series, *, risk_free_rate: float=0.0, periods_per_year: int=252) -> float:
    x=returns.dropna().astype(float)-risk_free_rate/periods_per_year; sd=x.std(ddof=1)
    return float(np.sqrt(periods_per_year)*x.mean()/sd) if sd else float("nan")
def sortino_ratio(returns: pd.Series, *, minimum_acceptable_return: float=0.0, periods_per_year: int=252) -> float:
    x=returns.dropna().astype(float)-minimum_acceptable_return/periods_per_year; d=x[x<0]; dd=np.sqrt(np.mean(d*d)) if len(d) else 0
    return float(np.sqrt(periods_per_year)*x.mean()/dd) if dd else float("nan")
