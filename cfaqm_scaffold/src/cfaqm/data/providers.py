"""Market-data provider port."""
from typing import Protocol, Sequence, Tuple
import pandas as pd
class MarketDataProvider(Protocol):
    def fetch_prices(self, symbols: Sequence[str], start: str, end: str, *, fields: Tuple[str,...]=('close',)) -> pd.DataFrame: ...
