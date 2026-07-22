"""Trend indicators."""
import pandas as pd
def simple_moving_average(values: pd.Series, window: int=20) -> pd.Series: return values.astype(float).rolling(window).mean()
def exponential_moving_average(values: pd.Series, span: int=20) -> pd.Series: return values.astype(float).ewm(span=span, adjust=False).mean()
