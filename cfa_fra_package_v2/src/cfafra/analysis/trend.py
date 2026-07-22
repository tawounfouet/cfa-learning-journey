from __future__ import annotations

from collections.abc import Mapping

import pandas as pd

from cfafra.utils import safe_divide


def horizontal_analysis(current: Mapping[str, float], prior: Mapping[str, float]) -> pd.DataFrame:
    keys = sorted(set(current) | set(prior))
    rows = []
    for key in keys:
        c = float(current.get(key, 0.0))
        p = float(prior.get(key, 0.0))
        rows.append({
            "item": key,
            "prior": p,
            "current": c,
            "absolute_change": c - p,
            "percent_change": safe_divide(c - p, p),
        })
    return pd.DataFrame(rows).set_index("item")
