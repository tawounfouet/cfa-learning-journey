from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any

from cfafra.exceptions import UnbalancedBalanceSheetError
from cfafra.utils import safe_divide


@dataclass(frozen=True)
class IncomeStatement:
    revenue: float
    cost_of_goods_sold: float
    operating_expenses: float
    depreciation_amortization: float = 0.0
    non_operating_income: float = 0.0
    interest_expense: float = 0.0
    tax_expense: float = 0.0
    discontinued_operations: float = 0.0
    preferred_dividends: float = 0.0
    weighted_average_shares_basic: float = 1.0
    weighted_average_shares_diluted: float | None = None

    @property
    def gross_profit(self) -> float:
        return self.revenue - self.cost_of_goods_sold

    @property
    def ebitda(self) -> float:
        return self.gross_profit - self.operating_expenses

    @property
    def ebit(self) -> float:
        return self.ebitda - self.depreciation_amortization

    @property
    def earnings_before_tax(self) -> float:
        return self.ebit + self.non_operating_income - self.interest_expense

    @property
    def net_income_continuing(self) -> float:
        return self.earnings_before_tax - self.tax_expense

    @property
    def net_income(self) -> float:
        return self.net_income_continuing + self.discontinued_operations

    @property
    def basic_eps(self) -> float:
        return safe_divide(self.net_income - self.preferred_dividends, self.weighted_average_shares_basic)

    @property
    def diluted_eps(self) -> float:
        shares = self.weighted_average_shares_diluted or self.weighted_average_shares_basic
        return safe_divide(self.net_income - self.preferred_dividends, shares)

    def as_dict(self, *, include_derived: bool = True) -> dict[str, float]:
        data = asdict(self)
        data["weighted_average_shares_diluted"] = self.weighted_average_shares_diluted or self.weighted_average_shares_basic
        if include_derived:
            data.update({
                "gross_profit": self.gross_profit,
                "ebitda": self.ebitda,
                "ebit": self.ebit,
                "earnings_before_tax": self.earnings_before_tax,
                "net_income_continuing": self.net_income_continuing,
                "net_income": self.net_income,
                "basic_eps": self.basic_eps,
                "diluted_eps": self.diluted_eps,
            })
        return data


@dataclass(frozen=True)
class BalanceSheet:
    cash: float = 0.0
    marketable_securities: float = 0.0
    accounts_receivable: float = 0.0
    inventory: float = 0.0
    prepaid_expenses: float = 0.0
    other_current_assets: float = 0.0
    ppe_net: float = 0.0
    intangibles: float = 0.0
    goodwill: float = 0.0
    deferred_tax_assets: float = 0.0
    other_noncurrent_assets: float = 0.0
    accounts_payable: float = 0.0
    short_term_debt: float = 0.0
    accrued_liabilities: float = 0.0
    deferred_revenue_current: float = 0.0
    other_current_liabilities: float = 0.0
    long_term_debt: float = 0.0
    lease_liabilities: float = 0.0
    deferred_tax_liabilities: float = 0.0
    other_noncurrent_liabilities: float = 0.0
    common_stock: float = 0.0
    additional_paid_in_capital: float = 0.0
    retained_earnings: float = 0.0
    accumulated_oci: float = 0.0
    treasury_stock: float = 0.0
    noncontrolling_interest: float = 0.0

    @property
    def current_assets(self) -> float:
        return sum((self.cash, self.marketable_securities, self.accounts_receivable, self.inventory, self.prepaid_expenses, self.other_current_assets))

    @property
    def noncurrent_assets(self) -> float:
        return sum((self.ppe_net, self.intangibles, self.goodwill, self.deferred_tax_assets, self.other_noncurrent_assets))

    @property
    def total_assets(self) -> float:
        return self.current_assets + self.noncurrent_assets

    @property
    def current_liabilities(self) -> float:
        return sum((self.accounts_payable, self.short_term_debt, self.accrued_liabilities, self.deferred_revenue_current, self.other_current_liabilities))

    @property
    def noncurrent_liabilities(self) -> float:
        return sum((self.long_term_debt, self.lease_liabilities, self.deferred_tax_liabilities, self.other_noncurrent_liabilities))

    @property
    def total_liabilities(self) -> float:
        return self.current_liabilities + self.noncurrent_liabilities

    @property
    def total_debt(self) -> float:
        return self.short_term_debt + self.long_term_debt + self.lease_liabilities

    @property
    def total_equity(self) -> float:
        return sum((self.common_stock, self.additional_paid_in_capital, self.retained_earnings, self.accumulated_oci, -self.treasury_stock, self.noncontrolling_interest))

    @property
    def net_debt(self) -> float:
        return self.total_debt - self.cash - self.marketable_securities

    @property
    def working_capital(self) -> float:
        return self.current_assets - self.current_liabilities

    @property
    def balance_difference(self) -> float:
        return self.total_assets - (self.total_liabilities + self.total_equity)

    def validate(self, tolerance: float = 1e-6) -> bool:
        if abs(self.balance_difference) > tolerance:
            raise UnbalancedBalanceSheetError(
                f"Bilan déséquilibré de {self.balance_difference:.2f}: actif={self.total_assets:.2f}, passif+capitaux propres={self.total_liabilities + self.total_equity:.2f}"
            )
        return True

    def as_dict(self, *, include_derived: bool = True) -> dict[str, float]:
        data = asdict(self)
        if include_derived:
            data.update({
                "current_assets": self.current_assets,
                "noncurrent_assets": self.noncurrent_assets,
                "total_assets": self.total_assets,
                "current_liabilities": self.current_liabilities,
                "noncurrent_liabilities": self.noncurrent_liabilities,
                "total_liabilities": self.total_liabilities,
                "total_debt": self.total_debt,
                "total_equity": self.total_equity,
                "working_capital": self.working_capital,
                "net_debt": self.net_debt,
            })
        return data


