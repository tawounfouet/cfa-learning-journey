import numpy as np
import pandas as pd

from cfa_quant.risk import historical_cvar, historical_var, maximum_drawdown, sharpe_ratio

rng = np.random.default_rng(42)
returns = pd.Series(rng.normal(0.0004, 0.012, 1_000))

print("VaR historique :", historical_var(returns, confidence=0.95, portfolio_value=1_000_000))
print("CVaR historique :", historical_cvar(returns, confidence=0.95, portfolio_value=1_000_000))
print("Maximum drawdown :", maximum_drawdown(returns))
print("Sharpe ratio :", sharpe_ratio(returns))
