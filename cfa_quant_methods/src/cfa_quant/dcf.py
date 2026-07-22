"""Applications Discounted Cash Flow."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
import numpy_financial as npf


def npv(rate: float, cashflows: Sequence[float]) -> float:
    """VAN avec le premier flux daté en t=0."""
    if not cashflows:
        raise ValueError("cashflows ne peut pas être vide")
    initial, *future = cashflows
    return float(initial + npf.npv(rate, future))


def irr(cashflows: Sequence[float]) -> float:
    """Taux de rendement interne."""
    result = npf.irr(cashflows)
    if np.isnan(result):
        raise ValueError("Aucun TRI réel n'a été trouvé")
    return float(result)


def mirr(cashflows: Sequence[float], finance_rate: float, reinvest_rate: float) -> float:
    """Taux de rendement interne modifié."""
    result = npf.mirr(cashflows, finance_rate, reinvest_rate)
    if np.isnan(result):
        raise ValueError("Aucun MIRR réel n'a été trouvé")
    return float(result)


def payback_period(cashflows: Sequence[float]) -> float | None:
    """Délai de récupération non actualisé, avec interpolation linéaire."""
    cumulative = 0.0
    for index, cashflow in enumerate(cashflows):
        previous = cumulative
        cumulative += cashflow
        if cumulative >= 0:
            if index == 0:
                return 0.0
            if cashflow == 0:
                return float(index)
            fraction = -previous / cashflow
            return float(index - 1 + fraction)
    return None


def discounted_payback_period(rate: float, cashflows: Sequence[float]) -> float | None:
    """Délai de récupération après actualisation."""
    discounted = [cf / (1.0 + rate) ** t for t, cf in enumerate(cashflows)]
    return payback_period(discounted)
