from __future__ import annotations

from dataclasses import dataclass

from cfafra.utils import safe_divide


@dataclass(frozen=True)
class DuPontResult:
    net_margin: float
    asset_turnover: float
    financial_leverage: float
    roe: float


def dupont_three_step(net_income: float, revenue: float, average_assets: float, average_equity: float) -> DuPontResult:
    margin = safe_divide(net_income, revenue)
    turnover = safe_divide(revenue, average_assets)
    leverage = safe_divide(average_assets, average_equity)
    return DuPontResult(margin, turnover, leverage, margin * turnover * leverage)
