import pytest

from cfafra.cashflow import IndirectCashFlowBridge, fcfe, fcff, normalize_cash_flow_classification


def test_indirect_bridge():
    bridge = IndirectCashFlowBridge(
        net_income=100,
        depreciation_amortization=30,
        increase_in_receivables=40,
        increase_in_inventory=20,
        increase_in_payables=15,
    )
    assert bridge.cash_from_operations == 85


def test_free_cash_flows():
    assert fcff(100, 20, 0.30, 50) == 64
    assert fcfe(100, 50, 10) == 60


def test_classification_normalization():
    normalized = normalize_cash_flow_classification(
        100, -50, 20,
        interest_paid_in_financing=10,
        interest_received_in_investing=2,
        dividends_paid_in_operations=5,
    )
    assert normalized.cfo == 107
    assert normalized.cfi == -52
    assert normalized.cff == 15
