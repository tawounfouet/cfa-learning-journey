"""Statistiques descriptives pour séries financières."""

from __future__ import annotations

import numpy as np
import pandas as pd


def arithmetic_mean(values) -> float:
    return float(np.mean(np.asarray(values, dtype=float)))


def geometric_mean(returns) -> float:
    values = np.asarray(returns, dtype=float)
    if np.any(values <= -1):
        raise ValueError("Tous les rendements doivent être supérieurs à -100 %")
    return float(np.prod(1.0 + values) ** (1.0 / len(values)) - 1.0)


def annualized_return(returns, periods_per_year: int = 252) -> float:
    values = np.asarray(returns, dtype=float)
    if len(values) == 0:
        raise ValueError("returns ne peut pas être vide")
    return float(np.prod(1.0 + values) ** (periods_per_year / len(values)) - 1.0)


def annualized_volatility(returns, periods_per_year: int = 252, ddof: int = 1) -> float:
    return float(np.std(np.asarray(returns, dtype=float), ddof=ddof) * np.sqrt(periods_per_year))


def descriptive_summary(values) -> pd.Series:
    series = pd.Series(values, dtype=float)
    return pd.Series(
        {
            "count": series.count(),
            "mean": series.mean(),
            "median": series.median(),
            "variance": series.var(),
            "std": series.std(),
            "min": series.min(),
            "max": series.max(),
            "skewness": series.skew(),
            "kurtosis_excess": series.kurt(),
        }
    )


def covariance_matrix(returns: pd.DataFrame) -> pd.DataFrame:
    if returns.empty:
        raise ValueError("returns ne peut pas être vide")
    return returns.cov()


def correlation_matrix(returns: pd.DataFrame) -> pd.DataFrame:
    if returns.empty:
        raise ValueError("returns ne peut pas être vide")
    return returns.corr()
