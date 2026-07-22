"""Régression et modèles de marché."""

from __future__ import annotations

import numpy as np
import pandas as pd
import statsmodels.api as sm
from sklearn.linear_model import LinearRegression


def simple_ols(y, x) -> dict:
    x_array = np.asarray(x, dtype=float)
    y_array = np.asarray(y, dtype=float)
    design = sm.add_constant(x_array)
    model = sm.OLS(y_array, design).fit()
    return {
        "intercept": float(model.params[0]),
        "slope": float(model.params[1]),
        "r_squared": float(model.rsquared),
        "p_value_slope": float(model.pvalues[1]),
        "residual_std": float(np.std(model.resid, ddof=2)),
        "model": model,
    }


def capm_regression(asset_returns, market_returns, risk_free_rate: float = 0.0) -> dict:
    asset_excess = np.asarray(asset_returns, dtype=float) - risk_free_rate
    market_excess = np.asarray(market_returns, dtype=float) - risk_free_rate
    result = simple_ols(asset_excess, market_excess)
    return {
        "alpha": result["intercept"],
        "beta": result["slope"],
        "r_squared": result["r_squared"],
        "p_value_beta": result["p_value_slope"],
        "model": result["model"],
    }


def multiple_linear_regression(
    features: pd.DataFrame,
    target: pd.Series,
) -> tuple[LinearRegression, pd.Series]:
    if features.empty:
        raise ValueError("features ne peut pas être vide")
    model = LinearRegression()
    model.fit(features, target)
    coefficients = pd.Series(model.coef_, index=features.columns)
    return model, coefficients
