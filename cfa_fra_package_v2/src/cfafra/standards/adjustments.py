from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class LifoToFifoAdjustment:
    inventory_fifo: float
    cogs_fifo: float
    pretax_income_adjustment: float
    tax_adjustment: float
    net_income_adjustment: float
    equity_adjustment: float


def lifo_to_fifo(
    inventory_lifo: float,
    cogs_lifo: float,
    ending_lifo_reserve: float,
    beginning_lifo_reserve: float,
    tax_rate: float,
) -> LifoToFifoAdjustment:
    """Convert reported LIFO figures to an approximate FIFO basis."""
    change_in_reserve = ending_lifo_reserve - beginning_lifo_reserve
    pretax_adjustment = change_in_reserve
    tax_adjustment = pretax_adjustment * tax_rate
    net_adjustment = pretax_adjustment - tax_adjustment
    return LifoToFifoAdjustment(
        inventory_fifo=inventory_lifo + ending_lifo_reserve,
        cogs_fifo=cogs_lifo - change_in_reserve,
        pretax_income_adjustment=pretax_adjustment,
        tax_adjustment=tax_adjustment,
        net_income_adjustment=net_adjustment,
        equity_adjustment=ending_lifo_reserve * (1.0 - tax_rate),
    )


@dataclass(frozen=True)
class DevelopmentCapitalizationAdjustment:
    original_expense: float
    capitalized_asset_gross: float
    current_amortization: float
    net_asset: float
    ebit_adjustment: float
    tax_adjustment: float
    net_income_adjustment: float


def capitalize_development_cost(
    expensed_cost: float,
    useful_life_years: int,
    age_years: float = 0.0,
    tax_rate: float = 0.0,
) -> DevelopmentCapitalizationAdjustment:
    if useful_life_years <= 0:
        raise ValueError("La durée d'utilité doit être positive.")
    annual_amortization = expensed_cost / useful_life_years
    accumulated_amortization = annual_amortization * max(age_years, 0.0)
    net_asset = max(expensed_cost - accumulated_amortization, 0.0)
    ebit_adjustment = expensed_cost - annual_amortization
    tax_adjustment = ebit_adjustment * tax_rate
    return DevelopmentCapitalizationAdjustment(
        original_expense=expensed_cost,
        capitalized_asset_gross=expensed_cost,
        current_amortization=annual_amortization,
        net_asset=net_asset,
        ebit_adjustment=ebit_adjustment,
        tax_adjustment=tax_adjustment,
        net_income_adjustment=ebit_adjustment - tax_adjustment,
    )
