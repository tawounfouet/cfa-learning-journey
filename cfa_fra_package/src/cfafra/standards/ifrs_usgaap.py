from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TreatmentComparison:
    topic: str
    ifrs: str
    us_gaap: str
    analyst_impact: str
    cfa_keywords: tuple[str, ...] = ()


COMPARISONS: dict[str, TreatmentComparison] = {
    "inventory_cost_flow": TreatmentComparison(
        topic="Méthodes de valorisation des stocks",
        ifrs="FIFO, coût moyen et identification spécifique sont permis; LIFO est interdit.",
        us_gaap="FIFO, coût moyen, identification spécifique et LIFO sont permis.",
        analyst_impact="En inflation, LIFO tend à produire un coût des ventes plus élevé, un stock et un résultat plus faibles.",
        cfa_keywords=("LIFO", "FIFO", "LIFO reserve"),
    ),
    "inventory_write_down": TreatmentComparison(
        topic="Dépréciation des stocks",
        ifrs="Une reprise est possible lorsque la valeur nette de réalisation se redresse.",
        us_gaap="La reprise d'une dépréciation de stock est généralement interdite.",
        analyst_impact="Les actifs, marges et capitaux propres peuvent diverger après une reprise IFRS.",
        cfa_keywords=("NRV", "reversal"),
    ),
    "ppe_revaluation": TreatmentComparison(
        topic="Réévaluation des immobilisations corporelles",
        ifrs="Le modèle du coût ou de réévaluation peut être choisi par classe d'actifs.",
        us_gaap="La réévaluation à la hausse est généralement interdite pour les actifs détenus à l'usage.",
        analyst_impact="Sous IFRS, une réévaluation augmente l'actif et les capitaux propres et peut réduire ROA/ROE futurs.",
        cfa_keywords=("revaluation model", "OCI"),
    ),
    "long_lived_impairment": TreatmentComparison(
        topic="Dépréciation des actifs durables",
        ifrs="Comparaison avec le montant recouvrable; reprise possible hors goodwill.",
        us_gaap="Test de recouvrabilité généralement fondé sur les flux non actualisés; reprise généralement interdite.",
        analyst_impact="Le moment et le montant des pertes peuvent différer, de même que les amortissements futurs.",
        cfa_keywords=("recoverable amount", "undiscounted cash flows"),
    ),
    "development_costs": TreatmentComparison(
        topic="Recherche et développement",
        ifrs="Recherche passée en charge; développement capitalisé lorsque les critères sont remplis.",
        us_gaap="R&D généralement passée en charge, avec exceptions spécifiques pour certains logiciels.",
        analyst_impact="La capitalisation augmente le résultat, les actifs et le CFO initial, mais crée des amortissements futurs.",
        cfa_keywords=("capitalization", "R&D"),
    ),
    "leases": TreatmentComparison(
        topic="Contrats de location — preneur",
        ifrs="Modèle unique avec actif de droit d'utilisation et dette, hors exemptions.",
        us_gaap="Actif et dette reconnus, mais distinction finance lease / operating lease maintenue pour la charge.",
        analyst_impact="L'EBITDA et le profil temporel des charges peuvent différer.",
        cfa_keywords=("ROU asset", "lease liability"),
    ),
    "cash_flow_classification": TreatmentComparison(
        topic="Classement des intérêts et dividendes dans les flux",
        ifrs="Davantage de choix historiques de classement selon la nature et la politique retenue.",
        us_gaap="Classements plus prescrits; intérêts dans CFO, dividendes payés dans CFF.",
        analyst_impact="Le CFO peut différer sans différence de cash total; l'analyste doit normaliser.",
        cfa_keywords=("CFO", "CFI", "CFF"),
    ),
    "investment_property": TreatmentComparison(
        topic="Immeubles de placement",
        ifrs="Modèle du coût ou de juste valeur possible pour les immeubles de placement.",
        us_gaap="Pas de modèle général équivalent pour une entreprise ordinaire; coût amorti généralement utilisé.",
        analyst_impact="Sous IFRS, les variations de juste valeur peuvent rendre le résultat plus volatil.",
        cfa_keywords=("fair value model", "investment property"),
    ),
    "extraordinary_items": TreatmentComparison(
        topic="Éléments extraordinaires",
        ifrs="Catégorie interdite.",
        us_gaap="Catégorie supprimée; les éléments inhabituels peuvent être présentés séparément sans être extraordinaires.",
        analyst_impact="L'analyste normalise les éléments inhabituels au lieu de s'appuyer sur une catégorie extraordinaire.",
        cfa_keywords=("nonrecurring", "unusual"),
    ),
}


def list_topics() -> list[str]:
    return sorted(COMPARISONS)


def compare_topic(topic: str) -> TreatmentComparison:
    try:
        return COMPARISONS[topic]
    except KeyError as exc:
        raise KeyError(f"Sujet inconnu: {topic}. Disponibles: {', '.join(list_topics())}") from exc
