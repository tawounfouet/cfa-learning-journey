"""Backtest metrics."""
import pandas as pd
from cfaqm.financial.returns import annualized_return
from cfaqm.risk.drawdown import max_drawdown
from cfaqm.risk.ratios import sharpe_ratio
def summarize_returns(returns: pd.Series): return {'annualized_return':annualized_return(returns), 'sharpe':sharpe_ratio(returns), 'max_drawdown':max_drawdown(returns)}
