import pytest

from cfafra.datasets import sample_company
from cfafra.statements import reconcile_period


def test_income_statement_derived_values():
    current, _ = sample_company()
    income = current.income_statement
    assert income.gross_profit == 480
    assert income.ebitda == 210
    assert income.ebit == 160
    assert income.earnings_before_tax == 130
    assert income.net_income == 91
    assert income.basic_eps == pytest.approx(91 / 105)


def test_balance_sheet_balances():
    current, prior = sample_company()
    assert current.balance_sheet.total_assets == 1250
    assert current.balance_sheet.total_liabilities == 700
    assert current.balance_sheet.total_equity == 550
    assert current.balance_sheet.validate()
    assert prior.balance_sheet.validate()


def test_cash_flow_reconciles_to_cash():
    current, prior = sample_company()
    assert current.cash_flow_statement.ending_cash == 100
    assert prior.cash_flow_statement.ending_cash == 80
    assert reconcile_period(current).all_ok
    assert reconcile_period(prior).all_ok
