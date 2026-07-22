import pytest

from cfa_quant.probability import bayes_theorem, expected_value


def test_expected_value():
    assert expected_value([0, 10], [0.25, 0.75]) == pytest.approx(7.5)


def test_bayes():
    assert bayes_theorem(0.01, 0.90, 0.05) == pytest.approx(0.18)
