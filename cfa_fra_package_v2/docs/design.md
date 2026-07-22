# CFA FRA Toolkit — Conception technico-fonctionnelle

**Projet :** CFA Journey  
**Composant :** `cfa-fra-toolkit`  
**Version documentée :** `0.1.0`  
**Date :** 20 juillet 2026  
**Statut :** conception implémentée et testée  
**Livrable associé :** `cfa_fra_package.zip`

---

## 1. Résumé exécutif

`cfa-fra-toolkit` est un package Python pédagogique qui transforme les principaux concepts de **Financial Reporting & Analysis (FRA)** du CFA Level I en objets métiers, calculs auditables et scénarios reproductibles.

Le package couvre six chaînes fonctionnelles :

1. reconstruction du cycle comptable ;
2. représentation et réconciliation des états financiers ;
3. calcul et interprétation des ratios ;
4. analyse des flux de trésorerie ;
5. comparaison IFRS / US GAAP et retraitements d’analyste ;
6. détection de signaux de faible qualité du reporting.

Le produit est conçu comme une **bibliothèque d’apprentissage**, mais son architecture permet une évolution vers l’analyse de données réelles provenant de fichiers CSV, d’API, de XBRL, de Snowflake ou de modèles dbt.

```mermaid
flowchart LR
    A[Transactions ou états publiés] --> B[Validation métier]
    B --> C[États financiers normalisés]
    C --> D[Analyse horizontale et common-size]
    D --> E[Ratios et DuPont]
    E --> F[Analyse du cash-flow]
    F --> G[Retraitements IFRS / US GAAP]
    G --> H[Qualité du reporting]
    H --> I[Diagnostic financier]
```

Équivalent ASCII :

```text
Transactions / états publiés
              │
              ▼
      Validation métier
              │
              ▼
 États financiers normalisés
              │
              ▼
 Common-size + tendances
              │
              ▼
    Ratios + DuPont
              │
              ▼
 Analyse des cash-flows
              │
              ▼
 Ajustements IFRS / US GAAP
              │
              ▼
 Qualité du reporting
              │
              ▼
   Diagnostic financier
```

---

## 2. Objectifs fonctionnels

### 2.1 Objectifs principaux

Le package doit permettre de :

- représenter une transaction en partie double ;
- contrôler l’équilibre débit-crédit d’une écriture ;
- produire un journal, un grand livre et une balance ;
- enregistrer les ajustements de fin de période ;
- clôturer les comptes temporaires ;
- modéliser un compte de résultat, un bilan, un tableau des flux et un état des variations des capitaux propres ;
- vérifier la cohérence entre les états financiers ;
- calculer les ratios de liquidité, solvabilité, rentabilité et efficacité ;
- décomposer le ROE par la méthode DuPont ;
- reconstruire le CFO par la méthode indirecte ;
- calculer le FCF, le FCFF et le FCFE ;
- comparer les principaux traitements IFRS et US GAAP ;
- effectuer des retraitements LIFO vers FIFO et R&D charge vers capitalisation ;
- mesurer les accruals et la conversion du résultat en cash ;
- produire des red flags explicables ;
- calculer le Beneish M-Score ;
- fournir un diagnostic synthétique à partir de deux périodes.

### 2.2 Objectifs pédagogiques

Le package privilégie :

- des formules visibles plutôt que des abstractions opaques ;
- des noms de variables proches du vocabulaire financier ;
- des objets immuables pour les états financiers publiés ;
- des exemples déterministes ;
- des erreurs explicites lorsque les invariants comptables ne sont pas respectés ;
- la traçabilité entre concept CFA, module Python, formule et résultat.

### 2.3 Hors périmètre de la version 0.1.0

La version actuelle ne vise pas encore :

- la tenue d’une comptabilité générale de production ;
- la consolidation multi-entités ;
- la conversion complète d’un référentiel comptable à un autre ;
- la fiscalité différée détaillée ;
- la comptabilité de couverture ;
- l’import natif de fichiers XBRL/ESEF/SEC ;
- la prévision intégrée des trois états ;
- la valorisation DCF ;
- un moteur de recommandations d’investissement ;
- une preuve automatique de fraude.

Les indicateurs de qualité sont des **signaux d’investigation**, jamais une accusation.

---

## 3. Utilisateurs et cas d’usage

| Utilisateur | Besoin | Réponse du package |
|---|---|---|
| Candidat CFA Level I | Comprendre et pratiquer le FRA | Cas d’étude, formules et objets métiers |
| Étudiant en finance | Reproduire les calculs d’un exercice | Fonctions pures et exemples Python |
| Analyste junior | Normaliser une lecture financière | Ratios, tendances, common-size et diagnostic |
| Formateur | Générer des démonstrations reproductibles | Dataset Alpha Industrie et CLI |
| Data analyst / engineer | Réutiliser la logique dans un pipeline | API Python, dataclasses et sorties dictionnaires |
| Développeur d’outil financier | Étendre vers XBRL, pandas ou dashboard | Architecture modulaire et testée |

