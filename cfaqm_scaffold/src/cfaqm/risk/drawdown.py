"""Drawdown analytics."""
import pandas as pd
def drawdown_series(returns: pd.Series) -> pd.Series:
    wealth=(1+returns.fillna(0).astype(float)).cumprod(); return wealth/wealth.cummax()-1
def max_drawdown(returns: pd.Series) -> float: return float(drawdown_series(returns).min())
