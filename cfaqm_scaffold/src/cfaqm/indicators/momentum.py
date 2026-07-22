"""Momentum indicators."""
import pandas as pd
def relative_strength_index(prices: pd.Series, window: int=14) -> pd.Series:
    d=prices.astype(float).diff(); g=d.clip(lower=0).ewm(alpha=1/window, adjust=False).mean(); l=(-d.clip(upper=0)).ewm(alpha=1/window, adjust=False).mean(); rs=g/l.replace(0,float('nan')); return 100-100/(1+rs)
