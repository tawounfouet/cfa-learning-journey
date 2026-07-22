"""Scenario and stress utilities."""
import pandas as pd
def apply_parallel_shock(values: pd.Series, shock: float) -> pd.Series: return values.astype(float)+float(shock)
