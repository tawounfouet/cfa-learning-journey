"""Applications Discounted Cash Flow (version Python pur sans dépendance externe)."""

from __future__ import annotations

from collections.abc import Sequence
import math


def npv(rate: float, cashflows: Sequence[float]) -> float:
    """VAN avec le premier flux daté en t=0 (conforme au programme du CFA)."""
    if not cashflows:
        raise ValueError("cashflows ne peut pas être vide")
    return float(sum(cf / (1.0 + rate) ** t for t, cf in enumerate(cashflows)))


def irr(cashflows: Sequence[float]) -> float:
    """Taux de rendement interne (TRI) via Newton-Raphson et Sécante."""
    positives = [cf for cf in cashflows if cf > 0]
    negatives = [cf for cf in cashflows if cf < 0]
    if not positives or not negatives:
        raise ValueError("Aucun TRI réel n'a été trouvé")
    
    # Méthode Newton-Raphson
    r = 0.1
    for _ in range(100):
        val = 0.0
        deriv = 0.0
        for t, cf in enumerate(cashflows):
            factor = (1.0 + r) ** t
            val += cf / factor
            if t > 0:
                deriv -= t * cf / (factor * (1.0 + r))
        if deriv == 0:
            break
        r_next = r - val / deriv
        if abs(r_next - r) < 1e-12:
            return float(r_next)
        r = r_next
    
    # Fallback : Méthode de la Sécante
    r0, r1 = 0.0, 0.2
    f0 = sum(cf / (1.0 + r0) ** t for t, cf in enumerate(cashflows))
    f1 = sum(cf / (1.0 + r1) ** t for t, cf in enumerate(cashflows))
    for _ in range(100):
        if abs(f1 - f0) < 1e-15:
            break
        r_next = r1 - f1 * (r1 - r0) / (f1 - f0)
        if abs(r_next - r1) < 1e-12:
            return float(r_next)
        r0, r1 = r1, r_next
        f0 = f1
        f1 = sum(cf / (1.0 + r1) ** t for t, cf in enumerate(cashflows))
        
    raise ValueError("Aucun TRI réel n'a été trouvé")


def mirr(cashflows: Sequence[float], finance_rate: float, reinvest_rate: float) -> float:
    """Taux de rendement interne modifié (TRIM / MIRR)."""
    n = len(cashflows)
    if n < 2:
        raise ValueError("Le calcul du MIRR requiert au moins 2 périodes")
    
    positives = [cf if cf > 0 else 0.0 for cf in cashflows]
    negatives = [cf if cf < 0 else 0.0 for cf in cashflows]
    
    pv_neg = sum(neg / (1.0 + finance_rate) ** t for t, neg in enumerate(negatives))
    fv_pos = sum(pos * (1.0 + reinvest_rate) ** (n - 1 - t) for t, pos in enumerate(positives))
    
    if pv_neg == 0:
        raise ValueError("Aucun MIRR réel n'a été trouvé")
        
    result = (-fv_pos / pv_neg) ** (1.0 / (n - 1)) - 1.0
    if math.isnan(result):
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
