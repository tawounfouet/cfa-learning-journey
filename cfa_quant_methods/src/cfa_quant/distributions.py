"""Distributions de probabilité courantes."""

from __future__ import annotations

import numpy as np
from scipy import stats


def normal_probability(x: float, mean: float = 0.0, std: float = 1.0) -> float:
    return float(stats.norm.cdf(x, loc=mean, scale=std))


def normal_quantile(probability: float, mean: float = 0.0, std: float = 1.0) -> float:
    return float(stats.norm.ppf(probability, loc=mean, scale=std))


def student_t_probability(x: float, degrees_of_freedom: int) -> float:
    return float(stats.t.cdf(x, df=degrees_of_freedom))


def chi_square_probability(x: float, degrees_of_freedom: int) -> float:
    return float(stats.chi2.cdf(x, df=degrees_of_freedom))


def simulate_lognormal_prices(
    initial_price: float,
    expected_return: float,
    volatility: float,
    horizon_years: float,
    simulations: int = 10_000,
    seed: int | None = None,
) -> np.ndarray:
    """Simule le prix terminal sous hypothèse lognormale."""
    rng = np.random.default_rng(seed)
    shocks = rng.normal(size=simulations)
    return initial_price * np.exp(
        (expected_return - 0.5 * volatility**2) * horizon_years
        + volatility * np.sqrt(horizon_years) * shocks
    )
