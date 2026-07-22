"""Scikit-compatible transformers."""
import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from cfaqm.ml.features import lagged_return_features
class ReturnFeatureTransformer(TransformerMixin, BaseEstimator):
    def __init__(self, lags: int=5): self.lags=lags
    def fit(self, X, y=None): return self
    def transform(self, X): return lagged_return_features(pd.Series(np.asarray(X).reshape(-1)), self.lags).fillna(0).to_numpy()
