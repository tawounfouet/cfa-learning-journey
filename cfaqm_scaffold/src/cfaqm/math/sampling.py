"""Sampling and bootstrap."""
from typing import Callable
import numpy as np
from numpy.typing import ArrayLike, NDArray
from cfaqm.core.random import RandomStateLike, check_random_state
from cfaqm.core.validation import as_float_array

def bootstrap_statistic(values: ArrayLike, statistic: Callable[[NDArray[np.float64]], float], *, n_resamples: int=1000, random_state: RandomStateLike=None) -> NDArray[np.float64]:
    x=as_float_array(values, ndim=1); rng=check_random_state(random_state)
    idx=rng.integers(0, x.size, size=(n_resamples, x.size))
    return np.asarray([statistic(s) for s in x[idx]], dtype=float)
