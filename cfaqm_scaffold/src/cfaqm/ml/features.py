"""Financial feature engineering."""
import pandas as pd
def lagged_return_features(returns: pd.Series, lags: int=5) -> pd.DataFrame: return pd.DataFrame({f'return_lag_{i}':returns.shift(i) for i in range(1,lags+1)})
