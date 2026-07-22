import numpy as np
import pytest

from cfa_quant.portfolio import minimum_variance_weights


def test_minimum_variance_weights_sum_to_one():
    covariance = np.array([[0.04, 0.01], [0.01, 0.02]])
    weights = minimum_variance_weights(covariance)
    assert weights.sum() == pytest.approx(1.0)
    assert np.all(weights >= -1e-8)
