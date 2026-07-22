# Architecture

```text
API / notebooks / pipelines
           |
           v
Core + math + finance + modèles
           |
           v
Monte Carlo + risque + portefeuille
           |
           v
ML + backtesting
           |
           v
Ports data + plugins
```

Règle principale : le domaine ne dépend jamais d'un fournisseur de données concret.
