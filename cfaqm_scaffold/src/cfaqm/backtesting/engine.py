"""Minimal vectorized backtesting engine."""
import pandas as pd
from cfaqm.backtesting.costs import LinearCostModel
from cfaqm.backtesting.metrics import summarize_returns
from cfaqm.backtesting.reports import BacktestReport
class VectorBacktester:
    def __init__(self, transaction_cost_bps: float=0.0): self.transaction_cost_bps=transaction_cost_bps
    def run(self, asset_returns: pd.DataFrame, target_weights: pd.DataFrame) -> BacktestReport:
        r=asset_returns.astype(float); w=target_weights.reindex_like(r).ffill().fillna(0); gross=(w.shift(1).fillna(0)*r).sum(axis=1); turnover=w.diff().abs().sum(axis=1).fillna(0); net=gross-LinearCostModel(self.transaction_cost_bps).estimate(turnover); equity=(1+net).cumprod(); return BacktestReport(net,equity,summarize_returns(net))
