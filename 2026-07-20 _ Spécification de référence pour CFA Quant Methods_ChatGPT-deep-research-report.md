# Spécification de référence pour CFA Quant Methods

## Résumé exécutif

Le projet **CFA Quant Methods** doit être conçu non comme une simple collection de fonctions financières, mais comme une **bibliothèque scientifique de référence** pour les méthodes quantitatives appliquées à la finance, avec la même ambition de **cohérence d’API, de testabilité, de documentation et de gouvernance** que scikit-learn dans le machine learning. Cette orientation est cohérente à la fois avec la philosophie historique de scikit-learn — qui met explicitement l’accent sur la facilité d’usage, la performance, la documentation et la cohérence d’API — et avec le périmètre actuel de *Quantitative Methods* dans le CFA Level I, qui couvre aujourd’hui les rendements, la valeur temps de l’argent, les statistiques, les distributions, l’estimation, les tests d’hypothèses, le risque et rendement de portefeuille, et la simulation historique. citeturn6search0turn19view0turn19view1turn25view0turn25view1

La recommandation structurante est d’adopter une **architecture hexagonale inspirée DDD**, avec un **noyau de domaine pur** centré sur les concepts financiers stables — `Instrument`, `Asset`, `CashFlow`, `Trade`, `Portfolio`, `RiskMeasure`, `MarketData`, `Factor`, `DataProvider` — et un ensemble d’**adapters** pour les couches externes, notamment les fournisseurs de données, les solveurs d’optimisation, les moteurs de backtesting, la sérialisation et les plugins. Cette séparation suit le principe original des architectures *Ports & Adapters* d’Alistair Cockburn, qui vise à rendre l’application testable et exploitable indépendamment de l’interface, de la base ou du périphérique d’exécution. citeturn14view4turn5search0turn5search6

L’API publique doit reposer sur un **double contrat**. D’une part, une **API fonctionnelle** pour les calculs déterministes, proche de NumPy, SciPy et `numpy-financial`, afin de rester lisible et pédagogique. D’autre part, une **API orientée estimateurs** compatible avec les conventions scikit-learn pour les composants fittables, transformeurs, optimiseurs et pipelines de recherche. Cette décision permet de couvrir simultanément la finance “formulaire” du CFA et les workflows modernes de data science, d’optimisation et de ML. Scikit-learn recommande en particulier des constructeurs sans logique, un `fit()` qui retourne `self`, des estimateurs composables dans `Pipeline`, et des contrôles de conformité via `check_estimator` et `parametrize_with_checks`. citeturn20view0turn20view2turn14view2turn22view0turn22view1

Le **MVP** devrait se concentrer sur huit capacités : calculs TVM et DCF, statistiques descriptives et distributions, échantillonnage et tests d’hypothèses, régression et CAPM, simulation Monte Carlo, mesures de risque de marché, optimisation de portefeuille, et notebooks pédagogiques couvrant les cas d’usage CFA. À partir de là, la version 1 peut industrialiser la couche plugins, les providers de données, le backtesting vectorisé et la conformité API scikit-like, tandis que la version 2 peut ajouter les courbes, options, factor models avancés, hiérarchisation des risques et accélération GPU. Ce séquencement est cohérent avec les bibliothèques de référence du domaine : QuantLib excelle sur la profondeur de modélisation en finance quantitative, PyPortfolioOpt sur l’optimisation de portefeuille inspirée par scikit-learn, `bt` sur la composabilité du backtesting, pyfolio sur l’analyse de performance, et Zipline Reloaded sur l’orchestration d’un moteur de simulation évènementiel. citeturn16view1turn16view0turn6search1turn16view2turn16view3turn1search1

Le principal **point de vigilance technique** concerne la compatibilité Python. Le besoin utilisateur fixe une compatibilité **Python 3.9+**, ce qui reste réalisable à court terme, mais il n’est plus aligné avec les dernières versions majeures de plusieurs dépendances fondamentales : les versions récentes de NumPy et SciPy exigent au moins Python 3.12, la dernière branche pandas exige Python 3.11, et la version actuelle de scikit-learn publiée sur PyPI exige Python 3.11, alors que des versions stables un peu plus anciennes — NumPy 1.26, SciPy 1.13, pandas 2.3, scikit-learn 1.5 — restent compatibles avec Python 3.9. Le projet doit donc formaliser une politique de support explicite, fondée sur des bornes de versions et idéalement alignée sur **Scientific Python SPEC 0**, qui recommande d’abandonner les versions de Python trois ans après leur sortie et les dépendances cœur deux ans après leur sortie. citeturn7search0turn7search1turn7search3turn13search10turn7search5turn7search13turn7search16turn13search0turn13search5turn15view0turn15view2

La **licence recommandée** est **BSD-3-Clause**, par alignement avec NumPy, pandas, SciPy, scikit-learn, statsmodels et QuantLib, ce qui réduit la friction d’adoption dans l’écosystème scientifique Python et en environnement entreprise. Une alternative défendable est Apache-2.0 si le projet souhaite privilégier plus explicitement la protection par clause de brevet, mais l’alignement culturel et technique avec l’écosystème scientifique plaide ici en faveur de BSD-3-Clause. Les identifiants de licence doivent être exprimés en **SPDX**, et le projet devrait adopter REUSE pour rendre les métadonnées de copyright et de licence explicites, machine-readables et conservées au niveau fichier. citeturn1search5turn7search7turn7search11turn7search18turn7search19turn10search0turn10search7turn24view3

En termes d’**industrialisation**, le projet doit être livré avec `pyproject.toml`, métadonnées statiques `[project]` au sens de PEP 621, versions compatibles PEP 440, builds wheels via cibuildwheel, publication PyPI via *Trusted Publishing* OIDC, recette conda-forge et une CI GitHub Actions à matrice multi-OS / multi-Python. La sécurité de la supply chain doit intégrer au minimum `pip-audit`, génération de SBOM CycloneDX, contrôle OpenSSF Scorecard, séparation entre jobs de build et jobs de publication, et refus du chargement d’artefacts pickle/joblib non fiables. citeturn18view0turn18view1turn18view2turn17view6turn17view7turn14view3turn18view5turn24view0turn24view1turn24view2turn24view4

Enfin, sur un horizon de **18 mois**, une trajectoire réaliste représente environ **26 à 34 personne-mois** d’effort utile pour atteindre une v1 robuste, documentée, testée et distributable, hors développement de modèles exotiques. En retenant un coût interne chargé hypothétique de **15 à 20 k€ par personne-mois**, le budget d’exécution se situe dans une fourchette raisonnable de **390 à 680 k€**, à laquelle il faut ajouter **15 à 20 %** de contingence, soit **450 à 820 k€** au total selon le niveau d’exigence documentaire, de QA, de CI multi-plateforme et d’animation open source. Cette estimation est une **modélisation interne** du présent document, fondée sur le backlog proposé et non sur un tarif de marché imposé.

## Sommaire détaillé

