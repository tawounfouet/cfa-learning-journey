"""Mesures de risque de marché."""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats


def historical_var(returns, confidence: float = 0.95, portfolio_value: float = 1.0) -> float:
    values = np.asarray(returns, dtype=float)
    return float(-np.quantile(values, 1.0 - confidence) * portfolio_value)


def historical_cvar(returns, confidence: float = 0.95, portfolio_value: float = 1.0) -> float:
    values = np.asarray(returns, dtype=float)
    threshold = np.quantile(values, 1.0 - confidence)
    tail = values[values <= threshold]
    return float(-tail.mean() * portfolio_value)


def parametric_var(
    mean_return: float,
    volatility: float,
    confidence: float = 0.95,
    portfolio_value: float = 1.0,
) -> float:
    quantile = stats.norm.ppf(1.0 - confidence, loc=mean_return, scale=volatility)
    return float(-quantile * portfolio_value)


def drawdown_series(returns) -> pd.Series:
    series = pd.Series(returns, dtype=float)
    wealth = (1.0 + series).cumprod()
    peak = wealth.cummax()
    return wealth / peak - 1.0


def maximum_drawdown(returns) -> float:
    return float(drawdown_series(returns).min())


def sharpe_ratio(
    returns,
    risk_free_rate: float = 0.0,
    periods_per_year: int = 252,
) -> float:
    values = np.asarray(returns, dtype=float)
    excess = values - risk_free_rate / periods_per_year
    std = excess.std(ddof=1)
    if np.isclose(std, 0.0):
        raise ValueError("La volatilité est nulle")
    return float(excess.mean() / std * np.sqrt(periods_per_year))


def sortino_ratio(
    returns,
    target_return: float = 0.0,
    periods_per_year: int = 252,
) -> float:
    values = np.asarray(returns, dtype=float)
    target_period = target_return / periods_per_year
    downside = np.minimum(values - target_period, 0.0)
    downside_deviation = np.sqrt(np.mean(downside**2))
    if np.isclose(downside_deviation, 0.0):
        raise ValueError("La downside deviation est nulle")
    return float((values.mean() - target_period) / downside_deviation * np.sqrt(periods_per_year))
