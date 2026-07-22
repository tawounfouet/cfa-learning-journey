"""Backtest result objects."""
from dataclasses import dataclass
from typing import Dict
import pandas as pd
@dataclass(frozen=True)
class BacktestReport:
    returns: pd.Series; equity_curve: pd.Series; metrics: Dict[str,float]