### Cas d’usage UC-01 — Cycle comptable

```text
Entrée  : plan de comptes + transactions
Traitement : journalisation → grand livre → ajustements → clôture
Sortie  : balances avant et après clôture
```

### Cas d’usage UC-02 — Analyse de deux périodes

```text
Entrée  : FinancialPeriod N et N-1
Traitement : validation → croissance → ratios → qualité → diagnostic
Sortie  : rapport structuré sous forme de dictionnaire Python / JSON
```

### Cas d’usage UC-03 — Comparaison IFRS / US GAAP

```text
Entrée  : sujet comptable ou chiffres à retraiter
Traitement : comparaison normative + ajustement analytique
Sortie  : impacts sur résultat, actifs, capitaux propres et ratios
```

### Cas d’usage UC-04 — Screening de qualité

```text
Entrée  : deux périodes + coûts capitalisés + charges non récurrentes
Traitement : croissance relative, cash conversion, DSO, DIO, goodwill
Sortie  : liste de red flags + score de risque + niveau de risque
```

---

## 4. Principes de conception

### 4.1 Séparation des responsabilités

Chaque sous-package correspond à une responsabilité métier distincte :

```text
accounting  → mécanique comptable
statements  → représentation des états
ratios      → calculs analytiques
cashflow    → ponts et free cash-flows
standards   → différences normatives
quality     → qualité des résultats
analysis    → orchestration et diagnostic
datasets    → données pédagogiques
```

### 4.2 Invariants explicites

Les invariants essentiels sont contrôlés dans le code :

```text
Total débits = Total crédits
Actif = Passif + Capitaux propres
Cash final du tableau des flux = Cash du bilan
Capitaux propres finaux = Capitaux propres du bilan
```

### 4.3 Calculs purs lorsque possible

Les ratios et retraitements sont implémentés sous forme de fonctions sans état. Cela facilite :

- les tests unitaires ;
- la réutilisation ;
- la comparaison de résultats ;
- l’intégration dans pandas, dbt Python ou une API.

### 4.4 Immutabilité des états publiés

Les modèles d’états financiers utilisent des `dataclass(frozen=True)`. Une période publiée ne doit pas être modifiée silencieusement. Un retraitement crée un nouveau résultat ou un objet d’ajustement.

### 4.5 Explicabilité avant sophistication

Le package ne masque pas les hypothèses dans un moteur complexe. Les seuils de red flags, les formules de ratios et les coefficients du Beneish M-Score sont directement inspectables.

---

## 5. Architecture logique

```mermaid
flowchart TB
    CLI[CLI cfafra] --> ANALYZER[FinancialAnalyzer]
    DATASETS[Datasets pédagogiques] --> ANALYZER

    ACCOUNTING[accounting] --> STATEMENTS[statements]
    STATEMENTS --> ANALYZER
    RATIOS[ratios] --> ANALYZER
    CASHFLOW[cashflow] --> ANALYZER
    QUALITY[quality] --> ANALYZER
    STANDARDS[standards] --> ANALYZER

    ANALYZER --> REPORT[Rapport Python / JSON]
```

Équivalent ASCII :

```text
                    +------------------+
                    |   CLI cfafra      |
                    +---------+--------+
                              |
                              v
+-----------+        +--------+---------+        +----------------+
| datasets  +------->| FinancialAnalyzer|<-------+ quality        |
+-----------+        +----+----+----+---+        +----------------+
                         ^     ^    ^
                         |     |    |
                 +-------+     |    +---------+
                 |             |              |
          +------+-----+ +-----+------+ +-----+------+
          | statements | | ratios     | | cashflow   |
          +------+-----+ +------------+ +------------+
                 ^
                 |
          +------+-----+        +----------------+
          | accounting |        | standards      |
          +------------+        +----------------+

                              |
                              v
                    +------------------+
                    | Rapport / JSON   |
                    +------------------+
```

### Dépendances internes

- `accounting` dépend de pandas pour les balances tabulaires ;
- `statements` dépend uniquement des utilitaires et exceptions du package ;
- `ratios` dépend des modèles `FinancialPeriod` ;
- `quality` réutilise les ratios d’efficacité ;
- `analysis` orchestre les états, ratios et contrôles qualité ;
- `standards` reste autonome pour faciliter les retraitements ciblés ;
- la CLI consomme les APIs publiques, sans logique financière propre.

---

## 6. Arborescence du package

