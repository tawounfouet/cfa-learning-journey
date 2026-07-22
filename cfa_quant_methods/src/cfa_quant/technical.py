"""Indicateurs simples d'analyse technique."""

from __future__ import annotations

import pandas as pd


def simple_moving_average(prices, window: int = 20) -> pd.Series:
    return pd.Series(prices, dtype=float).rolling(window).mean()


def exponential_moving_average(prices, span: int = 20) -> pd.Series:
    return pd.Series(prices, dtype=float).ewm(span=span, adjust=False).mean()


def relative_strength_index(prices, window: int = 14) -> pd.Series:
    series = pd.Series(prices, dtype=float)
    delta = series.diff()
    gains = delta.clip(lower=0.0)
    losses = -delta.clip(upper=0.0)
    average_gain = gains.ewm(alpha=1 / window, adjust=False, min_periods=window).mean()
    average_loss = losses.ewm(alpha=1 / window, adjust=False, min_periods=window).mean()
    rs = average_gain / average_loss
    return 100.0 - (100.0 / (1.0 + rs))


def macd(prices, fast: int = 12, slow: int = 26, signal: int = 9) -> pd.DataFrame:
    series = pd.Series(prices, dtype=float)
    fast_ema = series.ewm(span=fast, adjust=False).mean()
    slow_ema = series.ewm(span=slow, adjust=False).mean()
    macd_line = fast_ema - slow_ema
    signal_line = macd_line.ewm(span=signal, adjust=False).mean()
    return pd.DataFrame(
        {
            "macd": macd_line,
            "signal": signal_line,
            "histogram": macd_line - signal_line,
        }
    )
