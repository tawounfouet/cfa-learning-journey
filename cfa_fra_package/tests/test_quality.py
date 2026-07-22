import pytest

from cfafra.datasets import sample_company
from cfafra.quality import BeneishInputs, accrual_ratio, assess_reporting_quality, beneish_m_score


def test_accrual_ratio():
    assert accrual_ratio(100, 80, 500) == pytest.approx(0.04)


def test_quality_flags_detected():
    current, prior = sample_company()
    assessment = assess_reporting_quality(
        current,
        prior,
        capitalized_costs_current=52,
        capitalized_costs_prior=25,
        nonrecurring_charges_current=24,
        nonrecurring_charges_prior=15,
    )
    codes = {flag.code for flag in assessment.flags}
    assert "LOW_CASH_CONVERSION" in codes
    assert "CAPITALIZATION" in codes
    assert assessment.risk_score > 0


def test_beneish_runs():
    inputs = BeneishInputs(
        sales_t=1200, sales_t1=1000,
        receivables_t=180, receivables_t1=100,
        gross_profit_t=420, gross_profit_t1=400,
        current_assets_t=500, current_assets_t1=400,
        ppe_t=600, ppe_t1=550,
        total_assets_t=1300, total_assets_t1=1100,
        depreciation_t=45, depreciation_t1=50,
        sga_t=220, sga_t1=200,
        total_debt_t=500, total_debt_t1=350,
        income_from_operations_t=150,
        cash_from_operations_t=70,
    )
    result = beneish_m_score(inputs)
    assert isinstance(result.m_score, float)
    assert result.dsri > 1
