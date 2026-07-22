from __future__ import annotations

from dataclasses import asdict, dataclass

from cfafra.quality import assess_reporting_quality
from cfafra.ratios import calculate_ratio_suite
from cfafra.statements import FinancialPeriod, reconcile_period
from cfafra.utils import pct_change


@dataclass
class FinancialAnalyzer:
    current: FinancialPeriod
    prior: FinancialPeriod

    def ratios(self) -> dict[str, float]:
        return calculate_ratio_suite(self.current, self.prior).as_dict()

    def growth(self) -> dict[str, float]:
        ci, pi = self.current.income_statement, self.prior.income_statement
        cb, pb = self.current.balance_sheet, self.prior.balance_sheet
        return {
            "revenue_growth": pct_change(ci.revenue, pi.revenue),
            "gross_profit_growth": pct_change(ci.gross_profit, pi.gross_profit),
            "ebit_growth": pct_change(ci.ebit, pi.ebit),
            "net_income_growth": pct_change(ci.net_income, pi.net_income),
            "assets_growth": pct_change(cb.total_assets, pb.total_assets),
            "debt_growth": pct_change(cb.total_debt, pb.total_debt),
            "equity_growth": pct_change(cb.total_equity, pb.total_equity),
            "receivables_growth": pct_change(cb.accounts_receivable, pb.accounts_receivable),
            "inventory_growth": pct_change(cb.inventory, pb.inventory),
        }

    def diagnostic(self) -> list[str]:
        ratios = self.ratios()
        growth = self.growth()
        messages: list[str] = []
        if growth["revenue_growth"] > 0:
            messages.append(f"Le chiffre d'affaires progresse de {growth['revenue_growth']:.1%}.")
        else:
            messages.append(f"Le chiffre d'affaires recule de {abs(growth['revenue_growth']):.1%}.")
        if ratios["operating_margin"] > 0.15:
            messages.append(f"La marge opérationnelle est solide à {ratios['operating_margin']:.1%}.")
        elif ratios["operating_margin"] > 0:
            messages.append(f"La marge opérationnelle reste positive à {ratios['operating_margin']:.1%}.")
        else:
            messages.append("L'activité opérationnelle est déficitaire.")
        if ratios["cash_conversion"] < 0.75:
            messages.append(f"La conversion du résultat en cash est faible ({ratios['cash_conversion']:.2f}x).")
        else:
            messages.append(f"La conversion du résultat en cash est satisfaisante ({ratios['cash_conversion']:.2f}x).")
        if ratios["interest_coverage"] < 2:
            messages.append("La couverture des intérêts est tendue.")
        elif ratios["interest_coverage"] < 5:
            messages.append("La couverture des intérêts est correcte mais à surveiller.")
        else:
            messages.append("La couverture des intérêts offre une marge de sécurité confortable.")
        if ratios["cash_conversion_cycle"] > 90:
            messages.append(f"Le cycle de conversion du cash est long ({ratios['cash_conversion_cycle']:.0f} jours).")
        elif ratios["cash_conversion_cycle"] > 0:
            messages.append(f"Le cash est immobilisé environ {ratios['cash_conversion_cycle']:.0f} jours dans le cycle d'exploitation.")
        else:
            messages.append("Le cycle d'exploitation finance favorablement la trésorerie.")
        return messages

    def full_report(self) -> dict[str, object]:
        quality = assess_reporting_quality(self.current, self.prior)
        reconciliation = reconcile_period(self.current)
        reconciliation_data = asdict(reconciliation)
        reconciliation_data["all_ok"] = reconciliation.all_ok
        return {
            "current_period": self.current.label,
            "prior_period": self.prior.label,
            "growth": self.growth(),
            "ratios": self.ratios(),
            "reconciliation": reconciliation_data,
            "reporting_quality": {
                "risk_score": quality.risk_score,
                "rating": quality.rating,
                "flags": [asdict(flag) for flag in quality.flags],
            },
            "diagnostic": self.diagnostic(),
        }
