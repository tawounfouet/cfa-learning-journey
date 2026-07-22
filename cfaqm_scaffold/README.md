# cfaqm

Ossature initiale d'une bibliothèque open source de finance quantitative reliant le
curriculum CFA à NumPy, pandas, SciPy, statsmodels, scikit-learn, Monte Carlo,
gestion des risques, portefeuille, ML et backtesting.

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

## Structure

Le code suit une disposition `src/` ; l'arborescence demandée se trouve sous
`src/cfaqm/`. Les modules contiennent des contrats, des objets de domaine et quelques
implémentations minimales destinées à stabiliser la future API publique.
