from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class IndirectCashFlowBridge:
    net_income: float
    depreciation_amortization: float = 0.0
    impairment_charges: float = 0.0
    stock_compensation: float = 0.0
    deferred_taxes: float = 0.0
    gains_on_asset_sales: float = 0.0
    increase_in_receivables: float = 0.0
    increase_in_inventory: float = 0.0
    increase_in_prepaids: float = 0.0
    increase_in_payables: float = 0.0
    increase_in_accrued_liabilities: float = 0.0
    increase_in_deferred_revenue: float = 0.0
    other_adjustments: float = 0.0

    @property
    def cash_from_operations(self) -> float:
        return (
            self.net_income
            + self.depreciation_amortization
            + self.impairment_charges
            + self.stock_compensation
            + self.deferred_taxes
            - self.gains_on_asset_sales
            - self.increase_in_receivables
            - self.increase_in_inventory
            - self.increase_in_prepaids
            + self.increase_in_payables
            + self.increase_in_accrued_liabilities
            + self.increase_in_deferred_revenue
            + self.other_adjustments
        )

    def bridge(self) -> list[tuple[str, float]]:
        return [
            ("Résultat net", self.net_income),
            ("Amortissements", self.depreciation_amortization),
            ("Dépréciations", self.impairment_charges),
            ("Rémunération en actions", self.stock_compensation),
            ("Impôts différés", self.deferred_taxes),
            ("Gains de cession", -self.gains_on_asset_sales),
            ("Hausse des créances", -self.increase_in_receivables),
            ("Hausse des stocks", -self.increase_in_inventory),
            ("Hausse des charges payées d'avance", -self.increase_in_prepaids),
            ("Hausse des fournisseurs", self.increase_in_payables),
            ("Hausse des charges à payer", self.increase_in_accrued_liabilities),
            ("Hausse des produits différés", self.increase_in_deferred_revenue),
            ("Autres ajustements", self.other_adjustments),
            ("CFO", self.cash_from_operations),
        ]
