import pytest

from cfa_quant.dcf import npv


def test_npv_includes_t0():
    result = npv(0.10, [-1_000, 600, 600])
    expected = -1_000 + 600 / 1.1 + 600 / 1.1**2
    assert result == pytest.approx(expected)
