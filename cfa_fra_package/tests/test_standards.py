import pytest

from cfafra.standards import capitalize_development_cost, compare_topic, lifo_to_fifo


def test_lifo_to_fifo_adjustment():
    result = lifo_to_fifo(1000, 1400, 400, 300, 0.30)
    assert result.inventory_fifo == 1400
    assert result.cogs_fifo == 1300
    assert result.net_income_adjustment == 70
    assert result.equity_adjustment == 280


def test_development_capitalization():
    result = capitalize_development_cost(10, 5, age_years=1, tax_rate=0.30)
    assert result.current_amortization == 2
    assert result.net_asset == 8
    assert result.net_income_adjustment == pytest.approx(5.6)


def test_comparison_registry():
    item = compare_topic("inventory_cost_flow")
    assert "LIFO" in item.us_gaap
