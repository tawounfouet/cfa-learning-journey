# CFA Quant Methods --- Document de conception

**Version :** 0.1.0\
**Objectif :** Définir l'architecture fonctionnelle et technique du
package Python `cfa_quant_methods`, conçu comme un pont entre le
programme **CFA Level I -- Quantitative Methods** et la finance
quantitative moderne.

------------------------------------------------------------------------

# 1. Vision

Le package poursuit trois objectifs :

-   fournir une implémentation Python propre des principaux concepts du
    CFA ;
-   montrer leur application en finance quantitative moderne ;
-   servir de socle pour des développements futurs (pricing, risk,
    optimisation, IA).

``` text
           CFA Level I
                 │
                 ▼
      Quantitative Methods
                 │
      ┌──────────┴──────────┐
      ▼                     ▼
 Fondements           Implémentation Python
 mathématiques        NumPy / pandas / SciPy
      │                     │
      └──────────┬──────────┘
                 ▼
      Finance Quantitative
                 │
      Monte Carlo • Risk
      Portfolio • ML
```

------------------------------------------------------------------------

# 2. Architecture

``` text
cfa_quant_methods
│
├── src/cfa_quant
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
│
├── examples
├── tests
└── docs
```

------------------------------------------------------------------------

# 3. Responsabilités des modules

  Module          Responsabilité                            Écosystème
  --------------- ----------------------------------------- ----------------------
  tvm             Capitalisation, actualisation, annuités   numpy-financial
  dcf             VAN, TRI, MIRR                            numpy-financial
  statistics      Rendements, volatilité, corrélations      pandas, NumPy
  probability     Bayes, espérance, variance                NumPy
  distributions   Lois statistiques                         SciPy
  sampling        Bootstrap, IC                             SciPy
  hypothesis      Tests statistiques                        SciPy
  regression      OLS, CAPM                                 statsmodels, sklearn
  monte_carlo     Simulation GBM                            NumPy
  risk            VaR, CVaR, Drawdown                       pandas
  portfolio       Optimisation                              SciPy Optimize
  technical       SMA, EMA, RSI, MACD                       pandas
  ml              Pipeline de classification                scikit-learn

------------------------------------------------------------------------

# 4. Dépendances

-   NumPy
-   pandas
-   SciPy
-   numpy-financial
-   statsmodels
-   scikit-learn
-   matplotlib

------------------------------------------------------------------------

# 5. Correspondance CFA ↔ Python

  CFA                      Implémentation
  ------------------------ ------------------
  Time Value of Money      tvm.py
  Discounted Cash Flow     dcf.py
  Descriptive Statistics   statistics.py
  Probability              probability.py
  Distributions            distributions.py
  Sampling                 sampling.py
  Hypothesis Testing       hypothesis.py
  Regression               regression.py
  Monte Carlo              monte_carlo.py
  Portfolio Management     portfolio.py
  Technical Analysis       technical.py
  Machine Learning         ml.py

------------------------------------------------------------------------

# 6. Flux conceptuel

``` text
Marchés
   │
   ▼
Collecte (pandas)
   │
   ▼
Statistiques
   │
   ▼
Probabilités
   │
   ▼
Régression
   │
   ▼
Monte Carlo
   │
   ▼
Mesure du risque
   │
   ▼
Optimisation de portefeuille
   │
   ▼
Décision d'investissement
```

------------------------------------------------------------------------

# 7. Qualité logicielle

-   Typage Python
-   Fonctions pures lorsque possible
-   Tests unitaires `pytest`
-   Validation des paramètres
-   Documentation intégrée (docstrings)

------------------------------------------------------------------------

# 8. Roadmap

## v0.2

-   Black-Scholes
-   Arbres binomiaux
-   Courbes de taux

## v0.3

-   Optimisation Black-Litterman
-   Risk Parity
-   Factor Investing

## v0.4

-   Backtesting vectorisé
-   Event studies
-   Performance attribution

## v1.0

-   Librairie complète de finance quantitative compatible avec le
    programme CFA Level I et Level II.

------------------------------------------------------------------------

# 9. Positionnement

Ce projet est pensé comme une **bibliothèque pédagogique et
professionnelle** :

``` text
CFA
 │
 ▼
Python scientifique
 │
 ▼
Finance quantitative
 │
 ▼
Risk Management
 │
 ▼
Portfolio Management
 │
 ▼
Machine Learning
 │
 ▼
IA appliquée à la finance
```

À terme, ce package peut devenir le noyau d'une plateforme plus large
intégrant pricing, optimisation, data engineering financier, recherche
quantitative et agents IA spécialisés.
