"""Shared validation utilities."""
from typing import Optional
import numpy as np
from numpy.typing import ArrayLike, NDArray

def as_float_array(values: ArrayLike, *, ndim: Optional[int] = None, name: str = "values") -> NDArray[np.float64]:
    array = np.asarray(values, dtype=float)
    if array.size == 0: raise ValueError(f"{name} must not be empty")
    if ndim is not None and array.ndim != ndim: raise ValueError(f"{name} must have ndim={ndim}")
    if not np.all(np.isfinite(array)): raise ValueError(f"{name} must contain finite values")
    return array

def validate_confidence_level(value: float) -> float:
    value = float(value)
    if not 0.0 < value < 1.0: raise ValueError("confidence level must be in (0, 1)")
    return value