- [Cadre de référence et benchmark](#cadre-de-référence-et-benchmark)
- [Périmètre, objectifs et exigences](#périmètre-objectifs-et-exigences)
- [Ontologie et architecture cible](#ontologie-et-architecture-cible)
- [Modules, API publique et notebooks](#modules-api-publique-et-notebooks)
- [Qualité, performance, sécurité et distribution](#qualité-performance-sécurité-et-distribution)
- [Gouvernance, contribution et plan d’exécution](#gouvernance-contribution-et-plan-dexécution)
- [Annexes opérationnelles](#annexes-opérationnelles)

## Cadre de référence et benchmark

### Positionnement stratégique

Le programme CFA Level I attribue actuellement **6 à 9 %** de l’examen à *Quantitative Methods*. Les *topic outlines* 2027 montrent aussi que cette matière ne se limite plus aux seuls calculs élémentaires : elle couvre désormais explicitement les rendements, la valeur temps de l’argent, les caractéristiques statistiques des rendements, les distributions utilisées en finance, l’actualisation bayésienne, l’estimation, les tests paramétriques et non-paramétriques, le portefeuille moyenne-variance et la simulation historique. Autrement dit, le contenu pédagogique se rapproche déjà d’un socle moderne de finance quantitative appliquée. citeturn19view1turn19view0turn25view0turn25view1

Cela justifie un projet qui ne soit ni un *toy package* purement académique, ni un moteur de trading intégral, mais une **bibliothèque de méthodes quantitatives structurée**, permettant à un développeur Python expérimenté en finance de naviguer sans rupture entre les notions CFA, les primitives scientifiques Python et les cas d’usage quant réels. L’inspiration “scikit-learn pour la finance quantitative” doit être comprise comme une ambition de **discipline de conception** — API cohérente, documentation exemplaire, conventions lisibles, outillage de qualité, gouvernance explicite — et non comme une recherche d’équivalence exacte sur le plan des algorithmes. Scikit-learn s’est imposé précisément parce qu’il a privilégié l’accessibilité, la cohérence et la réutilisabilité. citeturn6search0turn14view0turn14view1

### Leçons des projets open source voisins

Les projets open source déjà établis montrent qu’aucune bibliothèque ne couvre parfaitement le besoin visé, mais chacun apporte une leçon de conception utile. QuantLib fournit un cadre complet pour la modélisation, le pricing, le trading et le risk management, avec un cœur C++ et des bindings vers Python ; PyPortfolioOpt fournit une API moderne et relativement extensible pour l’optimisation de portefeuille ; `bt` met l’accent sur des blocs de stratégie testables et composables ; pyfolio fournit des *tear sheets* orientées analyse de performance ; Zipline Reloaded reste une référence pour le backtesting évènementiel. citeturn16view1turn16view0turn16view2turn16view3turn1search1

| Projet | Cœur de valeur | Ce qui le rend instructif | Limite pour CFA Quant Methods | Licence |
|---|---|---|---|---|
| scikit-learn | API d’estimateurs, pipelines, conformité, documentation | Contrat `fit/predict/transform`, cohérence, tooling de tests | Domaine non financier | BSD-3-Clause |
| QuantLib | Pricing et risk management quantitatifs exhaustifs | Modèle de domaine riche, profondeur algorithmique | Cœur C++, courbe d’apprentissage élevée pour un public CFA | BSD modifiée |
| PyPortfolioOpt | Optimisation de portefeuille | API inspirée par scikit-like, périmètre clair, orientation prototypage | Couverture plus étroite que le besoin global | MIT |
| bt | Framework de backtesting flexible | Composabilité des blocs de stratégie | Pas de cœur statistique / finance pédagogique complet | MIT |
| pyfolio | Analytics de portefeuille | Rapports de performance et risque | Projet plus spécialisé que la bibliothèque cible | Apache-2.0 |
| Zipline Reloaded | Moteur de backtesting évènementiel | Simulation plus réaliste, pipeline marché | Plus lourd qu’un besoin pédagogique de base | Apache-2.0 |

Le tableau synthétise des sources officielles ou primaires : documentation scikit-learn, site QuantLib, documentation PyPortfolioOpt, documentation `bt`, documentation pyfolio et dépôt GitHub de Zipline Reloaded. citeturn6search0turn16view1turn1search5turn16view0turn6search1turn16view2turn16view3turn1search1turn1search11

### Principes de conception retenus

La bibliothèque doit donc reprendre de scikit-learn quatre principes structurants. Premièrement, **des objets simples et composables**. Deuxièmement, **un contrat public strict et explicite**. Troisièmement, **une conformité automatisée** aux conventions par des tests spécialisés. Quatrièmement, **une documentation qui fait partie du produit** autant que le code. Le guide développeur de scikit-learn insiste précisément sur ce point : ses conventions de classes existent pour permettre une interaction sûre avec `Pipeline`, `GridSearchCV` et les outils de sélection de modèles. citeturn14view0turn14view1turn14view2turn22view0turn22view1

Le projet doit en revanche **éviter deux erreurs fréquentes** des bibliothèques financières Python. La première est de mélanger sans séparation nette le domaine, l’I/O, l’optimisation, les providers et la visualisation, ce qui rend les tests et la maintenance coûteux. La seconde est de multiplier les fonctions ad hoc sans contrat stable, ce qui empêche l’outillage de type pipelines, sérialisation maîtrisée, benchmarking et plugins. L’architecture cible doit donc être plus proche de l’esprit *ports & adapters* que d’un simple package plat de scripts scientifiques. citeturn14view4turn5search6turn5search7

## Périmètre, objectifs et exigences

### Objectifs, public cible et limites assumées

Le public cible déclaré est composé de **développeurs Python expérimentés en finance**. La bibliothèque doit donc supposer une aisance avec `ndarray`, `DataFrame`, optimisation numérique, tests statistiques et packaging Python, tout en conservant une ergonomie pédagogique pour le lien avec le CFA. NumPy expose le type `ndarray` comme brique fondamentale du calcul scientifique, pandas structure l’ingestion, la préparation et l’analyse tabulaire, SciPy agrège distributions, tests et optimisation, et statsmodels fournit l’inférence statistique détaillée. citeturn0search1turn0search2turn11search4turn11search7

L’objectif produit est triple. Il faut d’abord **coder proprement les concepts quantitatifs du CFA**. Il faut ensuite **les relier à la pratique moderne** — risk, portfolio, simulation, optimisation, ML. Il faut enfin **offrir une base extensible** pour des wrappers, plugins et fournisseurs de données tiers. Le périmètre initial doit toutefois exclure explicitement le *live trading*, l’exécution broker, la gestion réglementaire complète des modèles internes, la connectivité propriétaire Bloomberg/Reuters et les moteurs de pricing exotiques de niveau “front-office rates/vol” ; ce choix protège la cohérence du projet et évite d’entrer trop tôt en concurrence avec QuantLib et l’écosystème de trading institutionnel. citeturn16view1turn6search0

### Exigences fonctionnelles

Le produit doit couvrir un périmètre fonctionnel qui épouse directement les learning outcomes CFA et leurs prolongements quant. Dans les grandes lignes, cela signifie : TVM et DCF, rendement et actualisation, statistiques descriptives, distributions, estimation et tests d’hypothèses, régression et CAPM, simulation Monte Carlo, risque de marché, optimisation de portefeuille, indicateurs techniques, pipelines ML et backtesting pédagogique. La présence explicite, dans les *topic outlines* CFA, des rendements, de la valeur temps, des statistiques, distributions, Bayesian updating, estimation, portefeuille moyenne-variance et historical simulation justifie ce périmètre. citeturn19view0turn25view0turn25view1

| Domaine fonctionnel | Exigences minimales | Sorties attendues |
|---|---|---|
| TVM et DCF | `pv`, `fv`, annuités, perpétuités, `npv`, `irr`, `mirr`, payback | scalaires, séries de cash-flows, tableaux d’amortissement |
| Statistiques | moyenne, géométrique, volatilité, skew, kurtosis, corrélations | `Series`, `DataFrame`, rapports descriptifs |
| Distributions | normale, lognormale, Student, chi-deux, VaR paramétrique | objets de distribution, quantiles, probabilités |
| Sampling & tests | bootstrap, intervalles de confiance, tests t, z, non paramétriques | stat, `p-value`, décision |
| Régression | OLS, CAPM, multi-factor simple | coefficients, diagnostics, résidus |
| Monte Carlo | GBM, simulation de distributions, scénarios de pertes | chemins simulés, VaR/CVaR simulées |
| Risk | VaR, CVaR, drawdown, Sharpe, Sortino | séries et mesures agrégées |
| Portfolio | performances, matrice de covariance, MVO, frontier, contraintes | poids, frontier, diagnostics |
| ML | transformers financiers, features de rendement, pipelines | artefacts compatibles scikit |
| Backtesting | moteur vectorisé MVP, reporting, coûts simples | courbes, métriques, tear sheets légers |

Cette traduction fonctionnelle s’appuie sur le curriculum CFA et l’écosystème scientifique officiel Python. citeturn19view0turn11search3turn11search4turn4search4turn11search2turn11search0

### Exigences non fonctionnelles

Le projet ne peut être crédible qu’avec des exigences non fonctionnelles fortes. La plus importante est la **correction numérique** : chaque primitive doit être testée contre des cas analytiques, des références `numpy-financial`, SciPy, statsmodels ou des jeux de données de validation. La seconde est la **stabilité d’API** : les objets publics doivent suivre des contrats documentés et versionnés. La troisième est la **reproductibilité** : gestion explicite du `random_state`, sérialisation limitée à des cas sûrs, environnements figés pour les builds et benchmarks. La quatrième est la **portabilité** : Linux, macOS et Windows doivent être de première classe en CI, conformément aux pratiques de GitHub Actions et des templates scikit-learn. citeturn16view5turn11search4turn11search2turn17view6turn14view1

| Exigence | Cible recommandée |
|---|---|
| Stabilité API | sémantique publique documentée et versionnée ; dépréciations sur 2 releases |
| Qualité | couverture de code ≥ 90 % sur le noyau math/risk/portfolio |
| Reproductibilité | `random_state` partout où l’aléa intervient ; notebooks rejouables |
| Portabilité | Linux + macOS + Windows en CI |
| Documentation | API reference + user guide + notebooks + gallery |
| Performance | budget de régression mesuré sur microbenchmarks et benchmarks historiques |
| Sécurité | audit dépendances, SBOM, scorecard, publication sans secrets statiques |
| Extensibilité | ports documentés + système plugins standardisé |

### Compatibilité Python et stratégie de dépendances

La contrainte **Python 3.9+** est un engagement de compatibilité, pas un choix neutre. Aujourd’hui, les toutes dernières branches de NumPy, SciPy, pandas et scikit-learn ont déjà relevé leurs planchers de version Python ; en parallèle, des versions immédiatement antérieures restent compatibles avec Python 3.9. La stratégie recommandée est donc de **dissocier compatibilité produit et latest-only dependencies**. Le produit peut annoncer “Python 3.9+” pour le MVP, à condition de tester explicitement des bornes maximales et de publier des *constraints files* ou des extras compatibles. À moyen terme, l’alignement sur SPEC 0 conduira logiquement à abandonner Python 3.9 puis 3.10 dans des versions ultérieures. citeturn7search0turn7search1turn7search3turn13search10turn7search5turn7search13turn7search16turn13search0turn13search5turn15view0

| Politique | MVP recommandé | Trajectoire |
|---|---|---|
| Python support | 3.9 à 3.12 | 3.10+ en v1.x avancée, 3.11+ en v2 |
| NumPy | `>=1.26,<2.3` | relever selon SPEC 0 |
| SciPy | `>=1.12,<1.15` | relever avec nouvelles roues disponibles |
| pandas | `>=2.2,<3.0` | passage à 3.x quand 3.9 sera abandonné |
| scikit-learn | `>=1.5,<1.7` | suivi progressif des versions stables |
| statsmodels | `>=0.14` | maintien selon compatibilités Python |
| numpy-financial | `>=1.0` | ou `>=2.0` dès passage à Python 3.10+ |

Ce tableau est une **recommandation de design** déduite des versions documentées officiellement et du besoin de support 3.9+. citeturn7search5turn7search13turn7search16turn13search0turn13search3turn7search4turn15view0

## Ontologie et architecture cible

### Ontologie de domaine

La modélisation du domaine doit être explicite dès le départ, parce que la finance quantitative souffre particulièrement des ambiguïtés de vocabulaire. Le projet devrait adopter une **ubiquitous language** stable, organisée autour d’objets de domaine simples et bien séparés : `Instrument`, `Asset`, `Bond`, `Option`, `Trade`, `CashFlow`, `Market`, `Quote`, `Portfolio`, `Position`, `Factor`, `RiskMeasure`, `Scenario`, `DataProvider`. La logique DDD recommande précisément de découper les grands modèles en *bounded contexts* pour éviter que les mêmes termes signifient des choses différentes selon les modules. citeturn5search0turn5search5

Les **entités** sont les objets à identité durable : `Instrument`, `Trade`, `Portfolio`, `Position`, `MarketDataSet`, `DataProviderRegistration`. Les **value objects** décrivent des mesures immuables : `Money`, `Rate`, `Return`, `Volatility`, `ConfidenceLevel`, `TimeGrid`, `CurrencyPair`, `Maturity`, `Strike`, `Tenor`. Les **services de domaine** portent les calculs : `DiscountingService`, `RiskEngine`, `SimulationEngine`, `OptimizationEngine`, `FactorModelService`, `BacktestEngine`. Cette séparation réduit le couplage et facilite la testabilité du domaine pur. citeturn23view0turn5search6

```mermaid
erDiagram
    INSTRUMENT ||--o{ ASSET : specializes
    INSTRUMENT ||--o{ BOND : specializes
    INSTRUMENT ||--o{ OPTION : specializes
    PORTFOLIO ||--o{ POSITION : contains
    POSITION }o--|| INSTRUMENT : references
    TRADE }o--|| INSTRUMENT : executes_on
    TRADE }o--|| PORTFOLIO : booked_into
    CASHFLOW }o--|| INSTRUMENT : generated_by
    MARKET ||--o{ QUOTE : publishes
    QUOTE }o--|| INSTRUMENT : prices
    FACTOR ||--o{ FACTOR_EXPOSURE : explains
    PORTFOLIO ||--o{ FACTOR_EXPOSURE : has
    RISK_MEASURE }o--|| PORTFOLIO : evaluates
    DATA_PROVIDER ||--o{ DATASET : serves
    DATASET }o--o{ QUOTE : contains
```

### Bounded contexts proposés

Le design DDD doit être structuré en **six bounded contexts** principaux.

Le contexte **Instrument & Contracts** gère les définitions de `Bond`, `Option`, `Equity`, `Index`, `CashFlowSchedule`. Le contexte **Market Data** gère `Quote`, `PriceSeries`, `ReturnSeries`, `FactorSeries`, calendriers, fréquences, provenance. Le contexte **Analytics** regroupe les calculs statiques et statistiques : TVM, DCF, distributions, régressions, tests. Le contexte **Risk & Simulation** porte VaR, CVaR, drawdowns, stress et scénarios Monte Carlo. Le contexte **Portfolio & Optimization** gère positions, agrégation et solveurs. Enfin, le contexte **Research Workflows** englobe ML, backtesting, notebooks et évaluations reproductibles. Cette découpe limite les dépendances transverses et cadre la croissance future vers Level II et modèles avancés. citeturn5search0turn14view4turn16view0turn16view1

### Architecture hexagonale cible

L’architecture cible doit respecter un principe simple : **le domaine ne dépend de rien d’externe**. Les ports décrivent des besoins abstraits, les adapters branchent ces besoins sur des implémentations concrètes. Cockburn définit précisément le pattern pour que l’application puisse fonctionner sans UI ni base, avec des tests automatiques et une substituabilité des technologies externes. citeturn14view4

```mermaid
flowchart LR
    subgraph Entrées
        NB[Notebooks]
        PY[API Python]
        CLI[CLI]
        SK[Pipeline scikit-learn]
    end

    subgraph Application
        UC[Use Cases]
        ORCH[Orchestrateurs]
    end

    subgraph Domaine
        ONTO[Entities & Value Objects]
        CM[Core Math]
        FM[Financial Models]
        RK[Risk]
        PT[Portfolio]
        ML[ML]
        BT[Backtesting]
    end

    subgraph Ports
        MDP[(MarketDataPort)]
        OPP[(OptimizationPort)]
        REP[(ArtifactRepositoryPort)]
        PRP[(PricingPort)]
        PLG[(PluginRegistryPort)]
        OBS[(TelemetryPort)]
    end

    subgraph Adaptateurs
        CSV[CSV/Parquet Adapter]
        WEB[Provider Adapter]
        SCIPY[SciPy Optimizer]
        CVXPY[CVXPY Optimizer]
        FS[Filesystem/Model Store]
        EP[Entry points / pluggy]
        LOG[Logging / Metrics]
    end

    Entrées --> Application
    Application --> Domaine
    Domaine --> Ports
    Ports --> Adaptateurs
```

### Principe des ports et plugins

Le système de plugins ne doit pas être bricolé autour d’imports dynamiques maison. L’approche recommandée est de s’appuyer sur **deux standards éprouvés**. D’abord, les **entry points** de PyPA, qui permettent à une distribution installée d’annoncer les composants qu’elle fournit à d’autres programmes ; la spécification recommande même que les groupes soient nommés avec un préfixe propriétaire de type nom PyPI pour éviter les collisions. Ensuite, un noyau d’exécution de hooks via **pluggy**, qui constitue le cœur du système de plugins de pytest et est spécifiquement conçu pour les *host programs* extensibles. citeturn17view5turn16view7

Le registre plugins devrait donc combiner : **découverte via entry points**, **validation du contrat via protocoles Python**, et **hook execution** via pluggy pour les cas dynamiques. Cette combinaison est supérieure à une simple arborescence de modules facultatifs, car elle permet l’installation séparée d’extensions `cfaqm-yfinance`, `cfaqm-fred`, `cfaqm-blp`, `cfaqm-cuda`, `cfaqm-hrp`, sans polluer le cœur produit. citeturn17view5turn16view7

### Diagramme de séquence principal

Le scénario prioritaire à optimiser est celui d’un notebook utilisateur qui récupère des données, calcule des features, ajuste un modèle de risque, optimise un portefeuille puis lance un backtest. Ce type d’enchaînement est précisément ce qu’autorise l’architecture scikit-like avec pipelines et objets composables. citeturn14view2turn11search10

```mermaid
sequenceDiagram
    participant U as Utilisateur
    participant N as Notebook
    participant P as DataProviderAdapter
    participant A as Application Service
    participant D as Domaine Analytics
    participant O as OptimizationPort
    participant B as BacktestEngine
    participant R as RiskEngine

    U->>N: lance étude quantitative
    N->>P: fetch(symbols, start, end)
    P-->>N: PriceSeries / DataFrame
    N->>A: build_returns_and_features(data)
    A->>D: fit statistics / regressions
    D-->>A: estimators + diagnostics
    N->>A: optimize_portfolio(objective, constraints)
    A->>O: solve(problem)
    O-->>A: weights
    N->>B: run(strategy, weights, data)
    B->>R: evaluate(path, pnl)
    R-->>B: VaR / CVaR / drawdown
    B-->>N: performance report
```

## Modules, API publique et notebooks

### Cartographie modulaire

La bibliothèque doit être découpée en modules orientés responsabilités, non en simple juxtaposition de chapitres CFA. L’objectif n’est pas de nier la pédagogie du curriculum, mais de l’encoder dans une architecture logicielle durable. Les briques officielles des bibliothèques scientifiques montrent déjà une spécialisation claire : `numpy-financial` pour les calculs financiers élémentaires, `scipy.stats` pour distributions et tests, `scipy.optimize` et CVXPY pour optimisation, statsmodels pour l’inférence, scikit-learn pour les estimateurs et pipelines. citeturn16view5turn11search4turn4search4turn2search0turn11search2turn14view0

| Module cible | Rôle | Dépendances principales | Style d’API |
|---|---|---|---|
| `cfaqm.core` | types, validation, temps, unités, random state | Python stdlib, NumPy | fonctions + dataclasses |
| `cfaqm.math` | stats de base, sampling, algebra, distributions | NumPy, SciPy | fonctions |
| `cfaqm.financial` | TVM, DCF, cash-flows, returns | NumPy, numpy-financial | fonctions + objets |
| `cfaqm.risk` | VaR, CVaR, drawdown, risk attribution | NumPy, pandas, SciPy | fonctions + estimateurs |
| `cfaqm.portfolio` | matrices de covariance, efficient frontier, contraintes | NumPy, SciPy, CVXPY | estimateurs + solveurs |
| `cfaqm.models` | OLS, CAPM, factor models simples | statsmodels, scikit-learn | estimateurs |
| `cfaqm.montecarlo` | GBM, scénarios, stress, pricing simple | NumPy, SciPy | estimateurs + simulateurs |
| `cfaqm.indicators` | SMA, EMA, RSI, MACD, signaux | pandas, NumPy | transformers |
| `cfaqm.ml` | pipelines et features financières | scikit-learn, pandas | transformers/estimators |
| `cfaqm.backtesting` | moteur vectorisé, métriques, coûts, rapports | pandas, NumPy | moteur + reports |
| `cfaqm.data` | loaders, normalisation, providers | pandas, pyarrow facultatif | adapters |
| `cfaqm.plugins` | découverte et hooks | importlib.metadata, pluggy | registry |

### Contrat d’API publique

L’API publique doit être divisée en trois couches de lecture.

La première couche est une **API fonctionnelle** simple, stable et explicite, pour les calculs usuels :

```python
from cfaqm.financial.tvm import present_value, future_value, annuity_pv
from cfaqm.financial.dcf import npv, irr
from cfaqm.math.stats import descriptive_summary
from cfaqm.risk.var import historical_var, parametric_var
```

La seconde couche est une **API d’objets de domaine** :

```python
from cfaqm.core.types import Rate, Money
from cfaqm.financial.cashflows import CashFlowSeries
from cfaqm.portfolio.domain import Portfolio, Position
```

La troisième couche est une **API d’estimateurs scikit-compatibles** pour les objets qui apprennent, transforment ou optimisent :

```python
from cfaqm.risk import HistoricalVaREstimator
from cfaqm.models import CAPMRegressor
from cfaqm.portfolio import MeanVarianceOptimizer
from cfaqm.ml import ReturnFeatureTransformer
```

Ce design suit le modèle scikit-learn, où les estimateurs implémentent `fit`, les predictors implémentent `predict`, les transformers implémentent `transform`, et les objets intermédiaires restent composables dans `Pipeline`. citeturn14view0turn11search0turn11search1turn11search21

### Signatures recommandées

Le niveau de spécification doit aller jusqu’aux signatures. Cela réduit les ambiguïtés précoces et permet d’écrire très tôt les tests de conformité.

```python
# cfaqm.financial.tvm
def present_value(
    future_value: float | np.ndarray,
    rate: float | np.ndarray,
    periods: int | np.ndarray,
) -> float | np.ndarray: ...

def future_value(
    present_value: float | np.ndarray,
    rate: float | np.ndarray,
    periods: int | np.ndarray,
) -> float | np.ndarray: ...

# cfaqm.financial.dcf
def npv(
    rate: float,
    cashflows: "ArrayLike",
    *,
    start_at_zero: bool = True,
) -> float: ...

def irr(
    cashflows: "ArrayLike",
    *,
    guess: float | None = None,
) -> float: ...
```

```python
# cfaqm.models.capm
class CAPMRegressor(BaseEstimator):
    def __init__(self, fit_intercept: bool = True): ...
    def fit(self, X, y=None): ...
    def predict(self, X): ...
    @property
    def beta_(self) -> float: ...
    @property
    def alpha_(self) -> float: ...
```

```python
# cfaqm.portfolio.mvo
class MeanVarianceOptimizer(BaseEstimator):
    def __init__(
        self,
        objective: str = "max_sharpe",
        risk_free_rate: float = 0.0,
        weight_bounds: tuple[float, float] = (0.0, 1.0),
        solver: str = "scipy",
        allow_short: bool = False,
    ): ...
    def fit(self, X, y=None): ...
    def allocate(self) -> np.ndarray: ...
    def frontier(self, n_points: int = 50) -> pd.DataFrame: ...
```

```python
# cfaqm.backtesting.vectorized
class VectorBacktester:
    def __init__(
        self,
        transaction_cost_bps: float = 0.0,
        rebalance: str = "M",
        slippage_model: str = "none",
    ): ...
    def run(
        self,
        prices: pd.DataFrame,
        target_weights: pd.DataFrame,
    ) -> "BacktestResult": ...
```

Ces signatures sont volontairement alignées sur les conventions scikit-learn : constructeur déclaratif, logique métier dans `fit` et méthodes d’usage, paramètres stables et inspectables via `get_params`/`set_params`. citeturn20view0turn20view2turn22view0

### Conventions de design de l’API

Les règles suivantes doivent être **normatives** dans la documentation de projet.

Le constructeur `__init__` ne doit contenir **aucune logique**, même pas de validation d’entrée ; tous les paramètres doivent être exposés tels quels comme attributs de l’instance. La méthode `fit()` doit **retourner `self`**. Les estimateurs doivent accepter `y=None` quand cela aide la composition en pipeline, même pour des transformers non supervisés. Les classes doivent hériter de `BaseEstimator` et, si nécessaire, de `TransformerMixin` ou des mixins appropriés, conformément aux recommandations du guide développeur de scikit-learn. citeturn20view0turn20view2turn14view1

### Plugins et fournisseurs de données

L’API provider doit être contractuelle et non concrète.

```python
from typing import Protocol

class MarketDataProvider(Protocol):
    def fetch_prices(
        self,
        symbols: list[str],
        start: str,
        end: str,
        *,
        fields: tuple[str, ...] = ("close",),
    ) -> pd.DataFrame: ...
```

Un plugin provider pourra être déclaré par un *entry point* du type :

```toml
[project.entry-points."cfaqm.providers"]
yfinance = "cfaqm_yfinance.provider:YFinanceProvider"
fred = "cfaqm_fred.provider:FredMacroProvider"
```

Cette approche est directement compatible avec la spécification PyPA des *entry points* et permet à la bibliothèque hôte de découvrir des composants fournis par d’autres distributions. citeturn17view5

### Exemples de notebooks pédagogiques

Les notebooks doivent faire partie intégrante de la proposition de valeur, parce que scikit-learn et l’écosystème scientifique ont montré qu’une bonne galerie d’exemples vaut souvent autant que l’API seule. Le template scikit-learn-contrib met d’ailleurs explicitement à disposition une structure de documentation, une suite de tests, des scripts de CI et des exemples publiables sur PyPI. citeturn14view1turn5search8

| Notebook | Objectif pédagogique | Librairies illustrées |
|---|---|---|
| `01_tvm_dcf.ipynb` | TVM, annuités, DCF, IRR | NumPy, numpy-financial |
| `02_returns_stats.ipynb` | rendements, volatilité, corrélations | pandas, NumPy |
| `03_distributions_sampling.ipynb` | lois, bootstrap, IC | SciPy |
| `04_hypothesis_regression.ipynb` | tests t, OLS, CAPM | SciPy, statsmodels |
| `05_monte_carlo_var.ipynb` | GBM, scénarios, VaR/CVaR | NumPy, SciPy |
| `06_portfolio_optimization.ipynb` | MVO, frontier, contraintes | SciPy, CVXPY, PyPortfolioOpt |
| `07_indicators_backtest.ipynb` | SMA/EMA/RSI/MACD + backtest vectorisé | pandas |
| `08_ml_pipeline_finance.ipynb` | features, pipeline, CV temporelle, classif directionnelle | scikit-learn |

### Snippets Python illustratifs

La bibliothèque doit être capable de dialoguer naturellement avec les outils standards de l’écosystème. Voici le type de snippets que la documentation de v1 doit inclure.

```python
import numpy as np
import numpy_financial as npf

cashflows = np.array([-1_000, 250, 300, 350, 400])
value = npf.npv(0.08, cashflows)
rate = npf.irr(cashflows)
```

Le rôle de `numpy-financial` comme remplaçant des anciennes fonctions financières de NumPy est explicitement documenté, avec `pv`, `fv`, `irr`, `mirr`, `npv` comme primitives de base. citeturn16view5

```python
import pandas as pd
from scipy import stats

returns = pd.Series([0.01, -0.015, 0.008, 0.022, -0.004])
summary = {
    "mean": returns.mean(),
    "std": returns.std(ddof=1),
    "skew": stats.skew(returns),
    "kurtosis": stats.kurtosis(returns),
}
```

pandas documente l’analyse tabulaire et SciPy concentre distributions, statistiques résumées et tests — un duo naturel pour la partie descriptive et inférentielle du projet. citeturn0search2turn11search4

```python
import statsmodels.api as sm

X = sm.add_constant(factor_returns)
model = sm.OLS(asset_returns, X).fit()
beta = model.params["market"]
```

statsmodels fournit précisément les objets d’inférence détaillée nécessaires aux modules `regression`, `hypothesis` et `factor models`. citeturn11search2turn7search19

```python
import cvxpy as cp
import numpy as np

w = cp.Variable(n_assets)
ret = mu @ w
risk = cp.quad_form(w, Sigma)
problem = cp.Problem(cp.Maximize(ret - risk_aversion * risk), [cp.sum(w) == 1, w >= 0])
problem.solve()
```

CVXPY permet d’exprimer les problèmes convexes dans une forme proche des mathématiques selon les règles de *disciplined convex programming*, ce qui en fait un backend très adapté aux optimisations sous contraintes. citeturn2search0turn16view4

```python
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

pipe = Pipeline([
    ("features", ReturnFeatureTransformer(lags=5)),
    ("clf", LogisticRegression(max_iter=1000)),
])
pipe.fit(prices, y)
```

`Pipeline` permet d’enchaîner validators, transformers et estimateurs dans une seule composition, ce qui rend très naturelle l’intégration des objets financiers dans des workflows ML reproductibles. citeturn14view2turn11search10

## Qualité, performance, sécurité et distribution

### Conventions de code et de documentation

Le projet doit adopter des conventions strictes, lisibles et proches des standards de l’écosystème scientifique Python. Les objets publics doivent être typés, les docstrings documentées au moins au niveau des paramètres, de la valeur retournée, des hypothèses numériques et des unités. Les noms doivent être explicites, les suffixes `_` réservés aux attributs appris après `fit`, et les conversions implicites d’unités ou de fréquences interdites sans paramètre explicite. Cette discipline suit l’exemple scikit-learn, qui distingue très clairement paramètres de construction et attributs appris. citeturn20view0turn14view1

Il faut recommander une pile minimale `ruff` + `mypy` + `pre-commit`. `pre-commit` existe précisément pour gérer l’installation et l’exécution de hooks de validation avant chaque commit, quels que soient les langages et dépendances annexes. En pratique, cette couche réduit drastiquement les défauts triviaux entrants dans les PR. citeturn12search4

### Stratégie de tests

La pyramide de tests doit comprendre **quatre niveaux**.

Le premier niveau est le **test unitaire** de primitives déterministes. Il couvre par exemple `pv`, `fv`, `npv`, `irr`, covariance, quantiles, drawdown et contraintes de solveurs. `pytest` fournit les fondations de ce socle, y compris `approx()` pour les flottants et les fixtures temporaires pour les tests fonctionnels. citeturn21view2turn21view0

Le deuxième niveau est le **test d’intégration**. Il vérifie qu’un provider rend bien un `DataFrame` compatible, qu’un optimizer lit correctement une matrice de covariance calculée ailleurs, qu’un backtest produit des métriques cohérentes, et qu’un notebook clé s’exécute de bout en bout sur un petit dataset figé. `pytest` documente explicitement les patterns utiles pour fixtures, paramétrisation et environnements temporaires. citeturn21view1turn21view0

Le troisième niveau est le **property-based testing** avec Hypothesis. Cet outil est conçu précisément pour vérifier qu’une propriété doit être vraie sur l’ensemble d’un domaine d’entrée, y compris sur des cas extrêmes que l’auteur n’aurait pas anticipés. Pour une bibliothèque quantitative, c’est un multiplicateur de robustesse majeur : monotonicité de `pv` selon le taux, positivité de la variance, invariance de certaines transformations, cohérence des contraintes de portefeuille, ordre des quantiles. citeturn17view3turn2search23

Le quatrième niveau est le **test de conformité aux conventions scikit** pour tout objet affiché comme estimateur compatible. `check_estimator` exécute une suite étendue de contrôles d’API, de validation des entrées et de formes, et `parametrize_with_checks` fournit la version pytest pour multiplier les vérifications sur plusieurs classes. Cette couche doit être obligatoire pour tous les `Transformer`, `Regressor`, `RiskEstimator`, `OptimizerEstimator` et objets destinés à entrer dans les `Pipeline`. citeturn22view0turn22view1turn14view1

### CI/CD et publication

La chaîne CI/CD recommandée repose sur **GitHub Actions**. Les workflows doivent utiliser une **stratégie matricielle** multi-plateforme et multi-version Python, car GitHub documente explicitement ce mécanisme comme la manière standard de générer des variantes de jobs selon les combinaisons `os × version`. Ce point est essentiel pour la crédibilité d’une bibliothèque scientifique portable. citeturn17view6

Les builds de distributions doivent utiliser **cibuildwheel** quand des extensions compilées deviennent nécessaires. L’outil est explicitement conçu pour construire et tester des wheels sur Linux, macOS et Windows ; sa documentation souligne aussi un point de sécurité important : les jobs qui construisent les distributions ne doivent pas être les mêmes que ceux qui les publient, et les secrets doivent être traités avec le principe du moindre privilège. citeturn17view7

La publication sur PyPI doit passer par **Trusted Publishing**. PyPI documente ce mécanisme OIDC comme une façon d’éliminer les tokens API statiques au profit d’identités CI à durée de vie courte, ce qui réduit clairement la surface d’attaque de la publication. citeturn14view3

Pour la distribution Conda, la trajectoire standard passe par **conda-forge staged-recipes**, qui est explicitement décrit comme la porte d’entrée obligatoire des packages publiés sur conda-forge. Une fois la recette acceptée, elle devient un *feedstock* autonome. citeturn18view5turn18view4

### Packaging, métadonnées et versioning

Le projet doit être livré avec un `pyproject.toml` unique et canonique. Le guide PyPA recommande la présence de `[build-system]`, tandis que PEP 621 spécifie le stockage des *core metadata* dans `[project]` et insiste sur l’intérêt des métadonnées statiques, à la fois plus rapides, plus déterministes et moins ambiguës. Les versions doivent rester compatibles avec **PEP 440**. citeturn18view0turn18view1turn18view2

La politique de versionnement recommandée est la suivante : **SemVer dans l’intention, PEP 440 dans l’encodage**. En pratique, cela signifie que les dépréciations et ruptures d’API sont pilotées comme des changements *major/minor/patch*, mais que les versions publiées restent formellement PEP 440-compliant. SemVer rappelle d’ailleurs qu’une API publique claire est le prérequis d’un versionnement significatif. citeturn12search0turn18view2

### Performance, profiling et benchmarks

Le cœur de performance doit être pensé en **trois étages**.

Le premier étage est le **profiling standard** avec `cProfile`, recommandé par la documentation Python pour la plupart des usages de profilage déterministe. Il doit être activable facilement sur notebooks, scripts et benchmarks. citeturn17view4

Le deuxième étage est le **microbenchmarking de PR** avec `pytest-benchmark` ou `timeit`. Le premier s’intègre naturellement à pytest et offre calibration, statistiques et export ; le second reste utile pour des micro-mesures simples issues de la bibliothèque standard. citeturn26search2turn26search3

Le troisième étage est le **benchmark historique** avec `asv`, qui est précisément l’outil utilisé ou documenté par des projets comme NumPy et SciPy pour suivre les régressions au cours du temps. Pour une bibliothèque scientifique à ambition durable, c’est la meilleure solution pour détecter les dérives de performances entre releases. citeturn26search0turn26search6turn26search16

Le plan de benchmarks doit couvrir au minimum : TVM vectorisé, covariance/corrélation, bootstrap, calcul de VaR paramétrique et historique, génération de chemins GBM, solveurs de portefeuille et rebalancement de backtest. Les métriques de sortie doivent inclure temps, allocations, mémoire et stabilité numérique sous plusieurs tailles de matrice et plusieurs backends BLAS.

### Parallélisation et GPU

Scikit-learn distingue explicitement trois sources de parallélisme : **joblib**, **OpenMP** et **BLAS**. Sa documentation précise aussi que le paramètre `n_jobs` ne pilote que le parallélisme géré par joblib, et non les threads OpenMP ou BLAS. Cette nuance doit être reprise telle quelle dans la documentation du projet, faute de quoi les utilisateurs mélangeront très vite les causes de surconsommation CPU. citeturn14view7

Pour l’implémentation, la recommandation est la suivante. Le **MVP** doit rester d’abord vectorisé NumPy/pandas/SciPy. Ensuite, les modules naturellement *embarrassingly parallel* — bootstrap, simulations Monte Carlo, scans de frontier, backtests de grilles — peuvent exposer `n_jobs` via joblib. Joblib documente d’ailleurs la gestion des workers, le débogage plus lisible et l’usage efficace de la mémoire partagée pour les grandes structures NumPy. citeturn17view0turn17view1

Le **GPU** doit être traité comme un **extra optionnel**, pas comme une dépendance cœur. CuPy se présente explicitement comme un backend très compatible NumPy/SciPy, souvent substituable en changeant simplement `numpy` en `cupy`, ce qui en fait un candidat naturel pour les simulations massives et certaines métriques vectorisées. Numba peut rester un accélérateur CPU optionnel pour les kernels chauds ; sa documentation met en avant le `@jit` et la parallélisation CPU automatique dans certaines conditions. citeturn16view6turn4search16turn4search1

### Sécurité logicielle et sécurité des artefacts

Le projet doit distinguer **sécurité de la supply chain**, **sécurité de publication** et **sécurité d’exécution**.

Pour la supply chain, `pip-audit` est recommandé parce qu’il scanne les environnements Python à la recherche de vulnérabilités connues à partir de la *Python Packaging Advisory Database*. Il sait en outre produire des SBOM CycloneDX XML ou JSON. En complément, l’outillage CycloneDX Python permet de générer des SBOM complets centrés environnement Python. OpenSSF Scorecard peut ensuite servir de mesure automatisée de posture sécurité open source. citeturn24view0turn24view1turn24view2

Pour la publication, Trusted Publishing OIDC doit être la voie par défaut, avec séparation stricte build/publish. Pour la gestion des licences, REUSE permet d’exprimer des informations de copyright et de licence non ambiguës, machine-readables et conservées au niveau fichier. citeturn14view3turn24view3turn17view7

Pour l’exécution, il faut documenter explicitement que **pickle** et **joblib** peuvent exécuter du code arbitraire au chargement d’artefacts non fiables. La documentation scikit-learn le formule sans ambiguïté ; elle cite aussi `skops.io` comme alternative plus sûre pour le partage de modèles. Pour une bibliothèque quant, cette prudence est capitale dès qu’un utilisateur veut partager des pipelines ou des optimiseurs sérialisés. citeturn24view4

## Gouvernance, contribution et plan d’exécution

### Modèle de gouvernance open source

Le projet doit se doter d’une gouvernance explicite dès les premières releases publiques. Scikit-learn formalise une communauté **méritocratique et fondée sur le consensus**, avec des rôles distingués entre contributeurs, core contributors et comité technique. NumPy insiste sur le caractère **community-owned et community-run**, et pandas place au cœur de sa gouvernance l’**openness**, la **transparency** et l’**institutional neutrality**. Ces trois références convergent vers une même leçon : un projet scientifique durable ne peut pas dépendre d’une gouvernance implicite. citeturn14view5turn23view0turn23view1

La structure recommandée pour CFA Quant Methods est la suivante : **Contributors**, **Maintainers**, **Steering Committee**, avec un **Release Manager** tournant et un **Architecture Working Group** responsable des ADR majeures. Les décisions courantes doivent être prises par consensus simple entre maintainers actifs ; les changements d’architecture, de licence, de politique de support Python ou de contrats d’API publics doivent passer par une ADR approuvée par le comité de pilotage.

### Guide de contribution

Le guide de contribution doit inclure, au minimum, l’installation locale, la politique de branches, les standards de code, la structure des tests, la manière d’ajouter un notebook, la procédure de benchmark, la politique de documentation et le protocole d’acceptation des plugins tiers. Le projet-template de l’écosystème scikit-learn montre d’ailleurs qu’un package de qualité attend de ses contributeurs non seulement du code, mais aussi des tests, de la doc, des exemples et des scripts de CI. citeturn14view1turn5search8

La contribution devrait être organisée autour de *pull requests* petites et réversibles, avec obligation de news fragment ou changelog entry, revue par au moins un maintainer et vérification automatique des tests, du lint, du typage et des benchmarks sensibles.

### Roadmap recommandée sur 18 mois

```mermaid
gantt
    title CFA Quant Methods Roadmap 18 mois
    dateFormat  YYYY-MM-DD
    axisFormat  %b %Y

    section Fondation
    ADR initiales et ontologie            :a1, 2026-09-01, 2026-10-15
    Restructuration package / pyproject   :a2, 2026-09-15, 2026-11-15
    CI minimale et qualité                :a3, 2026-10-01, 2026-12-01

    section MVP analytique
    Core Math + Financial                 :b1, 2026-11-01, 2027-02-01
    Stats + Hypothesis + Regression       :b2, 2026-12-01, 2027-03-15
    Monte Carlo + Risk                    :b3, 2027-01-15, 2027-04-15
    Portfolio MVP                         :b4, 2027-02-15, 2027-05-15

    section Expérience développeur
    API scikit-compatible                 :c1, 2027-03-01, 2027-06-15
    Notebooks et docs galerie             :c2, 2027-03-15, 2027-07-15
    Backtesting vectorisé MVP             :c3, 2027-04-01, 2027-07-31

    section Industrialisation
    Plugins + providers                   :d1, 2027-06-01, 2027-09-15
    Packaging PyPI + conda-forge          :d2, 2027-06-15, 2027-09-30
    Benchmarks + profiling                :d3, 2027-07-01, 2027-10-15
    Hardening sécurité                    :d4, 2027-07-15, 2027-10-31

    section Releases
    MVP public                            :milestone, m1, 2027-05-31, 1d
    v1.0 RC                               :milestone, m2, 2027-11-15, 1d
    v1.0 GA                               :milestone, m3, 2028-02-15, 1d
```

### Milestones et backlog structurants

| Milestone | Résultat attendu | Critère de sortie |
|---|---|---|
| MVP interne | noyau math/finance/risk/portfolio, CI, docs de base | couverture ≥ 85 %, exemples exécutables |
| MVP public | package installable PyPI test, notebooks principaux | API documentée, premiers utilisateurs externes |
| v1.0 RC | plugins, providers, benchmarks, backtesting MVP | compatibilité 3 OS, release candidate stable |
| v1.0 GA | documentation de référence, gouvernance, contribution, conda-forge | distribution complète et cycle de release établi |

Le backlog détaillé peut être structuré en **epics** : *Core Domain*, *Financial Analytics*, *Statistical Inference*, *Risk & Simulation*, *Portfolio Optimization*, *ML & Pipelines*, *Backtesting*, *Data Providers*, *Docs & Gallery*, *Release Engineering*, *Security & Compliance*, *Community*. Chaque epic doit comporter des user stories testables, un owner, une mesure de done et une référence d’ADR si la story modifie un contrat public.

### Matrice RACI cible

| Workstream | Product/Architecture | Lead Maintainer | Quant Engineer | MLOps/Infra | Docs/DevRel | Community/Release |
|---|---|---|---|---|---|---|
| Ontologie et ADR | A | R | C | C | I | I |
| Core Math / Financial | C | A | R | I | C | I |
| Risk / Portfolio | C | A | R | I | C | I |
| API scikit-like | A | R | C | C | I | I |
| CI/CD / packaging | I | C | I | A/R | I | C |
| Documentation / notebooks | C | I | C | I | A/R | C |
| Releases PyPI / conda | I | C | I | R | I | A |
| Gouvernance / contributions | C | C | I | I | C | A/R |

**A** = accountable, **R** = responsible, **C** = consulted, **I** = informed.

### Estimation d’effort et budget

| Lot | Personne-mois |
|---|---:|
| Cadrage / ontologie / ADR | 2 à 3 |
| Refactor architecture & packaging | 3 à 4 |
| Core Math + Financial | 3 à 4 |
| Stats / inference / regression | 3 à 4 |
| Risk / Monte Carlo / Portfolio | 5 à 6 |
| API sklearn-like / plugins | 3 à 4 |
| Backtesting MVP | 2 à 3 |
| Docs / notebooks / examples | 3 à 4 |
| CI/CD / sécurité / distribution | 2 à 3 |
| Gouvernance / DevRel / release | 1 à 2 |

Un total réaliste se situe donc autour de **26 à 34 personne-mois**. Le chiffrage interne suivant sert de base de pilotage :

| Scénario | PM | Coût unitaire chargé | Sous-total | Contingence | Total |
|---|---:|---:|---:|---:|---:|
| Bas | 26 | 15 k€ | 390 k€ | 15 % | 448,5 k€ |
| Central | 30 | 17 k€ | 510 k€ | 18 % | 601,8 k€ |
| Haut | 34 | 20 k€ | 680 k€ | 20 % | 816 k€ |

### Plan de migration depuis le package ZIP existant

L’audit local du **ZIP existant** montre un package encore **pédagogique et plat**, avec des modules fonctionnels (`tvm.py`, `dcf.py`, `statistics.py`, `probability.py`, `distributions.py`, `sampling.py`, `hypothesis.py`, `regression.py`, `monte_carlo.py`, `risk.py`, `portfolio.py`, `technical.py`, `ml.py`), quelques exemples, des tests unitaires simples et un `pyproject.toml` orienté `setuptools`. C’est une excellente base de contenu, mais pas encore une architecture industrielle.

La migration doit donc être faite **sans casser immédiatement les usages existants**, par *strangler pattern* :

| Package actuel | Cible v1 | Traitement |
|---|---|---|
| `cfa_quant.tvm` | `cfaqm.financial.tvm` | déplacement quasi direct + alias de compatibilité |
| `cfa_quant.dcf` | `cfaqm.financial.dcf` | déplacement + harmonisation signatures |
| `cfa_quant.statistics` | `cfaqm.math.stats` | découpe stats descriptives / séries / matrices |
| `cfa_quant.probability` | `cfaqm.math.probability` | conservation + validation d’entrées |
| `cfa_quant.distributions` | `cfaqm.math.distributions` | refonte autour d’objets SciPy |
| `cfa_quant.sampling` | `cfaqm.math.sampling` | extension bootstrap / CI |
| `cfa_quant.hypothesis` | `cfaqm.math.hypothesis` | ajout tests non paramétriques |
| `cfa_quant.regression` | `cfaqm.models.regression` | séparation OLS / CAPM / factor |
| `cfa_quant.monte_carlo` | `cfaqm.montecarlo` | ajout estimateurs et backends |
| `cfa_quant.risk` | `cfaqm.risk` | normalisation API et séries |
| `cfa_quant.portfolio` | `cfaqm.portfolio` | dualité SciPy/CVXPY |
| `cfa_quant.technical` | `cfaqm.indicators` | transformers composables |
| `cfa_quant.ml` | `cfaqm.ml` | alignement scikit complet |

Le chemin de migration recommandé comprend cinq étapes. D’abord, **figer le comportement** du ZIP actuel par des tests supplémentaires et des jeux de vérité numériques. Ensuite, **déplacer les modules** vers la nouvelle arborescence sans changer les signatures publiques. Puis, **introduire les objets de domaine** et les aliases de dépréciation. Ensuite, **ajouter la couche estimateurs compatibles scikit** et les adapters providers/plugins. Enfin, **retirer les anciens imports** après deux cycles de release documentés.

## Annexes opérationnelles

### Référence API synthétique

```text
cfaqm/
├── core/
│   ├── types.py
│   ├── validation.py
│   ├── random.py
│   └── frequency.py
├── math/
│   ├── stats.py
│   ├── distributions.py
│   ├── sampling.py
│   └── hypothesis.py
├── financial/
│   ├── tvm.py
│   ├── dcf.py
│   ├── returns.py
│   └── cashflows.py
├── models/
│   ├── regression.py
│   ├── capm.py
│   └── factors.py
├── montecarlo/
│   ├── gbm.py
│   ├── scenarios.py
│   └── estimators.py
├── risk/
│   ├── var.py
│   ├── cvar.py
│   ├── drawdown.py
│   └── ratios.py
├── portfolio/
│   ├── domain.py
│   ├── covariance.py
│   ├── optimization.py
│   └── frontier.py
├── indicators/
│   ├── trend.py
│   ├── momentum.py
│   └── volatility.py
├── ml/
│   ├── features.py
│   ├── transformers.py
│   └── pipelines.py
├── backtesting/
│   ├── engine.py
│   ├── costs.py
│   ├── reports.py
│   └── metrics.py
├── data/
│   ├── providers.py
│   ├── loaders.py
│   └── schemas.py
└── plugins/
    ├── registry.py
    └── hookspecs.py
```

### Conventions de code à inscrire dans le dépôt

| Sujet | Convention |
|---|---|
| Typage | annotations obligatoires sur toute API publique |
| Constructeurs | pas de logique dans `__init__` pour les estimateurs |
| Aléa | `random_state` explicite et propagé |
| Séries temporelles | fréquence et fuseau documentés |
| Docstrings | paramètres, retours, hypothèses, exceptions |
| Exceptions | `ValueError` pour validation, `RuntimeError` pour impossibilité de résolution |
| Dépréciations | warning dédié + note de migration + retrait à N+2 releases |
| Notebooks | exécution CI sur version courte des datasets |

### Checklist CI minimale

| Contrôle | Outil |
|---|---|
| lint / format | `ruff`, éventuellement `ruff format` |
| type checking | `mypy` |
| unit tests | `pytest` |
| property-based | `hypothesis` |
| estimator checks | `check_estimator`, `parametrize_with_checks` |
| coverage | `pytest-cov` |
| microbenchmarks | `pytest-benchmark` |
| benchmarks historiques | `asv` |
| vulnérabilités dépendances | `pip-audit` |
| SBOM | `cyclonedx-bom` |
| publication PyPI | Trusted Publishing OIDC |
| build wheels | `cibuildwheel` |
| distribution conda | recette conda-forge |

### Squelette de `pyproject.toml`

```toml
[build-system]
requires = ["hatchling>=1.27"]
build-backend = "hatchling.build"

[project]
name = "cfaqm"
version = "0.1.0"
description = "Open-source quantitative methods library inspired by the CFA curriculum and scikit-learn design principles."
readme = "README.md"
requires-python = ">=3.9"
license = "BSD-3-Clause"
authors = [{ name = "CFA Quant Methods Contributors" }]
dependencies = [
  "numpy>=1.26,<2.3",
  "pandas>=2.2,<3.0",
  "scipy>=1.12,<1.15",
  "statsmodels>=0.14",
  "numpy-financial>=1.0",
  "scikit-learn>=1.5,<1.7",
  "joblib>=1.5",
  "pluggy>=1.5",
]

[project.optional-dependencies]
opt = ["cvxpy>=1.5"]
gpu = ["cupy"]
dev = [
  "pytest>=8",
  "pytest-cov>=5",
  "hypothesis>=6",
  "pytest-benchmark>=5",
  "mypy>=1.10",
  "ruff>=0.5",
  "pre-commit>=4",
  "pip-audit>=2.10",
]

[project.entry-points."cfaqm.providers"]
# Exemples :
# yfinance = "cfaqm_yfinance.provider:YFinanceProvider"

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-ra"

[tool.ruff]
line-length = 100
```

Ce squelette est cohérent avec les recommandations PyPA sur `pyproject.toml` et PEP 621, ainsi qu’avec la stratégie de plugins par *entry points*. citeturn18view0turn18view1turn17view5

### Exemple de workflow GitHub Actions simplifié

```yaml
name: ci

on:
  push:
    branches: [main]
  pull_request:

jobs:
  test:
    strategy:
      matrix:
        os: [ubuntu-latest, macos-latest, windows-latest]
        python-version: ["3.9", "3.10", "3.11", "3.12"]
    runs-on: ${{ matrix.os }}
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
      - run: python -m pip install -U pip
      - run: pip install -e ".[dev]"
      - run: ruff check .
      - run: mypy src
      - run: pytest --cov=src --cov-report=xml
      - run: pip-audit

  wheels:
    runs-on: ubuntu-latest
    needs: test
    steps:
      - uses: actions/checkout@v4
      - uses: pypa/cibuildwheel@v2
```

GitHub documente la stratégie de matrice pour générer les variantes de jobs, et cibuildwheel documente son rôle de construction/test de wheels multi-plateformes. citeturn17view6turn17view7

### Critères de Done pour la v1

| Critère | Seuil |
|---|---|
| API documentée | 100 % des objets publics |
| Tests noyau | couverture ≥ 90 % |
| Estimators compatibles | tous les objets scikit-like passent les checks requis |
| Docs | user guide + API reference + 8 notebooks |
| Distribution | PyPI + conda-forge |
| Benchmarks | suite `asv` initiale publiée |
| Sécurité | `pip-audit` propre, SBOM généré, publication OIDC |
| Gouvernance | CONTRIBUTING, CODE_OF_CONDUCT, GOVERNANCE, SECURITY, LICENSE présents |

## Conclusion de conception

La meilleure manière de réussir **CFA Quant Methods** n’est pas de construire une “mini-QuantLib” ni une “batterie de notebooks CFA”, mais une bibliothèque **scientifique, composable et gouvernée**, dont le périmètre initial reste focalisé sur le socle quantitatif du CFA tout en adoptant les standards d’excellence de l’écosystème Python scientifique. Le bon compromis est donc clair : **API scikit-like**, **noyau DDD/hexagonal**, **distribution moderne**, **tests de conformité**, **plugins standards**, **benchmarks continus**, **sécurité de la supply chain**, et **documentation orientée apprentissage plus production**. Cette combinaison est la plus crédible pour faire émerger, à moyen terme, une bibliothèque open source francophone puis internationale de référence pour la finance quantitative appliquée. citeturn6search0turn14view0turn14view4turn18view0turn24view0turn24view2turn14view5