```text
cfa_fra_package/
├── pyproject.toml
├── README.md
├── LICENSE
├── CHANGELOG.md
├── Makefile
├── requirements-dev.txt
├── src/cfafra/
│   ├── accounting/
│   │   ├── accounts.py
│   │   ├── journal.py
│   │   ├── ledger.py
│   │   ├── adjustments.py
│   │   └── cycle.py
│   ├── statements/
│   │   ├── models.py
│   │   └── reconciliation.py
│   ├── ratios/
│   │   ├── liquidity.py
│   │   ├── solvency.py
│   │   ├── profitability.py
│   │   ├── efficiency.py
│   │   ├── dupont.py
│   │   └── suite.py
│   ├── cashflow/
│   │   ├── indirect.py
│   │   ├── free_cash_flow.py
│   │   └── classification.py
│   ├── standards/
│   │   ├── ifrs_usgaap.py
│   │   └── adjustments.py
│   ├── quality/
│   │   ├── accruals.py
│   │   ├── beneish.py
│   │   └── red_flags.py
│   ├── analysis/
│   │   ├── common_size.py
│   │   ├── trend.py
│   │   ├── normalization.py
│   │   └── analyzer.py
│   ├── datasets/
│   │   └── sample_company.py
│   ├── exceptions.py
│   ├── utils.py
│   ├── cli.py
│   └── __main__.py
├── examples/
├── notebooks/
├── data/
├── docs/
└── tests/
```

---

## 7. Modèle de domaine

### 7.1 Ontologie fonctionnelle

```mermaid
classDiagram
    class FinancialPeriod {
        +label
        +income_statement
        +balance_sheet
        +cash_flow_statement
        +changes_in_equity
        +metadata
        +validate()
    }

    class IncomeStatement {
        +revenue
        +cost_of_goods_sold
        +operating_expenses
        +gross_profit
        +ebitda
        +ebit
        +net_income
        +basic_eps
    }

    class BalanceSheet {
        +cash
        +accounts_receivable
        +inventory
        +ppe_net
        +total_assets
        +total_liabilities
        +total_equity
        +validate()
    }

    class CashFlowStatement {
        +cash_from_operations
        +capital_expenditures
        +cash_from_investing
        +cash_from_financing
        +ending_cash
        +free_cash_flow
    }

    class ChangesInEquity {
        +beginning_equity
        +net_income
        +dividends
        +ending_equity
    }

    FinancialPeriod *-- IncomeStatement
    FinancialPeriod *-- BalanceSheet
    FinancialPeriod *-- CashFlowStatement
    FinancialPeriod o-- ChangesInEquity
```

Équivalent ASCII :

```text
FinancialPeriod
├── IncomeStatement
│   ├── revenue
│   ├── gross_profit
│   ├── EBIT / EBITDA
│   └── net_income / EPS
├── BalanceSheet
│   ├── current_assets
│   ├── noncurrent_assets
│   ├── liabilities
│   └── equity
├── CashFlowStatement
│   ├── CFO
│   ├── CFI
│   ├── CFF
│   └── ending_cash / FCF
└── ChangesInEquity [optionnel]
    └── beginning_equity → ending_equity
```

### 7.2 `IncomeStatement`

Responsabilité : représenter la performance d’une période et calculer les sous-totaux dérivés.

Principales formules :

```text
Gross profit = Revenue - Cost of goods sold
EBITDA       = Gross profit - Operating expenses
EBIT         = EBITDA - Depreciation & amortization
EBT          = EBIT + Non-operating income - Interest expense
Net income   = EBT - Tax expense + Discontinued operations
Basic EPS    = (Net income - Preferred dividends) / Basic shares
```

### 7.3 `BalanceSheet`

Responsabilité : représenter la position financière à une date.

Agrégats calculés :

- actifs courants et non courants ;
- passifs courants et non courants ;
- dette totale ;
- capitaux propres ;
- dette nette ;
- fonds de roulement ;
- différence d’équilibrage.

Validation :

```text
abs(Total assets - Total liabilities - Total equity) <= tolerance
```

Sinon, `UnbalancedBalanceSheetError` est levée.

### 7.4 `CashFlowStatement`

Responsabilité : représenter la génération et l’utilisation du cash.

```text
CFI = - Capex - Acquisitions - Purchases of investments
      + Proceeds from asset sales + Proceeds from investment sales

CFF = Debt issued - Debt repaid + Equity issued
      - Share repurchases - Dividends + Other financing flows

Net change in cash = CFO + CFI + CFF + FX effect
Ending cash        = Beginning cash + Net change in cash
Free cash flow     = CFO - Capex
```

### 7.5 `FinancialPeriod`

