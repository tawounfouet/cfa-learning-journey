"""Scikit-style Monte Carlo estimator."""
from typing import Optional
import numpy as np
from sklearn.base import BaseEstimator
from cfaqm.montecarlo.gbm import simulate_gbm
class GBMEstimator(BaseEstimator):
    def __init__(self, periods_per_year: int=252, random_state: Optional[int]=None):
        self.periods_per_year=periods_per_year; self.random_state=random_state
    def fit(self, X, y=None):
        p=np.asarray(X,dtype=float).reshape(-1); r=np.diff(np.log(p))
        self.drift_=float(r.mean()*self.periods_per_year); self.volatility_=float(r.std(ddof=1)*np.sqrt(self.periods_per_year)); self.last_price_=float(p[-1]); return self
    def simulate(self, n_paths: int=1000, n_steps: int=252):
        return simulate_gbm(self.last_price_, self.drift_, self.volatility_, n_paths=n_paths, n_steps=n_steps, random_state=self.random_state)
