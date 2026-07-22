"""Local data loaders."""
from pathlib import Path
from typing import Union
import pandas as pd
def load_price_csv(path: Union[str,Path], *, date_column: str='date') -> pd.DataFrame:
    frame=pd.read_csv(path); frame[date_column]=pd.to_datetime(frame[date_column]); return frame.set_index(date_column).sort_index()
