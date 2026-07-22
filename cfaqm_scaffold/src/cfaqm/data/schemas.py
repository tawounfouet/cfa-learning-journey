"""Lightweight dataframe schemas."""
from dataclasses import dataclass
from typing import Tuple
import pandas as pd
@dataclass(frozen=True)
class PriceFrameSchema:
    required_columns: Tuple[str,...]=('open','high','low','close','volume')
    def validate(self, frame: pd.DataFrame) -> pd.DataFrame:
        missing=[c for c in self.required_columns if c not in frame.columns]
        if missing: raise ValueError(f'Missing columns: {missing}')
        if not isinstance(frame.index,pd.DatetimeIndex): raise ValueError('DatetimeIndex required')
        return frame.sort_index()
