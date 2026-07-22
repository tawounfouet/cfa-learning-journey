# CFA Quant Methods

Package Python pédagogique reliant les notions de **Quantitative Methods du CFA Level I**
à des applications de finance quantitative moderne.

## Concepts couverts

- Valeur temps de l'argent : capitalisation, actualisation, annuités, perpétuités
- DCF : VAN, TRI, MIRR, délai de récupération
- Statistiques descriptives : moyenne, variance, volatilité, asymétrie, kurtosis
- Probabilités : probabilités conditionnelles, Bayes, espérance et variance
- Distributions : normale, lognormale, Student, chi-deux
- Échantillonnage et intervalles de confiance
- Tests d'hypothèses
- Régression, CAPM et estimation du bêta
- Simulation Monte Carlo et mouvement brownien géométrique
- Mesures de risque : VaR, CVaR, drawdown
- Gestion de portefeuille : rendement, covariance, portefeuille de variance minimale,
  maximum de Sharpe et frontière efficiente
- Indicateurs simples d'analyse technique
- Pipeline de machine learning appliqué aux rendements

## Installation

```bash
python -m venv .venv
source .venv/bin/activate   # Windows : .venv\Scripts\activate
pip install -e .
```

Pour les outils de développement :

```bash
pip install -e ".[dev]"
pytest
```

## Exemple rapide

```python
import pandas as pd

from cfa_quant.tvm import future_value
from cfa_quant.risk import historical_var
from cfa_quant.portfolio import portfolio_performance

fv = future_value(1_000, rate=0.05, periods=10)
print(fv)

returns = pd.Series([0.01, -0.02, 0.015, 0.005, -0.01])
print(historical_var(returns, confidence=0.95))

weights = [0.6, 0.4]
mean_returns = [0.08, 0.04]
covariance = [[0.04, 0.01], [0.01, 0.02]]

print(portfolio_performance(weights, mean_returns, covariance))
```

## Arborescence

```text
cfa_quant_methods/
├── pyproject.toml
├── README.md
├── src/cfa_quant/
│   ├── tvm.py
│   ├── dcf.py
│   ├── statistics.py
│   ├── probability.py
│   ├── distributions.py
│   ├── sampling.py
│   ├── hypothesis.py
│   ├── regression.py
│   ├── monte_carlo.py
│   ├── risk.py
│   ├── portfolio.py
│   ├── technical.py
│   └── ml.py
├── examples/
└── tests/
```

## Positionnement pédagogique

Le package est conçu comme un pont entre :

```text
CFA Level I
    ↓
Statistiques et probabilités
    ↓
Python / NumPy / pandas / SciPy
    ↓
Monte Carlo / Risk / Portfolio
    ↓
Machine Learning appliqué à la finance
```

Il s'agit d'un projet pédagogique, et non d'un moteur de trading ou d'un outil de conseil
financier.
