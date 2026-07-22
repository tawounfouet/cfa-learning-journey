# Conception technico-fonctionnelle

## Objectif

Transformer les notions CFA FRA en objets Python testables, réutilisables et explicables.

## Principes

- **Traçabilité** : chaque résultat dérive d'une formule visible.
- **Séparation des responsabilités** : saisie comptable, états, ratios, normes et qualité sont distincts.
- **Reproductibilité** : cas d'étude et tests déterministes.
- **Pédagogie** : fonctions courtes, noms métiers et exemples en français.
- **Extensibilité** : les dataclasses peuvent être alimentées depuis CSV, API, XBRL ou data warehouse.

## Flux principal

```text
Données comptables / états publiés
              ↓
Validation et réconciliation
              ↓
Common-size + analyse horizontale
              ↓
Ratios + DuPont + cash-flow
              ↓
Normalisation IFRS / US GAAP
              ↓
Qualité des résultats et red flags
              ↓
Diagnostic financier
```

## Extensions possibles

- Import XBRL/SEC et ESEF.
- Connecteurs Snowflake/dbt et pandas.
- Benchmarks sectoriels.
- Scoring Altman Z, Piotroski F et modèles de défaut.
- Dashboard Streamlit.
- Forecasting des trois états et valorisation DCF.
