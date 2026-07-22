"""Random-state normalization."""
from typing import Optional, Union
import numpy as np
RandomStateLike = Optional[Union[int, np.random.Generator]]
def check_random_state(random_state: RandomStateLike = None) -> np.random.Generator:
    return random_state if isinstance(random_state, np.random.Generator) else np.random.default_rng(random_state)
