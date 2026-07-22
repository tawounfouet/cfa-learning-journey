# Spécification de Référence pour CFA Quant Methods (v2 - Augmentée)

## Résumé Exécutif

Le projet **CFA Quant Methods** est conçu à la fois comme une **bibliothèque pédagogique de référence** pour le programme CFA (Level I) et comme une **suite d'outils quantitatifs scientifiques** alignée sur les standards industriels de `scikit-learn`.

Cette version augmentée (v2) enrichit la spécification initiale en intégrant les retours d'expérience et analyses d'ingénierie récents :
1. **Contrat à Triple Niveau (Triple API)** : 
   - **Niveau 0 (Pure Python / Standard Library)** : Modules autonomes zéro-dépendance (`tvm_pure`, `dcf_pure`, `probability_pure`, `statistics_pure`) pour la transparence algorithmique, l'auto-suffisance et la conformité stricte aux équations de l'examen CFA.
   - **Niveau 1 (API Fonctionnelle Vectorisée)** : Primitives calculatoires haut débit basées sur NumPy, SciPy et pandas.
   - **Niveau 2 (API Orientée Estimateurs)** : Composants composables purs `scikit-learn` (`fit`, `transform`, `predict`, `check_estimator`) pour les pipelines de data science et de machine learning financier.
2. **Correction des Décalages de Dépendances Tierces** : Élimination des pièges d'indexation (notamment le changement d'indexation $t=0$ vs $t=1$ sur la VAN dans les bibliothèques externes comme `numpy-financial`) grâce au socle pur.
3. **Trajectoire d'Exécution Pragmatisée** : Distinction entre le **MVP Pédagogique Rapide** (1 à 2 personne-mois, axé sur la maîtrise du CFA et les tests d'équivalence) et la **Vision Produit Industrielle v1.0** (26 à 34 personne-mois, ciblant une distribution globale PyPI / Conda-Forge).
4. **Cible Python Modérée (SPEC 0)** : Repositionnement du socle sur **Python 3.11+** (au lieu de maintenir Python 3.9 en fin de vie), en phase avec les dernières branches majeures de NumPy 2.x, SciPy 1.14+ et scikit-learn 1.5+.

---

## Sommaire Détaillé

