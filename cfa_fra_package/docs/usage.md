# Guide d'utilisation

## 1. Analyser le cas fourni

```python
from cfafra.datasets import sample_company
from cfafra.analysis import FinancialAnalyzer

current, prior = sample_company()
analyzer = FinancialAnalyzer(current, prior)
print(analyzer.ratios())
print(analyzer.diagnostic())
```

## 2. Enregistrer une écriture

```python
from datetime import date
from cfafra.accounting import JournalEntry

entry = JournalEntry.simple(
    date(2026, 1, 1),
    "Apport des actionnaires",
    debit_account="1000",
    credit_account="3000",
    amount=20_000,
)
```

## 3. Retraiter LIFO vers FIFO

```python
from cfafra.standards import lifo_to_fifo

adjustment = lifo_to_fifo(
    inventory_lifo=1_000,
    cogs_lifo=1_400,
    ending_lifo_reserve=400,
    beginning_lifo_reserve=300,
    tax_rate=0.30,
)
```

## 4. Évaluer la qualité du reporting

```python
from cfafra.quality import assess_reporting_quality

assessment = assess_reporting_quality(current, prior)
for flag in assessment.flags:
    print(flag.title, flag.observation)
```
