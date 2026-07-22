import pytest

from cfafra.datasets import sample_company
from cfafra.ratios import calculate_ratio_suite, dupont_three_step
from cfafra.ratios.efficiency import cash_conversion_cycle, estimate_purchases
from cfafra.ratios.liquidity import current_ratio, quick_ratio


def test_basic_liquidity_ratios():
    assert current_ratio(420, 210) == 2
    assert quick_ratio(60, 20, 140, 210) == pytest.approx(220 / 210)


def test_efficiency_helpers():
    assert estimate_purchases(720, 160, 120) == 760
    assert cash_conversion_cycle(71, 36.5, 43.2) == pytest.approx(64.3)


def test_ratio_suite():
    current, prior = sample_company()
    ratios = calculate_ratio_suite(current, prior)
    assert ratios.gross_margin == pytest.approx(0.4)
    assert ratios.operating_margin == pytest.approx(160 / 1200)
    assert ratios.current_ratio == pytest.approx(460 / 250)
    assert ratios.cash_conversion == pytest.approx(60 / 91)
    assert ratios.roe > 0


def test_dupont_identity():
    result = dupont_three_step(105, 1200, 1000, 450)
    assert result.roe == pytest.approx(105 / 450)
