from __future__ import annotations

from dataclasses import dataclass

from .models import FinancialPeriod


@dataclass(frozen=True)
class ReconciliationResult:
    balance_sheet_ok: bool
    cash_ok: bool
    equity_ok: bool | None
    balance_difference: float
    cash_difference: float
    equity_difference: float | None

    @property
    def all_ok(self) -> bool:
        return self.balance_sheet_ok and self.cash_ok and (self.equity_ok is not False)


def reconcile_period(period: FinancialPeriod, tolerance: float = 1e-6) -> ReconciliationResult:
    bs = period.balance_sheet
    cf = period.cash_flow_statement
    eq = period.changes_in_equity
    balance_difference = bs.balance_difference
    cash_difference = cf.ending_cash - bs.cash
    equity_difference = None if eq is None else eq.ending_equity - bs.total_equity
    return ReconciliationResult(
        balance_sheet_ok=abs(balance_difference) <= tolerance,
        cash_ok=abs(cash_difference) <= tolerance,
        equity_ok=None if equity_difference is None else abs(equity_difference) <= tolerance,
        balance_difference=balance_difference,
        cash_difference=cash_difference,
        equity_difference=equity_difference,
    )
