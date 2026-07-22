# Analyse Pédagogique : Les Méthodes Quantitatives du CFA en Python Pur

Ce document présente l'analyse théorique, pédagogique et pratique réalisée lors de la transition des modules quantitatifs du CFA (Time Value of Money, Discounted Cash Flow, Probabilités et Statistiques descriptives) vers des implémentations en **Python pur / "vanille"** (sans dépendances comme NumPy, Pandas ou `numpy-financial`).

---

## 1. Intérêt Pédagogique de l'approche "Python Pur"

L'utilisation de bibliothèques tierces comme NumPy ou `numpy-financial` dans un cadre d'apprentissage présente deux écueils majeurs pour un candidat au CFA :
1. **L'effet "Boîte Noire"** : Les fonctions comme `npf.pv()` ou `npf.irr()` cachent la réalité des équations mathématiques enseignées dans le syllabus du CFA (Level I).
2. **Les problèmes de portabilité et de dépendances** : Les bibliothèques compilées en C (comme NumPy) peuvent poser des problèmes d'installation ou de comportement selon les environnements ou les versions.

Réécrire ces modules en Python pur permet :
* D'afficher de manière transparente l'algèbre financière (facteurs d'actualisation, taux composés, etc.).
* D'explorer les algorithmes de résolution numérique (comme Newton-Raphson pour le calcul du TRI).
* D'avoir une bibliothèque légère, portable et sans aucune dépendance.

---

## 2. Analyse Technique & Études de Cas

### A. Valeur Temps de l'Argent (TVM)
Les formules d'annuités constantes (ordinaires et dues) ont été implémentées directement à partir des équations algébriques.

* **Annuité ordinaire** (flux en fin de période) :
  $$PV = PMT \times \frac{1 - (1+r)^{-n}}{r}$$
  $$FV = PMT \times \frac{(1+r)^n - 1}{r}$$

* **Annuité due** (flux en début de période) :
  L'annuité due décale tous les flux d'une période vers le présent. On multiplie simplement le résultat par $(1+r)$ :
  $$PV_{due} = PV_{ordinaire} \times (1+r)$$
  $$FV_{due} = FV_{ordinaire} \times (1+r)$$

* **Cas limite ($r = 0$)** : Les bibliothèques standard lèvent une erreur de division par zéro si elle n'est pas gérée. Notre code pur intercepte ce cas pour retourner simplement $PMT \times n$.

---

### B. Discounted Cash Flow (DCF) & Le Piège de l'Indexation de la VAN

L'un des faits marquants de cette session d'analyse est la découverte d'un décalage d'indexation dans le calcul de la VAN (NPV) avec `numpy-financial`.

#### Le problème d'indexation
* **Ancienne formule (NumPy <= 1.17)** : La VAN actualisait le premier élément de la liste à $t=1$.
* **Nouvelle formule (`numpy-financial` >= 1.0)** : La VAN considère le premier élément de la liste à $t=0$, ne l'actualisant donc pas (facteur $(1+r)^0 = 1$).

Dans le module `dcf.py` d'origine, la fonction VAN était écrite ainsi :
```python
def npv(rate: float, cashflows: Sequence[float]) -> float:
    initial, *future = cashflows
    return float(initial + npf.npv(rate, future))
```
Avec la nouvelle version de `numpy-financial`, `npf.npv(rate, future)` n'actualisait pas le premier élément de `future` (qui est en réalité à $t=1$). Cela a conduit à un échec des tests unitaires (`test_npv_includes_t0` s'attendait à $-1000 + 600/1.1 + 600/1.1^2$ mais obtenait une valeur erronée de $145.45$ au lieu de $41.32$).

#### La solution en Python pur
En implémentant la VAN directement, on s'assure d'une formule robuste, stable et 100% conforme au programme du CFA :
$$NPV = \sum_{t=0}^{N-1} \frac{CF_t}{(1+r)^t}$$
```python
def npv(rate: float, cashflows: Sequence[float]) -> float:
    return float(sum(cf / (1.0 + rate) ** t for t, cf in enumerate(cashflows)))
```

---

### C. Algorithmes de Résolution Numérique pour le TRI (IRR)

Le Taux de Rendement Interne (TRI) est le taux $r$ tel que $NPV(r) = 0$. Il n'existe pas de solution analytique directe pour ce polynôme lorsque $N > 4$. Nous avons donc développé un solveur hybride combinant :
1. **La méthode de Newton-Raphson** : Un algorithme itératif utilisant la dérivée de la VAN pour converger très rapidement.
   La dérivée de la VAN par rapport au taux $r$ est :
   $$NPV'(r) = -\sum_{t=1}^{N-1} \frac{t \times CF_t}{(1+r)^{t+1}}$$
   La mise à jour itérative est :
   $$r_{n+1} = r_n - \frac{NPV(r_n)}{NPV'(r_n)}$$
2. **La méthode de la Sécante** (en cas de non-convergence) : Une alternative robuste qui n'a pas besoin du calcul de la dérivée et utilise deux points de départ pour encadrer la racine.

---

### D. Probabilités & Statistiques Descriptives

#### Statistique descriptive et Skewness/Kurtosis non biaisés
Les indicateurs de dispersion comme le *Skewness* (asymétrie) et le *Kurtosis* (aplatissement) mesurent la forme de la distribution des rendements d'un actif financier.
Pour coller aux standards de l'industrie (et au comportement par défaut de Pandas), nous avons implémenté des **estimateurs non biaisés** :

* **Skewness (asymétrie de Fisher-Pearson ajustée)** :
  $$\text{Skewness} = \frac{n}{(n-1)(n-2)} \sum_{i=1}^{n} \left( \frac{x_i - \bar{x}}{s} \right)^3$$
* **Kurtosis d'excès (définition de Fisher)** :
  $$\text{Kurtosis} = \left[ \frac{n(n+1)}{(n-1)(n-2)(n-3)} \sum_{i=1}^{n} \left( \frac{x_i - \bar{x}}{s} \right)^4 \right] - \frac{3(n-1)^2}{(n-2)(n-3)}$$
  *(Où $s$ représente l'écart-type échantillonnal corrigé avec $ddof=1$).*

---

## 3. Synthèse de l'Architecture Pure Python

Les modules purs créés sont :

| Module d'origine | Module Pur (Standard Lib) | Dépendances supprimées | Fonctionnalités Clés |
|---|---|---|---|
| `tvm.py` | [tvm_pure.py](file:///Users/awf/workspace/learning/cfa-institute/cfa_quant_methods/src/cfa_quant/tvm_pure.py) | `numpy_financial` | Actualisation/Capitalisation, Annuités simples et dues, EAR |
| `dcf.py` | [dcf_pure.py](file:///Users/awf/workspace/learning/cfa-institute/cfa_quant_methods/src/cfa_quant/dcf_pure.py) | `numpy`, `numpy_financial` | VAN, TRI (Newton-Raphson/Sécante), TRIM (MIRR), Payback & Payback actualisé |
| `probability.py` | [probability_pure.py](file:///Users/awf/workspace/learning/cfa-institute/cfa_quant_methods/src/cfa_quant/probability_pure.py) | `numpy` | Bayes, Espérance, Variance discrète, Probabilité totale |
| `statistics.py` | [statistics_pure.py](file:///Users/awf/workspace/learning/cfa-institute/cfa_quant_methods/src/cfa_quant/statistics_pure.py) | `numpy`, `pandas` | Moyennes, Volatilité, Skewness, Kurtosis, Covariance & Corrélation |