`FinancialPeriod` est l’agrégat racine de l’analyse. Sa méthode `validate()` contrôle :

1. l’équilibre du bilan ;
2. la correspondance entre cash final et cash du bilan ;
3. la correspondance entre capitaux propres finaux et bilan lorsque l’état des variations est fourni.

---

## 8. Sous-système de cycle comptable

### 8.1 Objets principaux

| Objet | Rôle |
|---|---|
| `Account` | Définit code, libellé, type et solde normal |
| `JournalLine` | Porte un débit ou un crédit sur un compte |
| `JournalEntry` | Regroupe des lignes équilibrées et une date |
| `Ledger` | Stocke les mouvements et calcule les soldes |
| `AccountingCycle` | Orchestre saisie, ajustement, balance et clôture |

### 8.2 Flux du cycle

```mermaid
flowchart TD
    A[Créer le plan de comptes] --> B[Enregistrer les transactions]
    B --> C[Valider débit = crédit]
    C --> D[Reporter au grand livre]
    D --> E[Balance non ajustée]
    E --> F[Écritures d'ajustement]
    F --> G[Balance ajustée]
    G --> H[États financiers]
    H --> I[Écritures de clôture]
    I --> J[Balance après clôture]
```

Équivalent ASCII :

```text
Plan de comptes
      ↓
Transactions
      ↓
Journal équilibré
      ↓
Grand livre
      ↓
Balance non ajustée
      ↓
Ajustements
      ↓
Balance ajustée
      ↓
États financiers
      ↓
Clôture produits / charges / dividendes
      ↓
Balance après clôture
```

### 8.3 Ajustements disponibles

Le module `accounting.adjustments` fournit des fabriques d’écritures pour :

- charge à payer : `accrue_expense` ;
- produit à recevoir : `accrue_revenue` ;
- consommation d’une charge payée d’avance : `recognize_prepaid_expense` ;
- reconnaissance d’un produit constaté d’avance : `recognize_deferred_revenue` ;
- amortissement : `record_depreciation`.

### 8.4 Clôture

Le moteur de clôture :

1. solde les comptes de produits vers le compte de résultat de clôture ;
2. solde les charges vers ce même compte ;
3. transfère le bénéfice ou la perte vers les résultats non distribués ;
4. solde les dividendes contre les résultats non distribués ;
5. marque la période comme clôturée.

La balance après clôture ne peut être demandée avant cette étape.

---

## 9. Sous-système d’analyse des ratios

### 9.1 Suite consolidée

`calculate_ratio_suite(current, prior)` produit un objet `RatioSuite` contenant 23 indicateurs.

### 9.2 Liquidité

| Ratio | Formule |
|---|---|
| Current ratio | Actifs courants / Passifs courants |
| Quick ratio | (Cash + titres liquides + créances) / Passifs courants |
| Cash ratio | (Cash + titres liquides) / Passifs courants |
| Defensive interval | Actifs défensifs / Dépenses quotidiennes |
| Working capital | Actifs courants - Passifs courants |

### 9.3 Solvabilité

| Ratio | Formule |
|---|---|
| Debt-to-assets | Dette totale / Actif total |
| Debt-to-equity | Dette totale / Capitaux propres |
| Debt-to-capital | Dette / (Dette + Capitaux propres) |
| Financial leverage | Actif moyen / Capitaux propres moyens |
| Interest coverage | EBIT / Intérêts |
| Fixed charge coverage | Couverture des charges fixes |
| Cash-flow-to-debt | CFO / Dette |
| Net debt / EBITDA | Dette nette / EBITDA |

### 9.4 Rentabilité

| Ratio | Formule |
|---|---|
| Gross margin | Marge brute / Chiffre d’affaires |
| Operating margin | EBIT / Chiffre d’affaires |
| Pretax margin | Résultat avant impôt / Chiffre d’affaires |
| Net margin | Résultat net / Chiffre d’affaires |
| ROA | Résultat net / Actif moyen |
| ROE | Résultat net / Capitaux propres moyens |
| ROIC | NOPAT / Capital investi moyen |
| Effective tax rate | Impôt / Résultat avant impôt |

### 9.5 Efficacité

| Ratio | Formule |
|---|---|
| Inventory turnover | Coût des ventes / Stock moyen |
| DIO | 365 / Rotation des stocks |
| Receivables turnover | Ventes / Créances moyennes |
| DSO | 365 / Rotation des créances |
| Payables turnover | Achats / Fournisseurs moyens |
| DPO | 365 / Rotation fournisseurs |
| Cash conversion cycle | DIO + DSO - DPO |
| Asset turnover | Ventes / Actif moyen |
| Fixed asset turnover | Ventes / Immobilisations moyennes |
| Working capital turnover | Ventes / BFR moyen |

