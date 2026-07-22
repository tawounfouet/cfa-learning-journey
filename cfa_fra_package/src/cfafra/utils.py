from __future__ import annotations

from math import isfinite
from typing import Iterable


def safe_divide(numerator: float, denominator: float, *, default: float = float("nan")) -> float:
    """Divide safely and return ``default`` when denominator is zero."""
    if denominator == 0:
        return default
    return numerator / denominator


def average(beginning: float, ending: float) -> float:
    return (beginning + ending) / 2.0


def pct_change(current: float, prior: float) -> float:
    return safe_divide(current - prior, prior)


def clamp(value: float, lower: float, upper: float) -> float:
    return max(lower, min(upper, value))


def finite_values(values: Iterable[float]) -> list[float]:
    return [value for value in values if isfinite(value)]
