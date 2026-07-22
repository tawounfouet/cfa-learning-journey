"""Démonstration intégrée du package."""

from __future__ import annotations

import numpy as np
import pandas as pd

from .dcf import irr, npv
from .monte_carlo import simulate_gbm_paths
from .portfolio import maximum_sharpe_weights, portfolio_performance
from .risk import historical_cvar, historical_var, maximum_drawdown, sharpe_ratio
from .statistics import descriptive_summary
from .tvm import future_value


def run_demo() -> None:
    print("=== CFA Quant Methods Demo ===")

    print("\n1. TVM")
    print("FV de 1 000 € à 5 % sur 10 ans :", future_value(1_000, 0.05, 10))

    print("\n2. DCF")
    cashflows = [-1_000, 250, 300, 350, 400]
    print("VAN à 8 % :", npv(0.08, cashflows))
    print("TRI :", irr(cashflows))

    print("\n3. Statistiques et risque")
    rng = np.random.default_rng(42)
    returns = pd.Series(rng.normal(0.0004, 0.012, 1_000))
    print(descriptive_summary(returns))
    print("VaR 95 % :", historical_var(returns))
    print("CVaR 95 % :", historical_cvar(returns))
    print("Maximum drawdown :", maximum_drawdown(returns))
    print("Sharpe :", sharpe_ratio(returns))

    print("\n4. Monte Carlo")
    paths = simulate_gbm_paths(100, 0.08, 0.20, simulations=1_000, seed=42)
    print("Prix terminal moyen :", paths.iloc[-1].mean())

    print("\n5. Portefeuille")
    mean_returns = np.array([0.08, 0.05, 0.11])
    covariance = np.array(
        [
            [0.040, 0.010, 0.015],
            [0.010, 0.020, 0.008],
            [0.015, 0.008, 0.060],
        ]
    )
    weights = maximum_sharpe_weights(mean_returns, covariance, risk_free_rate=0.02)
    print("Poids maximum Sharpe :", weights)
    print("Performance :", portfolio_performance(weights, mean_returns, covariance))


if __name__ == "__main__":
    run_demo()
