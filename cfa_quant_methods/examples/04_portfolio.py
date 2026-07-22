import numpy as np

from cfa_quant.portfolio import (
    maximum_sharpe_weights,
    minimum_variance_weights,
    portfolio_performance,
)

mean_returns = np.array([0.08, 0.05, 0.11])
covariance = np.array(
    [
        [0.040, 0.010, 0.015],
        [0.010, 0.020, 0.008],
        [0.015, 0.008, 0.060],
    ]
)

min_var = minimum_variance_weights(covariance)
max_sharpe = maximum_sharpe_weights(mean_returns, covariance, risk_free_rate=0.02)

print("Poids variance minimale :", min_var)
print("Performance :", portfolio_performance(min_var, mean_returns, covariance))
print("Poids maximum Sharpe :", max_sharpe)
