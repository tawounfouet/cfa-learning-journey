# CFA FRA Toolkit

Package Python pédagogique consacré à **Financial Reporting & Analysis (FRA)**, conçu dans la continuité de `cfa_quant_methods_package.zip`.

Il couvre le cycle comptable, la lecture des états financiers, les ratios, les comparaisons IFRS/US GAAP, la qualité du reporting, l'earnings management et les principaux retraitements d'analyste.

## Installation

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

## Démonstration rapide

```bash
cfafra demo
cfafra standards
cfafra quality
pytest
```

## Exemple Python

```python
from cfafra.datasets import sample_company
from cfafra.analysis import FinancialAnalyzer

current, prior = sample_company()
report = FinancialAnalyzer(current=current, prior=prior).full_report()
print(report["diagnostic"])
```

## Modules

```text
cfafra
├── accounting   # écritures, journal, grand livre, balance, ajustements, clôture
├── statements   # compte de résultat, bilan, cash-flow, capitaux propres
├── ratios       # liquidité, solvabilité, rentabilité, efficacité, DuPont
├── cashflow     # méthode indirecte, free cash-flow, normalisation
├── standards    # comparaison IFRS / US GAAP et retraitements
├── quality      # accruals, red flags, Beneish M-score, qualité des résultats
├── analysis     # common-size, tendances, diagnostic, normalisation
└── datasets     # cas d'étude reproductibles
```

## Périmètre CFA

Le mapping suit les Study Sessions 7 à 10 du support Wiley CFA Level I 2015 :

- Financial Statement Analysis: An Introduction
- Financial Reporting Mechanics
- Financial Reporting Standards
- Income Statements, Balance Sheets, Cash Flow Statements
- Financial Analysis Techniques
- Inventories, Long-Lived Assets, Income Taxes, Non-Current Liabilities
- Financial Reporting Quality
- Financial Statement Analysis: Applications

## Avertissement

Ce projet est un outil d'apprentissage. Il ne remplace ni les textes normatifs IFRS/US GAAP à jour, ni un avis comptable, juridique, fiscal ou d'audit.
