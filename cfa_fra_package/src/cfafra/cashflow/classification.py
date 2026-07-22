from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class NormalizedCashFlow:
    cfo: float
    cfi: float
    cff: float


def normalize_cash_flow_classification(
    cfo: float,
    cfi: float,
    cff: float,
    *,
    interest_paid_in_financing: float = 0.0,
    interest_received_in_investing: float = 0.0,
    dividends_received_in_investing: float = 0.0,
    dividends_paid_in_operations: float = 0.0,
) -> NormalizedCashFlow:
    """Normalize toward a US-GAAP-like comparison basis.

    Interest paid/received and dividends received are moved to operating;
    dividends paid are moved to financing.
    """
    normalized_cfo = (
        cfo
        - dividends_paid_in_operations
        + interest_paid_in_financing
        + interest_received_in_investing
        + dividends_received_in_investing
    )
    normalized_cfi = cfi - interest_received_in_investing - dividends_received_in_investing
    normalized_cff = cff - interest_paid_in_financing + dividends_paid_in_operations
    return NormalizedCashFlow(normalized_cfo, normalized_cfi, normalized_cff)
