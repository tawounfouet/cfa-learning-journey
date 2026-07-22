from __future__ import annotations

from dataclasses import dataclass
from enum import IntEnum

from cfafra.ratios.efficiency import days_inventory_on_hand, days_sales_outstanding
from cfafra.statements.models import FinancialPeriod
from cfafra.utils import average, clamp, pct_change


class Severity(IntEnum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3


@dataclass(frozen=True)
class RedFlag:
    code: str
    title: str
    severity: Severity
    observation: str
    possible_explanations: tuple[str, ...]


@dataclass(frozen=True)
class ReportingQualityAssessment:
    flags: tuple[RedFlag, ...]
    risk_score: float
    rating: str

    @property
    def high_severity_count(self) -> int:
        return sum(flag.severity == Severity.HIGH for flag in self.flags)


def _rating(score: float) -> str:
    if score < 20:
        return "faible"
    if score < 45:
        return "modéré"
    if score < 70:
        return "élevé"
    return "très élevé"


def assess_reporting_quality(
    current: FinancialPeriod,
    prior: FinancialPeriod,
    *,
    capitalized_costs_current: float = 0.0,
    capitalized_costs_prior: float = 0.0,
    nonrecurring_charges_current: float = 0.0,
    nonrecurring_charges_prior: float = 0.0,
) -> ReportingQualityAssessment:
    ci, cb, cc = current.income_statement, current.balance_sheet, current.cash_flow_statement
    pi, pb = prior.income_statement, prior.balance_sheet
    flags: list[RedFlag] = []

    sales_growth = pct_change(ci.revenue, pi.revenue)
    receivables_growth = pct_change(cb.accounts_receivable, pb.accounts_receivable)
    inventory_growth = pct_change(cb.inventory, pb.inventory)

    if receivables_growth - sales_growth > 0.15:
        flags.append(RedFlag(
            "AR_GROWTH",
            "Créances plus rapides que les ventes",
            Severity.HIGH if receivables_growth - sales_growth > 0.30 else Severity.MEDIUM,
            f"Ventes {sales_growth:.1%}, créances {receivables_growth:.1%}.",
            ("conditions de paiement assouplies", "recouvrement plus lent", "reconnaissance de revenus agressive"),
        ))

    if inventory_growth - sales_growth > 0.15:
        flags.append(RedFlag(
            "INV_GROWTH",
            "Stocks plus rapides que les ventes",
            Severity.HIGH if inventory_growth - sales_growth > 0.30 else Severity.MEDIUM,
            f"Ventes {sales_growth:.1%}, stocks {inventory_growth:.1%}.",
            ("surproduction", "ralentissement de la demande", "obsolescence insuffisamment provisionnée"),
        ))

    conversion = cc.cash_from_operations / ci.net_income if ci.net_income else float("nan")
    prior_conversion = prior.cash_flow_statement.cash_from_operations / pi.net_income if pi.net_income else float("nan")
    if conversion < 0.75:
        flags.append(RedFlag(
            "LOW_CASH_CONVERSION",
            "Faible conversion du résultat en cash",
            Severity.HIGH if conversion < 0.50 else Severity.MEDIUM,
            f"CFO/résultat net = {conversion:.2f} contre {prior_conversion:.2f} précédemment.",
            ("hausse du BFR", "accruals élevés", "revenus non encaissés", "charges capitalisées"),
        ))

    avg_ar = average(pb.accounts_receivable, cb.accounts_receivable)
    avg_inv = average(pb.inventory, cb.inventory)
    dso_current = days_sales_outstanding(ci.revenue, avg_ar)
    dso_prior_proxy = days_sales_outstanding(pi.revenue, pb.accounts_receivable)
    dio_current = days_inventory_on_hand(ci.cost_of_goods_sold, avg_inv)
    dio_prior_proxy = days_inventory_on_hand(pi.cost_of_goods_sold, pb.inventory)
    if dso_current - dso_prior_proxy > 10:
        flags.append(RedFlag("DSO_RISE", "Allongement du délai client", Severity.MEDIUM, f"DSO estimé {dso_current:.1f} jours contre {dso_prior_proxy:.1f}.", ("qualité des créances", "channel stuffing", "clients fragiles")))
    if dio_current - dio_prior_proxy > 15:
        flags.append(RedFlag("DIO_RISE", "Allongement du stockage", Severity.MEDIUM, f"DIO estimé {dio_current:.1f} jours contre {dio_prior_proxy:.1f}.", ("surstock", "obsolescence", "surproduction")))

    if capitalized_costs_prior > 0 and capitalized_costs_current / capitalized_costs_prior > 1.5:
        flags.append(RedFlag("CAPITALIZATION", "Hausse rapide des coûts capitalisés", Severity.HIGH, f"Coûts capitalisés: {capitalized_costs_prior:.1f} → {capitalized_costs_current:.1f}.", ("investissement légitime", "dépenses d'exploitation différées", "politique comptable plus agressive")))

    if nonrecurring_charges_current > 0 and nonrecurring_charges_prior > 0:
        flags.append(RedFlag("RECURRING_NONRECURRING", "Charges dites non récurrentes répétées", Severity.MEDIUM, f"Présentes sur deux périodes: {nonrecurring_charges_prior:.1f} puis {nonrecurring_charges_current:.1f}.", ("restructuration permanente", "mesure non-GAAP agressive")))

    goodwill_ratio = cb.goodwill / cb.total_assets if cb.total_assets else 0.0
    if goodwill_ratio > 0.30:
        flags.append(RedFlag("GOODWILL", "Goodwill élevé", Severity.MEDIUM, f"Goodwill = {goodwill_ratio:.1%} de l'actif.", ("croissance externe", "risque de dépréciation", "surpaiement d'acquisitions")))

    points = sum(int(flag.severity) * 8 for flag in flags)
    score = clamp(points, 0.0, 100.0)
    return ReportingQualityAssessment(tuple(flags), score, _rating(score))