- [1. Positionnement et Alignement Stratégique](#1-positionnement-et-alignement-stratégique)
- [2. Architecture à Triple Niveau d'API](#2-architecture-à-triple-niveau-dapi)
- [3. Le Socle Pure Python : Raison d'Être et Bénéfices](#3-le-socle-pure-python--raison-dêtre-et-bénéfices)
- [4. Ontologie et Architecture Hexagonale (DDD)](#4-ontologie-et-architecture-hexagonale-ddd)
- [5. Cartographie Modulaire et Signatures](#5-cartographie-modulaire-et-signatures)
- [6. Qualité, Performance, Sécurité et CI/CD](#6-qualité-performance-sécurité-et-cicd)
- [7. Plan d'Exécution Phasé (Pragmatique vs Industriel)](#7-plan-dexécution-phasé-pragmatique-vs-industriel)
- [8. Annexes et Squelettes de Code](#8-annexes-et-squelettes-de-code)

---

## 1. Positionnement et Alignement Stratégique

### 1.1 Cadre CFA Level I et Pédagogie
Le programme CFA Level I consacre une part majeure des *Quantitative Methods* aux notions de valeur temps de l'argent (TVM), d'actualisation de flux (DCF), de statistiques descriptives, de lois de probabilité, de tests d'hypothèses et d'introduction à la simulation et aux modèles factoriels (CAPM).

La bibliothèque répond à un double enjeu :
* **Pédagogique** : Permettre au candidat ou à l'analyste de voir exactement l'équation mathématique exécutée sans l'effet "boîte noire" des frameworks C compilés.
* **Opérationnel** : Fournir au Data Scientist/Quant Engineer des briques composables intégrables dans des workflows de backtesting et de Machine Learning.

### 1.2 Benchmark de l'Écosystème
| Bibliothèque | Alignement CFA | Dépendances C | Style d'API | Rôle dans CFA QM |
|---|---|---|---|---|
| **CFA QM Pure** | 100 % Stricte | Aucune (Stdlib) | Fonctionnel clair | Socle d'apprentissage et de validation |
| **CFA QM Scientific** | 100 % Avancée | NumPy / SciPy / pandas | Fonctionnel vectorisé | Calculs de masse & tableaux |
| **CFA QM Estimators** | Applicative | scikit-learn / statsmodels | Scikit-like (`fit/transform`) | Pipelines ML & Recherche |
| *QuantLib* | Couverture marché | Fort (C++) | C++ Wrappers | Hors périmètre (trop complexe pour CFA L1) |
| *PyPortfolioOpt* | Portefeuille | C / CVXPY | Scikit-like | Référence pour le module `portfolio` |

---

## 2. Architecture à Triple Niveau d'API

Pour concilier simplicité d'apprentissage et puissance industrielle, l'API publique s'articule autour de 3 couches étanches :

```mermaid
flowchart TD
    subgraph Layer0 [Niveau 0 : Socle Pure Python - Standard Lib]
        TVM_P[tvm_pure]
        DCF_P[dcf_pure]
        PROB_P[probability_pure]
        STAT_P[statistics_pure]
    end

    subgraph Layer1 [Niveau 1 : API Fonctionnelle Vectorisée]
        MATH_V[cfaqm.math]
        FIN_V[cfaqm.financial]
        RISK_V[cfaqm.risk]
    end

    subgraph Layer2 [Niveau 2 : API Estimateurs Scikit-Like]
        CAPM_E[CAPMRegressor]
        MVO_E[MeanVarianceOptimizer]
        VAR_E[HistoricalVaREstimator]
        PIPE[Sklearn Pipelines]
    end

    Layer0 -->|Briques de calcul déterministes| Layer1
    Layer1 -->|Primitives vectorisées| Layer2
```

1. **Layer 0 (`*_pure.py`)** : Fonctions en Python pur (bibliothèque standard `math`, `collections`). Réponse zéro-dépendance idéale pour les tests unitaires fondamentaux et l'explication pas-à-pas des cours CFA.
2. **Layer 1 (`cfaqm.financial`, `cfaqm.math`)** : API fonctionnelle s'appuyant sur NumPy/SciPy/pandas pour traiter des matrices de rendements et des séries temporelles à haute vitesse.
3. **Layer 2 (`cfaqm.models`, `cfaqm.portfolio`, `cfaqm.ml`)** : Estimateurs et Transformers conformes aux règles de `scikit-learn` (`BaseEstimator`, `TransformerMixin`), permettant l'utilisation de `Pipeline` et `GridSearchCV`.

---

## 3. Le Socle Pure Python : Raison d'Être et Bénéfices

### 3.1 Pourquoi le Pure Python est Indispensable dans un Projet CFA

Lors de l'analyse des wrappers externes (tels que `numpy-financial`), une faille majeure a été mise en évidence : **le changement de comportement des bibliothèques tierces au fil des versions**.

#### Étude de cas : Le piège de l'indexation de la VAN (NPV)
* Dans les versions historiques de NumPy (`np.npv`), le tableau de cash-flows transmis était supposé commencer à $t=1$, actualisant le premier élément par $(1+r)^1$.
* Dans les versions récentes de `numpy-financial` ($\ge 1.0$), l'indexation a été modifiée pour démarrer à $t=0$, n'actualisant pas le premier élément (facteur $(1+r)^0 = 1$).
* Conséquence : Des fonctions de wrapping naïves comme `initial + npf.npv(rate, future)` échouaient aux tests d'équivalence.

Le module **[dcf_pure.py](file:///Users/awf/workspace/learning/cfa-institute/cfa_quant_methods/src/cfa_quant/dcf_pure.py)** résout ce problème définitivement en isolant l'équation canonique de l'examen CFA :
$$NPV = \sum_{t=0}^{N-1} \frac{CF_t}{(1+r)^t}$$

```python
def npv(rate: float, cashflows: Sequence[float]) -> float:
    """VAN avec le premier flux daté en t=0 (conforme CFA)."""
    if not cashflows:
        raise ValueError("cashflows ne peut pas être vide")
    return float(sum(cf / (1.0 + rate) ** t for t, cf in enumerate(cashflows)))
```

### 3.2 Solveurs Numériques Transparents (IRR)
Le calcul du TRI ne possédant pas de solution analytique pour $N > 4$, le module pur intègre un solveur autonome **Newton-Raphson** avec fallback sur la **méthode de la Sécante**, illustrant la théorie des méthodes numériques sans dépendre de SciPy :

$$\text{Newton-Raphson: } r_{n+1} = r_n - \frac{NPV(r_n)}{NPV'(r_n)} \quad \text{où } NPV'(r) = -\sum_{t=1}^{N-1} \frac{t \cdot CF_t}{(1+r)^{t+1}}$$

---

## 4. Ontologie et Architecture Hexagonale (DDD)

### 4.1 Bounded Contexts du Domaine
L'architecture de la v1 s'organise autour de 5 domaines découplés :

```mermaid
erDiagram
    INSTRUMENT ||--o{ CASHFLOW : genere
    PORTFOLIO ||--o{ POSITION : contient
    POSITION }o--|| INSTRUMENT : référence
    RISK_MEASURE }o--|| PORTFOLIO : evalue
    ESTIMATOR }o--|| MARKET_DATA : transforme
```

1. **Financial Core & Analytics** : TVM, DCF, rendements, annuités.
2. **Statistical Inference & Risk** : Distributions, tests d'hypothèses, VaR/CVaR, Ratios de Sharpe/Sortino.
3. **Portfolio & Optimization** : Covariance, frontière efficiente de Markowitz.
4. **Machine Learning & Indicators** : Feature engineering financier, indicateurs techniques (SMA, EMA, RSI, MACD).
5. **Backtesting & Verification** : Moteur de simulation vectorisé.

---

## 5. Cartographie Modulaire et Signatures

### 5.1 Structure des Fichiers dans le Dépôt

```text
cfa_quant_methods/
├── src/
│   └── cfa_quant/
│       ├── __init__.py
│       ├── tvm_pure.py          # Socle Pure Python (TVM)
│       ├── dcf_pure.py          # Socle Pure Python (DCF/IRR)
│       ├── probability_pure.py  # Socle Pure Python (Probabilités)
│       ├── statistics_pure.py   # Socle Pure Python (Statistiques)
│       ├── tvm.py               # Wrapper vectorisé / numpy-financial
│       ├── dcf.py               # Wrapper vectorisé
│       ├── probability.py       # Wrapper NumPy
│       ├── statistics.py        # Wrapper pandas/NumPy
│       ├── risk.py              # Mesures de risque de marché
│       ├── portfolio.py         # Optimisation de portefeuille
│       ├── regression.py        # OLS & CAPM
│       ├── monte_carlo.py       # Simulations GBM
│       ├── technical.py         # Indicateurs techniques
│       └── ml.py                # Pipelines Scikit-Learn
├── tests/
│   ├── test_pure_modules.py     # Suite de tests 100% Pure Python
│   ├── test_tvm.py
│   ├── test_dcf.py
│   ├── test_probability.py
│   ├── test_risk.py
│   └── test_portfolio.py
└── docs/
    └── analyses/
        ├── pure_python_pedagogical_analysis.md
        └── session_transcript.md
```

### 5.2 Signatures Scikit-Learn Compatible (Exemples)

```python
from sklearn.base import BaseEstimator, RegressorMixin, TransformerMixin
import numpy as np

class CAPMRegressor(BaseEstimator, RegressorMixin):
    """Estime le Beta et l'Alpha du CAPM selon les conventions scikit-learn."""
    def __init__(self, fit_intercept: bool = True):
        self.fit_intercept = fit_intercept

    def fit(self, X: np.ndarray, y: np.ndarray):
        # Validation d'entrées scikit-learn
        # Calcul OLS
        self.alpha_ = float(...)
        self.beta_ = float(...)
        return self

    def predict(self, X: np.ndarray) -> np.ndarray:
        return self.alpha_ + self.beta_ * X
```

---

## 6. Qualité, Performance, Sécurité et CI/CD

### 6.1 Normes de Qualité Logicielle
- **Typage Statique** : Strictement vérifié avec `mypy` sur 100% du code public.
- **Linter & Formatteur** : `ruff` configuré à 100 caractères par ligne.
- **Tests Unitaires** : Exécutés via `pytest` et `pytest-cov` (objectif de couverture $\ge 90\%$).

### 6.2 Matrice de CI GitHub Actions
Targeting **Python 3.11** et **3.12** sur Linux (Ubuntu), macOS et Windows :

```yaml
name: Continuous Integration

on: [push, pull_request]

jobs:
  test:
    runs-on: ${{ matrix.os }}
    strategy:
      matrix:
        os: [ubuntu-latest, macos-latest, windows-latest]
        python-version: ["3.11", "3.12"]
    steps:
      - uses: actions/checkout@v4
      - uses: astral-sh/setup-uv@v2
      - run: uv run --extra dev python -m pytest
      - run: uv run --extra dev ruff check .
      - run: uv run --extra dev mypy src
```

---

## 7. Plan d'Exécution Phasé (Pragmatique vs Industriel)

### Phase 1 : Le MVP Pragmatique Pédagogique (Atteint - 1 à 2 PM)
- [x] Implémentation du socle **Pure Python** (`tvm_pure`, `dcf_pure`, `probability_pure`, `statistics_pure`).
- [x] Suite de tests d'équivalence pure (`test_pure_modules.py`).
- [x] Documentation des analyses pédagogiques (`docs/analyses/`).
- [x] Validation du typage `mypy` et du style `ruff`.

### Phase 2 : Industrialisation de l'API Scikit-Like (2 à 4 PM)
- [ ] Refactorisation des modules `risk`, `portfolio` et `ml` en estimateurs scikit-learn.
- [ ] Validation de la suite `check_estimator` sur tous les transformers financiers.
- [ ] Intégration de notebooks Jupyter pédagogiques complets.

### Phase 3 : Extension Open-Source Globale (Optionnelle - 18 mois)
- [ ] Publication PyPI automatique via OIDC Trusted Publishing.
- [ ] Distribution Conda-Forge.
- [ ] Système de plugins externes via PyPA Entry Points / Pluggy.

---

## 8. Conclusion et Recommandations de Synthèse

Cette version 2 de la spécification de référence offre le compromis parfait :
1. **Une rigueur pédagogique totale** grâce aux modules en **Python pur** qui mettent à nu les mathématiques financières sans distorsion d'indexation.
2. **Une puissance d'analyse moderne** via les bibliothèques scientifiques (NumPy/pandas) et les estimateurs composables (`scikit-learn`).
3. **Une feuille de route pragmatique** permettant de faire évoluer le projet d'un outil d'étude individuel vers un package open-source de classe internationale.
