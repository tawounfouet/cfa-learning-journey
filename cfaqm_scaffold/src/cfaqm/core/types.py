"""Shared domain types."""
from dataclasses import dataclass
from typing import NewType, Union
import numpy as np
from numpy.typing import ArrayLike, NDArray
FloatArray = NDArray[np.float64]
Numeric = Union[int, float, np.number]
CurrencyCode = NewType("CurrencyCode", str)

@dataclass(frozen=True)
class Money:
    amount: float
    currency: CurrencyCode = CurrencyCode("EUR")

@dataclass(frozen=True)
class Rate:
    value: float
