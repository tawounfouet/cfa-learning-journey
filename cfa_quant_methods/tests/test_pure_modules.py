import pytest

from cfa_quant.tvm_pure import (
    future_value,
    present_value,
    annuity_present_value,
    annuity_future_value,
    perpetuity_present_value,
    effective_annual_rate,
)
from cfa_quant.dcf_pure import (
    npv,
    irr,
    mirr,
    payback_period,
    discounted_payback_period,
)
from cfa_quant.probability_pure import (
    conditional_probability,
    bayes_theorem,
    expected_value as p_expected_value,
    variance as p_variance,
    total_probability,
)
from cfa_quant.statistics_pure import (
    arithmetic_mean,
    geometric_mean,
    annualized_return,
    annualized_volatility,
    descriptive_summary,
    covariance,
    correlation,
    covariance_matrix,
    correlation_matrix,
)


def test_tvm_pure_future_and_present_value():
    fv = future_value(1_000, 0.05, 10)
    assert fv == pytest.approx(1_628.894626777442)
    assert present_value(fv, 0.05, 10) == pytest.approx(1_000)


def test_tvm_pure_annuity():
    # Ordinary annuity (payment at the end of period)
    apv = annuity_present_value(100, 0.05, 10, due=False)
    assert apv == pytest.approx(772.1734929184818)
    
    afv = annuity_future_value(100, 0.05, 10, due=False)
    assert afv == pytest.approx(1257.789253554884)

    # Annuity due (payment at the beginning of period)
    apv_due = annuity_present_value(100, 0.05, 10, due=True)
    assert apv_due == pytest.approx(810.7821675644059)
    
    afv_due = annuity_future_value(100, 0.05, 10, due=True)
    assert afv_due == pytest.approx(1320.6787162326282)

    # Zero interest rate case
    assert annuity_present_value(100, 0.0, 10) == 1000.0
    assert annuity_future_value(100, 0.0, 10) == 1000.0


def test_tvm_pure_perpetuity():
    assert perpetuity_present_value(100, 0.05) == pytest.approx(2_000)
    assert perpetuity_present_value(100, 0.05, 0.02) == pytest.approx(100 / 0.03)


def test_tvm_pure_effective_rate():
    assert effective_annual_rate(0.08, 4) == pytest.approx(0.08243216)


def test_dcf_pure_npv():
    # Verify the NPV matches standard CFA expectations (t=0 discounted at t^0)
    result = npv(0.10, [-1_000, 600, 600])
    expected = -1_000 + 600 / 1.1 + 600 / 1.1**2
    assert result == pytest.approx(expected)


def test_dcf_pure_irr():
    cfs = [-1_000, 300, 400, 500]
    # NPV at IRR should be zero
    rate = irr(cfs)
    assert npv(rate, cfs) == pytest.approx(0.0, abs=1e-9)


def test_dcf_pure_mirr():
    cfs = [-1_000, 300, 400, 500]
    rate = mirr(cfs, 0.05, 0.08)
    assert rate == pytest.approx(0.08630965894549547)


def test_dcf_pure_payback():
    cfs = [-100, 40, 40, 40, 40]
    assert payback_period(cfs) == pytest.approx(2.5)
    assert discounted_payback_period(0.10, cfs) == pytest.approx(3.019253019253019)


def test_probability_pure():
    assert conditional_probability(0.15, 0.50) == 0.30
    assert bayes_theorem(0.01, 0.90, 0.05) == pytest.approx(0.18)
    
    outcomes = [10, 20, 30]
    probs = [0.2, 0.5, 0.3]
    mu = p_expected_value(outcomes, probs)
    assert mu == pytest.approx(21.0)
    assert p_variance(outcomes, probs) == pytest.approx(49.0)
    
    conditionals = [0.8, 0.4]
    priors = [0.3, 0.7]
    assert total_probability(conditionals, priors) == pytest.approx(0.52)


def test_statistics_pure():
    vals = [10.0, 20.0, 30.0, 40.0]
    assert arithmetic_mean(vals) == pytest.approx(25.0)
    
    rets = [0.10, -0.05, 0.20]
    assert geometric_mean(rets) == pytest.approx(0.07836515339093575)
    assert annualized_return(rets, periods_per_year=12) == pytest.approx(1.4728065702559983)
    assert annualized_volatility(rets, periods_per_year=12) == pytest.approx(0.43588989435406733)


    summary = descriptive_summary(vals)
    assert summary["count"] == 4.0
    assert summary["mean"] == 25.0
    assert summary["median"] == 25.0
    assert summary["min"] == 10.0
    assert summary["max"] == 40.0
    assert summary["variance"] == pytest.approx(166.6666667)
    assert summary["std"] == pytest.approx(12.909944)
    # Check that skewness and kurtosis can run without raising errors
    assert isinstance(summary["skewness"], float)
    assert isinstance(summary["kurtosis_excess"], float)
    
    x = [1, 2, 3, 4]
    y = [2, 4, 6, 8]
    assert covariance(x, y) == pytest.approx(3.333333)
    assert correlation(x, y) == pytest.approx(1.0)
    
    data = {"x": x, "y": y}
    cov_m = covariance_matrix(data)
    corr_m = correlation_matrix(data)
    assert cov_m["x"]["y"] == pytest.approx(3.333333)
    assert corr_m["x"]["y"] == pytest.approx(1.0)

