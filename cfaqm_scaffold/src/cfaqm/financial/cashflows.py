"""Cash-flow domain objects."""
from dataclasses import dataclass
from datetime import date
from typing import Iterable, Tuple
@dataclass(frozen=True, order=True)
class CashFlow:
    payment_date: date; amount: float
@dataclass(frozen=True)
class CashFlowSeries:
    cashflows: Tuple[CashFlow, ...]
    @classmethod
    def from_iterable(cls, items: Iterable[CashFlow]): return cls(tuple(sorted(items)))
    @property
    def total(self) -> float: return float(sum(x.amount for x in self.cashflows))
