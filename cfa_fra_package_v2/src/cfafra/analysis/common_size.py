from __future__ import annotations

import pandas as pd

from cfafra.statements.models import BalanceSheet, IncomeStatement


def common_size_income_statement(statement: IncomeStatement) -> pd.Series:
    data = statement.as_dict(include_derived=True)
    revenue = statement.revenue
    return pd.Series({key: (value / revenue if revenue else float("nan")) for key, value in data.items() if isinstance(value, (int, float))}, name="% du chiffre d'affaires")


def common_size_balance_sheet(statement: BalanceSheet) -> pd.Series:
    data = statement.as_dict(include_derived=True)
    total_assets = statement.total_assets
    return pd.Series({key: (value / total_assets if total_assets else float("nan")) for key, value in data.items()}, name="% de l'actif")