### 9.6 DuPont

```mermaid
flowchart LR
    A[Net margin] --> D[ROE]
    B[Asset turnover] --> D
    C[Financial leverage] --> D
```

```text
ROE = Net margin × Asset turnover × Financial leverage
```

Cette décomposition distingue trois sources de rendement :

- rentabilité des ventes ;
- efficacité des actifs ;
- levier financier.

---

## 10. Sous-système cash-flow

### 10.1 Méthode indirecte

`IndirectCashFlowBridge` reconstruit le CFO à partir du résultat net :

```text
Net income
+ Non-cash charges
- Non-cash gains
- Increase in operating assets
+ Increase in operating liabilities
= Cash from operations
```

### 10.2 Free cash-flows

```text
Simple FCF = CFO - Capex

FCFF = CFO + Interest × (1 - tax rate) - Capex

FCFE = CFO - Capex + Net borrowing
```

### 10.3 Normalisation des classifications

`normalize_cash_flow_classification` permet de comparer des sociétés dont les intérêts ou dividendes sont classés différemment entre CFO, CFI et CFF.

Principe : le cash total reste inchangé, seule la classification analytique est harmonisée.

---

## 11. Sous-système IFRS / US GAAP

### 11.1 Référentiel de comparaison

Le dictionnaire `COMPARISONS` contient les thèmes suivants :

1. méthodes de valorisation des stocks ;
2. dépréciation et reprise des stocks ;
3. réévaluation des immobilisations ;
4. dépréciation des actifs durables ;
5. recherche et développement ;
6. contrats de location côté preneur ;
7. classement des intérêts et dividendes ;
8. immeubles de placement ;
9. éléments extraordinaires.

Chaque entrée expose :

```text
Topic
├── traitement IFRS
├── traitement US GAAP
├── impact pour l'analyste
└── mots-clés CFA
```

### 11.2 Retraitement LIFO vers FIFO

Entrées :

- stock LIFO publié ;
- coût des ventes LIFO ;
- réserve LIFO de début et de fin ;
- taux d’impôt.

Sorties :

- stock FIFO estimé ;
- coût des ventes FIFO estimé ;
- ajustement avant impôt ;
- impact fiscal ;
- impact sur résultat net ;
- impact sur capitaux propres.

```text
Inventory FIFO = Inventory LIFO + Ending LIFO reserve
COGS FIFO      = COGS LIFO - Change in LIFO reserve
Equity adj.    = Ending LIFO reserve × (1 - tax rate)
```

### 11.3 Capitalisation analytique du développement

`capitalize_development_cost` simule le retraitement d’un coût passé en charge vers une base capitalisée.

Le résultat distingue :

- coût d’origine ;
- actif brut ;
- amortissement courant ;
- actif net ;
- ajustement d’EBIT ;
- impact fiscal ;
- impact sur résultat net.

---

## 12. Sous-système de qualité du reporting

### 12.1 Mesures d’accruals

```text
Total accruals          = Net income - CFO
Accrual ratio           = Total accruals / Average assets
Cash conversion ratio   = CFO / Net income
Operating cash margin   = CFO / Revenue
```

### 12.2 Red flags implémentés

| Code | Signal | Logique principale |
|---|---|---|
| `AR_GROWTH` | Créances plus rapides que les ventes | Écart de croissance supérieur à 15 points |
| `INV_GROWTH` | Stocks plus rapides que les ventes | Écart de croissance supérieur à 15 points |
| `LOW_CASH_CONVERSION` | Faible conversion du bénéfice en cash | CFO / résultat net inférieur à 0,75 |
| `DSO_RISE` | Allongement du délai client | Hausse estimée supérieure à 10 jours |
| `DIO_RISE` | Allongement du stockage | Hausse estimée supérieure à 15 jours |
| `CAPITALIZATION` | Hausse rapide des coûts capitalisés | Multiplication supérieure à 1,5 |
| `RECURRING_NONRECURRING` | Charges non récurrentes répétées | Présence sur deux périodes |
| `GOODWILL` | Goodwill élevé | Plus de 30 % de l’actif |

### 12.3 Sévérité et score

```text
LOW    = 1
MEDIUM = 2
HIGH   = 3

Points par signal = Sévérité × 8
Score final       = borné entre 0 et 100
```

Niveaux :

| Score | Niveau |
|---:|---|
| < 20 | faible |
| 20 à < 45 | modéré |
| 45 à < 70 | élevé |
| ≥ 70 | très élevé |

Ce score est volontairement pédagogique et heuristique. Il ne s’agit pas d’un modèle statistiquement calibré sur une population d’entreprises.

### 12.4 Beneish M-Score

Le package implémente le modèle à huit variables :