@dataclass(frozen=True)
class CashFlowStatement:
    cash_from_operations: float
    capital_expenditures: float = 0.0
    acquisitions: float = 0.0
    purchases_of_investments: float = 0.0
    proceeds_from_asset_sales: float = 0.0
    proceeds_from_investment_sales: float = 0.0
    debt_issued: float = 0.0
    debt_repaid: float = 0.0
    equity_issued: float = 0.0
    share_repurchases: float = 0.0
    dividends_paid: float = 0.0
    other_financing_flows: float = 0.0
    fx_effect: float = 0.0
    beginning_cash: float = 0.0

    @property
    def cash_from_investing(self) -> float:
        return (-self.capital_expenditures - self.acquisitions - self.purchases_of_investments + self.proceeds_from_asset_sales + self.proceeds_from_investment_sales)

    @property
    def cash_from_financing(self) -> float:
        return (self.debt_issued - self.debt_repaid + self.equity_issued - self.share_repurchases - self.dividends_paid + self.other_financing_flows)

    @property
    def net_change_in_cash(self) -> float:
        return self.cash_from_operations + self.cash_from_investing + self.cash_from_financing + self.fx_effect

    @property
    def ending_cash(self) -> float:
        return self.beginning_cash + self.net_change_in_cash

    @property
    def free_cash_flow(self) -> float:
        return self.cash_from_operations - self.capital_expenditures

    def as_dict(self, *, include_derived: bool = True) -> dict[str, float]:
        data = asdict(self)
        if include_derived:
            data.update({
                "cash_from_investing": self.cash_from_investing,
                "cash_from_financing": self.cash_from_financing,
                "net_change_in_cash": self.net_change_in_cash,
                "ending_cash": self.ending_cash,
                "free_cash_flow": self.free_cash_flow,
            })
        return data


@dataclass(frozen=True)
class ChangesInEquity:
    beginning_equity: float
    net_income: float
    other_comprehensive_income: float = 0.0
    equity_issued: float = 0.0
    share_repurchases: float = 0.0
    dividends: float = 0.0
    other_changes: float = 0.0

    @property
    def ending_equity(self) -> float:
        return self.beginning_equity + self.net_income + self.other_comprehensive_income + self.equity_issued - self.share_repurchases - self.dividends + self.other_changes


@dataclass(frozen=True)
class FinancialPeriod:
    label: str
    income_statement: IncomeStatement
    balance_sheet: BalanceSheet
    cash_flow_statement: CashFlowStatement
    changes_in_equity: ChangesInEquity | None = None
    metadata: dict[str, Any] = field(default_factory=dict)

    def validate(self, tolerance: float = 1e-6) -> bool:
        self.balance_sheet.validate(tolerance=tolerance)
        if abs(self.cash_flow_statement.ending_cash - self.balance_sheet.cash) > tolerance:
            raise ValueError(
                "La trésorerie finale du tableau des flux ne correspond pas au bilan: "
                f"{self.cash_flow_statement.ending_cash:.2f} vs {self.balance_sheet.cash:.2f}"
            )
        if self.changes_in_equity is not None and abs(self.changes_in_equity.ending_equity - self.balance_sheet.total_equity) > tolerance:
            raise ValueError("L'état des variations des capitaux propres ne se réconcilie pas avec le bilan.")
        return True
