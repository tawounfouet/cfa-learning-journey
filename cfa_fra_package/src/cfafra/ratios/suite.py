from __future__ import annotations

from dataclasses import dataclass, asdict

from cfafra.statements.models import FinancialPeriod
from cfafra.utils import average

from .dupont import dupont_three_step
from .efficiency import (
    cash_conversion_cycle,
    days_inventory_on_hand,
    days_payables_outstanding,
    days_sales_outstanding,
    estimate_purchases,
    fixed_asset_turnover,
    total_asset_turnover,
)
from .liquidity import cash_ratio, current_ratio, quick_ratio
from .profitability import gross_margin, net_margin, operating_margin, return_on_assets, return_on_equity
from .solvency import debt_to_assets, debt_to_equity, interest_coverage, net_debt_to_ebitda


@dataclass(frozen=True)
class RatioSuite:
    current_ratio: float
    quick_ratio: float
    cash_ratio: float
    debt_to_assets: float
    debt_to_equity: float
    interest_coverage: float
    net_debt_to_ebitda: float
    gross_margin: float
    operating_margin: float
    net_margin: float
    roa: float
    roe: float
    asset_turnover: float
    fixed_asset_turnover: float
    inventory_days: float
    receivable_days: float
    payable_days: float
    cash_conversion_cycle: float
    cash_conversion: float
    free_cash_flow_margin: float
    dupont_margin: float
    dupont_turnover: float
    dupont_leverage: float

    def as_dict(self) -> dict[str, float]:
        return asdict(self)


def calculate_ratio_suite(current: FinancialPeriod, prior: FinancialPeriod) -> RatioSuite:
    ci, cb, cc = current.income_statement, current.balance_sheet, current.cash_flow_statement
    pb = prior.balance_sheet
    avg_assets = average(pb.total_assets, cb.total_assets)
    avg_equity = average(pb.total_equity, cb.total_equity)
    avg_inventory = average(pb.inventory, cb.inventory)
    avg_receivables = average(pb.accounts_receivable, cb.accounts_receivable)
    avg_payables = average(pb.accounts_payable, cb.accounts_payable)
    avg_ppe = average(pb.ppe_net, cb.ppe_net)
    purchases = estimate_purchases(ci.cost_of_goods_sold, cb.inventory, pb.inventory)
    dio = days_inventory_on_hand(ci.cost_of_goods_sold, avg_inventory)
    dso = days_sales_outstanding(ci.revenue, avg_receivables)
    dpo = days_payables_outstanding(purchases, avg_payables)
    dupont = dupont_three_step(ci.net_income, ci.revenue, avg_assets, avg_equity)
    return RatioSuite(
        current_ratio=current_ratio(cb.current_assets, cb.current_liabilities),
        quick_ratio=quick_ratio(cb.cash, cb.marketable_securities, cb.accounts_receivable, cb.current_liabilities),
        cash_ratio=cash_ratio(cb.cash, cb.marketable_securities, cb.current_liabilities),
        debt_to_assets=debt_to_assets(cb.total_debt, cb.total_assets),
        debt_to_equity=debt_to_equity(cb.total_debt, cb.total_equity),
        interest_coverage=interest_coverage(ci.ebit, ci.interest_expense),
        net_debt_to_ebitda=net_debt_to_ebitda(cb.net_debt, ci.ebitda),
        gross_margin=gross_margin(ci.gross_profit, ci.revenue),
        operating_margin=operating_margin(ci.ebit, ci.revenue),
        net_margin=net_margin(ci.net_income, ci.revenue),
        roa=return_on_assets(ci.net_income, avg_assets),
        roe=return_on_equity(ci.net_income, avg_equity),
        asset_turnover=total_asset_turnover(ci.revenue, avg_assets),
        fixed_asset_turnover=fixed_asset_turnover(ci.revenue, avg_ppe),
        inventory_days=dio,
        receivable_days=dso,
        payable_days=dpo,
        cash_conversion_cycle=cash_conversion_cycle(dio, dso, dpo),
        cash_conversion=cc.cash_from_operations / ci.net_income if ci.net_income else float("nan"),
        free_cash_flow_margin=cc.free_cash_flow / ci.revenue if ci.revenue else float("nan"),
        dupont_margin=dupont.net_margin,
        dupont_turnover=dupont.asset_turnover,
        dupont_leverage=dupont.financial_leverage,
    )
