# Contribution

- API publique typée et documentée.
- Tests numériques obligatoires pour les formules.
- `random_state` explicite pour tout calcul aléatoire.
- Fréquences, unités et conventions de signe documentées.
- Les providers externes restent derrière des protocoles/plugins.

```bash
pip install -e ".[dev]"
ruff check .
mypy src
pytest
```
