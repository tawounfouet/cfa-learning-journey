import pytest

from cfa_quant.risk import historical_var, maximum_drawdown


def test_historical_var():
    returns = [-0.10, -0.05, 0.0, 0.02, 0.03]
    assert historical_var(returns, confidence=0.80) == pytest.approx(0.06)


def test_maximum_drawdown_is_negative():
    assert maximum_drawdown([0.10, -0.20, 0.05]) < 0
