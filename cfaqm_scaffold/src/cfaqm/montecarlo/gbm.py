"""Geometric Brownian motion."""
import numpy as np
from numpy.typing import NDArray
from cfaqm.core.random import RandomStateLike, check_random_state

def simulate_gbm(initial_price: float, drift: float, volatility: float, *, horizon_years: float=1.0, n_steps: int=252, n_paths: int=1000, random_state: RandomStateLike=None) -> NDArray[np.float64]:
    rng=check_random_state(random_state); dt=horizon_years/n_steps
    z=rng.normal(size=(n_paths,n_steps)); inc=(drift-.5*volatility**2)*dt+volatility*np.sqrt(dt)*z
    paths=initial_price*np.exp(np.cumsum(inc, axis=1))
    return np.concatenate([np.full((n_paths,1), initial_price), paths], axis=1)