```text
DSRI, GMI, AQI, SGI, DEPI, SGAI, LVGI, TATA
```

Formule :

```text
M = -4.84
    + 0.920 × DSRI
    + 0.528 × GMI
    + 0.404 × AQI
    + 0.892 × SGI
    + 0.115 × DEPI
    - 0.172 × SGAI
    + 4.679 × TATA
    - 0.327 × LVGI
```

Le seuil par défaut est `-1.78`. Un résultat supérieur au seuil déclenche un flag de screening. Il doit être interprété avec le secteur, la période et la qualité des données.

---

## 13. Orchestration par `FinancialAnalyzer`

`FinancialAnalyzer` reçoit deux objets `FinancialPeriod` : période courante et période précédente.

### 13.1 Services exposés

```text
ratios()      → suite complète des ratios
growth()      → croissance des principaux postes
diagnostic()  → messages interprétatifs
full_report() → rapport consolidé
```

### 13.2 Rapport consolidé

Structure logique :

```json
{
  "current_period": "2025",
  "prior_period": "2024",
  "growth": {},
  "ratios": {},
  "reconciliation": {
    "all_ok": true
  },
  "reporting_quality": {
    "risk_score": 0,
    "rating": "faible",
    "flags": []
  },
  "diagnostic": []
}
```

### 13.3 Règles de diagnostic actuelles

Les messages prennent notamment en compte :

- croissance positive ou négative du chiffre d’affaires ;
- marge opérationnelle supérieure à 15 %, positive ou négative ;
- cash conversion inférieure ou supérieure à 0,75 ;
- couverture des intérêts inférieure à 2, entre 2 et 5 ou supérieure à 5 ;
- cycle de conversion du cash supérieur à 90 jours, positif ou négatif.

Le diagnostic reste volontairement déterministe et explicable.

---

## 14. Interfaces d’utilisation

### 14.1 API Python

```python
from cfafra.analysis import FinancialAnalyzer
from cfafra.datasets import sample_company

current, prior = sample_company()
report = FinancialAnalyzer(current=current, prior=prior).full_report()

print(report["ratios"])
print(report["diagnostic"])
```

### 14.2 CLI

```bash
cfafra demo
cfafra standards
cfafra quality
```

| Commande | Résultat |
|---|---|
| `cfafra demo` | Rapport complet du cas Alpha Industrie en JSON |
| `cfafra standards` | Comparaison des traitements IFRS / US GAAP |
| `cfafra quality` | Score et red flags du cas pédagogique |

### 14.3 Notebook

`notebooks/fra_walkthrough.ipynb` sert de parcours interactif pour :

- charger le cas d’étude ;
- produire un rapport ;
- inspecter les ratios ;
- observer les signaux de reporting.

---

## 15. Données et contrats d’entrée

### 15.1 Principes

Les montants sont représentés par des `float`. L’unité est laissée à l’utilisateur, mais doit être homogène dans une période : euros, milliers d’euros ou millions d’euros.

### 15.2 Hypothèses de convention

- les dépenses et décaissements sont généralement fournis comme valeurs positives dans les champs dédiés ;
- les propriétés calculées appliquent ensuite le signe économique ;
- les ratios flux/stock utilisent les moyennes de bilan lorsque deux périodes sont disponibles ;
- le chiffre d’affaires est utilisé comme approximation des ventes à crédit dans le DSO lorsque le détail n’est pas fourni ;
- les achats sont estimés par `COGS + stock final - stock initial` ;
- une division non définie renvoie une valeur non finie contrôlée par les utilitaires plutôt qu’un résultat trompeur.

### 15.3 Métadonnées

`FinancialPeriod.metadata` permet d’ajouter sans modifier le modèle central :

- devise ;
- unité ;
- référentiel comptable ;
- secteur ;
- source ;
- date de clôture ;
- identifiant d’entreprise.

---

## 16. Validation, erreurs et robustesse

### Exceptions métier

| Exception | Situation |
|---|---|
| `CFAFRAError` | Classe racine |
| `UnbalancedEntryError` | Écriture débit-crédit déséquilibrée |
| `UnbalancedBalanceSheetError` | Bilan non équilibré |
| `RatioInputError` | Entrée invalide pour un ratio |

### Politique de validation

```text
Entrées structurelles invalides
→ exception explicite

Ratio économiquement non défini
→ résultat non fini ou gestion par safe_divide

Donnée plausible mais suspecte
→ red flag, pas exception
```

Cette distinction évite de confondre :

- erreur technique ;
- incohérence comptable ;
- situation financière risquée.

---

## 17. Tests et qualité logicielle

La version livrée comporte **21 tests automatisés**, tous validés.

```text
..................... [100%]
```

