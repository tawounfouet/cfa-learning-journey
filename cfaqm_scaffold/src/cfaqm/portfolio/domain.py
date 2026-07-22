"""Portfolio domain objects."""
from dataclasses import dataclass
from typing import Iterable, Tuple
@dataclass(frozen=True)
class Position:
    instrument_id: str; quantity: float; price: float
    @property
    def market_value(self) -> float: return float(self.quantity*self.price)
@dataclass(frozen=True)
class Portfolio:
    positions: Tuple[Position, ...]
    @classmethod
    def from_iterable(cls, items: Iterable[Position]): return cls(tuple(items))
    @property
    def market_value(self) -> float: return float(sum(p.market_value for p in self.positions))
