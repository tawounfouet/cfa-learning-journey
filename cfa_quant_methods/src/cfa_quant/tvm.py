"""Valeur temps de l'argent."""

from __future__ import annotations

import numpy_financial as npf


def future_value(present_value: float, rate: float, periods: int) -> float:
    """Calcule la valeur future d'un capital unique."""
    if periods < 0:
        raise ValueError("periods doit être positif ou nul")
    return float(present_value * (1.0 + rate) ** periods)


def present_value(future_value_: float, rate: float, periods: int) -> float:
    """Calcule la valeur actuelle d'un capital futur."""
    if periods < 0:
        raise ValueError("periods doit être positif ou nul")
    return float(future_value_ / (1.0 + rate) ** periods)


def annuity_present_value(payment: float, rate: float, periods: int, due: bool = False) -> float:
    """Valeur actuelle d'une annuité constante."""
    when = "begin" if due else "end"
    return float(-npf.pv(rate, periods, payment, when=when))


def annuity_future_value(payment: float, rate: float, periods: int, due: bool = False) -> float:
    """Valeur future d'une annuité constante."""
    when = "begin" if due else "end"
    return float(-npf.fv(rate, periods, payment, 0.0, when=when))


def perpetuity_present_value(payment: float, rate: float, growth: float = 0.0) -> float:
    """Valeur actuelle d'une perpétuité simple ou croissante."""
    if rate <= growth:
        raise ValueError("rate doit être strictement supérieur à growth")
    return float(payment / (rate - growth))


def effective_annual_rate(nominal_rate: float, compounds_per_year: int) -> float:
    """Convertit un taux nominal en taux annuel effectif."""
    if compounds_per_year <= 0:
        raise ValueError("compounds_per_year doit être strictement positif")
    return float((1.0 + nominal_rate / compounds_per_year) ** compounds_per_year - 1.0)