### Couverture fonctionnelle des tests

| Fichier | Domaine testé |
|---|---|
| `test_accounting.py` | écritures, grand livre, clôture |
| `test_statements.py` | sous-totaux, bilan, réconciliation |
| `test_ratios.py` | principaux ratios et DuPont |
| `test_cashflow.py` | CFO indirect et free cash-flow |
| `test_standards.py` | retraitements IFRS / US GAAP |
| `test_quality.py` | accruals, red flags, Beneish |
| `test_analysis.py` | rapport consolidé et diagnostic |

### Outils de qualité prévus

```text
pytest      → tests
pytest-cov  → couverture
ruff        → linting
mypy        → contrôle de types
```

### Critères de non-régression

Une évolution ne doit pas :

- permettre une écriture non équilibrée ;
- accepter un bilan incohérent sans erreur ;
- modifier silencieusement les formules historiques ;
- casser la structure publique de `FinancialPeriod` sans version majeure ;
- transformer un red flag en preuve de fraude ;
- introduire une dépendance lourde sans justification.

---

## 18. Packaging et déploiement

### 18.1 Environnement

```text
Python >= 3.10
numpy  >= 1.24
pandas >= 2.0
```

### 18.2 Installation de développement

```bash
python -m venv .venv
source .venv/bin/activate        # Windows : .venv\Scripts\activate
pip install -e ".[dev]"
pytest
```

### 18.3 Build

Le package utilise `setuptools` avec une arborescence `src/`.

```bash
python -m build
```

Artefacts attendus :

```text
dist/
├── cfa_fra_toolkit-0.1.0-py3-none-any.whl
└── cfa_fra_toolkit-0.1.0.tar.gz
```

---

## 19. Décisions d’architecture

### ADR-001 — Dataclasses plutôt que DataFrames comme cœur métier

**Décision :** utiliser des dataclasses pour les états financiers.  
**Motif :** schéma explicite, autocomplétion, validation et invariants.  
**Conséquence :** pandas reste un adaptateur tabulaire, pas le modèle de domaine.

### ADR-002 — Deux périodes comme unité minimale d’analyse

**Décision :** `FinancialAnalyzer` reçoit une période courante et une période précédente.  
**Motif :** les ratios d’efficacité nécessitent des moyennes ; les red flags nécessitent des tendances.  
**Conséquence :** une analyse mono-période reste possible via les modules unitaires, mais pas via le rapport complet.

### ADR-003 — Heuristiques explicables pour les red flags

**Décision :** utiliser des seuils visibles.  
**Motif :** objectif pédagogique et auditabilité.  
**Conséquence :** le score n’est pas un modèle prédictif calibré.

### ADR-004 — Retraitements comme objets de résultat

**Décision :** un retraitement renvoie une dataclass détaillée.  
**Motif :** conserver chaque composante de l’impact plutôt qu’un nombre unique.  
**Conséquence :** l’utilisateur peut recalculer les ratios après ajustement.

### ADR-005 — CLI légère

**Décision :** la CLI appelle l’API publique.  
**Motif :** éviter la duplication de logique.  
**Conséquence :** toute amélioration de l’API bénéficie aux scripts et à la CLI.

---

## 20. Mapping CFA vers le code

| Domaine FRA | Implémentation principale |
|---|---|
| Financial Statement Analysis — Introduction | `analysis`, `statements` |
| Financial Reporting Mechanics | `accounting` |
| Financial Reporting Standards | `standards` |
| Income Statements | `IncomeStatement` |
| Balance Sheets | `BalanceSheet` |
| Cash Flow Statements | `CashFlowStatement`, `cashflow` |
| Financial Analysis Techniques | `ratios`, `common_size`, `trend` |
| Inventories | ratios d’efficacité, `lifo_to_fifo` |
| Long-Lived Assets | comparaisons de dépréciation et réévaluation |
| Income Taxes | taux effectif, NOPAT, effets fiscaux des ajustements |
| Non-Current Liabilities | ratios de dette et de couverture |
| Financial Reporting Quality | `quality` |
| Applications | `FinancialAnalyzer` |

---

## 21. Limites analytiques

### 21.1 Comparabilité comptable

Les ratios peuvent rester non comparables lorsque les entreprises diffèrent par :

- référentiel comptable ;
- exercice fiscal ;
- devise ;
- saisonnalité ;
- périmètre de consolidation ;
- modèle économique ;
- méthode de reconnaissance du revenu ;
- politique d’amortissement ou de provisionnement.

### 21.2 Qualité des données

Le package suppose que les données d’entrée sont correctement extraites. Il ne détecte pas automatiquement :

- une erreur d’unité ;
- un changement de devise ;
- un reclassement entre périodes ;
- une rupture de périmètre ;
- un restatement non signalé ;
- une donnée XBRL mal mappée.

