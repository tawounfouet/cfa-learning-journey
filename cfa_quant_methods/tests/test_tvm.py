import pytest

from cfa_quant.tvm import future_value, present_value, perpetuity_present_value


def test_future_and_present_value():
    fv = future_value(1_000, 0.05, 10)
    assert fv == pytest.approx(1_628.894626777442)
    assert present_value(fv, 0.05, 10) == pytest.approx(1_000)


def test_perpetuity():
    assert perpetuity_present_value(100, 0.05) == pytest.approx(2_000)
