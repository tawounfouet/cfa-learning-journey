"""Simulations Monte Carlo appliquées aux actifs financiers."""

from __future__ import annotations

import numpy as np
import pandas as pd


def simulate_gbm_paths(
    initial_price: float,
    drift: float,
    volatility: float,
    horizon_years: float = 1.0,
    steps: int = 252,
    simulations: int = 1_000,
    seed: int | None = None,
) -> pd.DataFrame:
    """Simule des trajectoires de mouvement brownien géométrique."""
    if initial_price <= 0:
        raise ValueError("initial_price doit être strictement positif")
    if steps <= 0 or simulations <= 0:
        raise ValueError("steps et simulations doivent être strictement positifs")

    rng = np.random.default_rng(seed)
    dt = horizon_years / steps
    shocks = rng.normal(size=(steps, simulations))
    log_returns = (
        (drift - 0.5 * volatility**2) * dt
        + volatility * np.sqrt(dt) * shocks
    )
    log_paths = np.vstack([np.zeros(simulations), np.cumsum(log_returns, axis=0)])
    prices = initial_price * np.exp(log_paths)
    return pd.DataFrame(prices)


def monte_carlo_var(
    initial_value: float,
    expected_return: float,
    volatility: float,
    horizon_years: float = 1 / 252,
    confidence: float = 0.95,
    simulations: int = 100_000,
    seed: int | None = None,
) -> float:
    rng = np.random.default_rng(seed)
    simulated_returns = rng.normal(
        expected_return * horizon_years,
        volatility * np.sqrt(horizon_years),
        simulations,
    )
    pnl = initial_value * simulated_returns
    return float(-np.quantile(pnl, 1.0 - confidence))


def expected_shortfall_from_simulation(pnl, confidence: float = 0.95) -> float:
    pnl_array = np.asarray(pnl, dtype=float)
    threshold = np.quantile(pnl_array, 1.0 - confidence)
    tail = pnl_array[pnl_array <= threshold]
    return float(-tail.mean())