### 21.3 Interprétation

Un ratio ne doit jamais être interprété isolément. La bonne pratique est :

```text
Valeur courante
+ historique
+ secteur
+ concurrents
+ stratégie
+ notes annexes
= interprétation financière
```

---

## 22. Sécurité et conformité

Le package ne traite pas d’identifiants personnels et n’appelle aucun service externe par défaut.

Pour une utilisation future avec des données d’entreprise :

- ne pas stocker de secrets dans le code ;
- utiliser des variables d’environnement ;
- tracer la source et la date des données ;
- séparer données brutes, retraitées et publiées ;
- journaliser les ajustements d’analyste ;
- conserver une piste d’audit ;
- afficher clairement le caractère pédagogique ou non audité des résultats.

---

## 23. Roadmap proposée

### Version 0.2 — Import et normalisation

- import CSV, Excel et JSON ;
- mapping configurable des postes ;
- export pandas ;
- gestion devise et unité ;
- validation de schéma avec Pydantic ;
- rapport Markdown automatique.

### Version 0.3 — Données publiques

- import XBRL SEC ;
- import ESEF européen ;
- taxonomie IFRS/US GAAP simplifiée ;
- historisation multi-périodes ;
- détection des restatements.

### Version 0.4 — Scoring avancé

- Altman Z-Score ;
- Piotroski F-Score ;
- Sloan accrual ratio ;
- Dechow F-Score ;
- benchmark sectoriel ;
- seuils configurables.

### Version 0.5 — Projection et valorisation

- forecast intégré du compte de résultat ;
- forecast du bilan et du cash-flow ;
- scénarios base / bull / bear ;
- DCF ;
- FCFF / FCFE projetés ;
- analyse de sensibilité.

### Version 1.0 — Application analytique

- API FastAPI ;
- dashboard Streamlit ;
- connecteur Snowflake/dbt ;
- persistance PostgreSQL ;
- génération de rapports PDF/Markdown ;
- portefeuille multi-entreprises.

---

## 24. Critères d’acceptation du produit actuel

Le package est considéré conforme à sa conception lorsque :

- [x] une écriture déséquilibrée est rejetée ;
- [x] le cycle comptable peut être exécuté jusqu’à la clôture ;
- [x] le bilan est validé par l’équation comptable ;
- [x] le cash du bilan est réconcilié avec le tableau des flux ;
- [x] les quatre familles de ratios sont disponibles ;
- [x] DuPont est calculé ;
- [x] CFO, FCF, FCFF et FCFE sont disponibles ;
- [x] les principaux thèmes IFRS / US GAAP sont documentés ;
- [x] les retraitements LIFO et développement sont calculables ;
- [x] les accruals et la cash conversion sont calculés ;
- [x] les red flags retournent une observation et des explications possibles ;
- [x] le Beneish M-Score est implémenté ;
- [x] le cas Alpha Industrie est exécutable ;
- [x] la CLI fonctionne ;
- [x] les 21 tests passent.

---

## 25. Synthèse finale

```text
cfa-fra-toolkit
│
├── reconstruit la mécanique comptable
├── formalise les états financiers
├── contrôle leur cohérence
├── calcule les ratios essentiels
├── analyse la génération de cash
├── normalise certaines différences IFRS / US GAAP
├── détecte des signaux de reporting à investiguer
└── produit un diagnostic financier explicable
```

Le package constitue une base cohérente pour passer d’un apprentissage théorique du FRA à une pratique programmable, testable et extensible. Son architecture sépare clairement la donnée comptable, les calculs, les retraitements et l’interprétation, afin de préserver la traçabilité de chaque résultat.

---

## Annexe A — Commandes rapides

```bash
unzip cfa_fra_package.zip
cd cfa_fra_package

python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"

cfafra demo
cfafra standards
cfafra quality
pytest
```

## Annexe B — Exemple de pipeline futur

```mermaid
flowchart LR
    XBRL[XBRL / ESEF / SEC] --> RAW[Raw layer]
    CSV[CSV / Excel] --> RAW
    API[API financière] --> RAW
    RAW --> MAP[Mapping taxonomie]
    MAP --> CORE[FinancialPeriod]
    CORE --> ANALYSIS[FinancialAnalyzer]
    ANALYSIS --> REPORT[Rapport Markdown / API / Dashboard]
```

Équivalent ASCII :

```text
XBRL / ESEF / CSV / API
          │
          ▼
       Raw layer
          │
          ▼
 Mapping de taxonomie
          │
          ▼
    FinancialPeriod
          │
          ▼
   FinancialAnalyzer
          │
          ▼
Markdown / API / Dashboard
```
