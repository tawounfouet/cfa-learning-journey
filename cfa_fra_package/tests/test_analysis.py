import pytest

from cfafra.analysis import FinancialAnalyzer, horizontal_analysis, normalize_earnings
from cfafra.datasets import sample_company


def test_horizontal_analysis():
    df = horizontal_analysis({"sales": 120}, {"sales": 100})
    assert df.loc["sales", "percent_change"] == pytest.approx(0.2)


def test_normalize_earnings():
    result = normalize_earnings(120, nonrecurring_gains_pretax=50, tax_rate=0.30)
    assert result.normalized_net_income == 85


def test_full_analyzer_report():
    current, prior = sample_company()
    report = FinancialAnalyzer(current, prior).full_report()
    assert report["current_period"] == "2025"
    assert "ratios" in report
    assert report["reconciliation"]["all_ok"] is True
    assert report["diagnostic"]
