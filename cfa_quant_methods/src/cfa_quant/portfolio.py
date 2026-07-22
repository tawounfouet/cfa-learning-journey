"""Gestion quantitative de portefeuille."""

from __future__ import annotations

import numpy as np
from scipy.optimize import minimize


def portfolio_performance(weights, mean_returns, covariance, periods_per_year: int = 1):
    weights_array = np.asarray(weights, dtype=float)
    mean_array = np.asarray(mean_returns, dtype=float)
    covariance_array = np.asarray(covariance, dtype=float)

    expected_return = float(weights_array @ mean_array * periods_per_year)
    volatility = float(
        np.sqrt(weights_array.T @ covariance_array @ weights_array * periods_per_year)
    )
    return {"expected_return": expected_return, "volatility": volatility}


def minimum_variance_weights(covariance, allow_short: bool = False) -> np.ndarray:
    covariance_array = np.asarray(covariance, dtype=float)
    n_assets = covariance_array.shape[0]
    initial = np.repeat(1.0 / n_assets, n_assets)

    def objective(weights):
        return float(weights.T @ covariance_array @ weights)

    bounds = None if allow_short else [(0.0, 1.0)] * n_assets
    constraints = {"type": "eq", "fun": lambda weights: np.sum(weights) - 1.0}
    result = minimize(objective, initial, method="SLSQP", bounds=bounds, constraints=constraints)
    if not result.success:
        raise RuntimeError(result.message)
    return result.x


def maximum_sharpe_weights(
    mean_returns,
    covariance,
    risk_free_rate: float = 0.0,
    allow_short: bool = False,
) -> np.ndarray:
    mean_array = np.asarray(mean_returns, dtype=float)
    covariance_array = np.asarray(covariance, dtype=float)
    n_assets = len(mean_array)
    initial = np.repeat(1.0 / n_assets, n_assets)

    def negative_sharpe(weights):
        expected = weights @ mean_array
        volatility = np.sqrt(weights.T @ covariance_array @ weights)
        if np.isclose(volatility, 0.0):
            return 1e9
        return -float((expected - risk_free_rate) / volatility)

    bounds = None if allow_short else [(0.0, 1.0)] * n_assets
    constraints = {"type": "eq", "fun": lambda weights: np.sum(weights) - 1.0}
    result = minimize(
        negative_sharpe,
        initial,
        method="SLSQP",
        bounds=bounds,
        constraints=constraints,
    )
    if not result.success:
        raise RuntimeError(result.message)
    return result.x


def efficient_frontier(
    mean_returns,
    covariance,
    target_returns,
    allow_short: bool = False,
):
    mean_array = np.asarray(mean_returns, dtype=float)
    covariance_array = np.asarray(covariance, dtype=float)
    n_assets = len(mean_array)
    initial = np.repeat(1.0 / n_assets, n_assets)
    bounds = None if allow_short else [(0.0, 1.0)] * n_assets

    frontier = []
    for target in target_returns:
        constraints = [
            {"type": "eq", "fun": lambda weights: np.sum(weights) - 1.0},
            {
                "type": "eq",
                "fun": lambda weights, target=target: weights @ mean_array - target,
            },
        ]
        result = minimize(
            lambda weights: weights.T @ covariance_array @ weights,
            initial,
            method="SLSQP",
            bounds=bounds,
            constraints=constraints,
        )
        if result.success:
            frontier.append(
                {
                    "target_return": float(target),
                    "volatility": float(np.sqrt(result.fun)),
                    "weights": result.x,
                }
            )
    return frontier
