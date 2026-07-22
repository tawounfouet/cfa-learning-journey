"""Échantillonnage et estimation."""

from __future__ import annotations

import numpy as np
from scipy import stats


def standard_error(values) -> float:
    data = np.asarray(values, dtype=float)
    if len(data) < 2:
        raise ValueError("Au moins deux observations sont nécessaires")
    return float(stats.sem(data))


def confidence_interval_mean(values, confidence: float = 0.95) -> tuple[float, float]:
    data = np.asarray(values, dtype=float)
    if len(data) < 2:
        raise ValueError("Au moins deux observations sont nécessaires")
    mean = float(np.mean(data))
    sem = stats.sem(data)
    low, high = stats.t.interval(confidence, df=len(data) - 1, loc=mean, scale=sem)
    return float(low), float(high)


def bootstrap_mean(
    values,
    simulations: int = 10_000,
    confidence: float = 0.95,
    seed: int | None = None,
) -> dict[str, float]:
    data = np.asarray(values, dtype=float)
    if len(data) == 0:
        raise ValueError("values ne peut pas être vide")
    rng = np.random.default_rng(seed)
    samples = rng.choice(data, size=(simulations, len(data)), replace=True)
    means = samples.mean(axis=1)
    alpha = 1.0 - confidence
    return {
        "estimate": float(data.mean()),
        "lower": float(np.quantile(means, alpha / 2)),
        "upper": float(np.quantile(means, 1 - alpha / 2)),
        "bootstrap_std": float(means.std(ddof=1)),
    }
