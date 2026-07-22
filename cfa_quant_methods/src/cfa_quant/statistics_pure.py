"""Statistiques descriptives pour séries financières (version Python pur sans dépendance externe)."""

from __future__ import annotations

from collections.abc import Sequence, Mapping
import math


def arithmetic_mean(values: Sequence[float]) -> float:
    """Calcule la moyenne arithmétique."""
    if not values:
        raise ValueError("La liste des valeurs ne peut pas être vide")
    return float(sum(values) / len(values))


def geometric_mean(returns: Sequence[float]) -> float:
    """Calcule la moyenne géométrique des rendements."""
    if not returns:
        raise ValueError("La liste des rendements ne peut pas être vide")
    if any(x <= -1 for x in returns):
        raise ValueError("Tous les rendements doivent être supérieurs à -100 %")
    return float(math.prod(1.0 + x for x in returns) ** (1.0 / len(returns)) - 1.0)


def annualized_return(returns: Sequence[float], periods_per_year: int = 252) -> float:
    """Calcule le rendement annualisé d'une série de rendements périodiques."""
    if not returns:
        raise ValueError("returns ne peut pas être vide")
    return float(math.prod(1.0 + x for x in returns) ** (periods_per_year / len(returns)) - 1.0)


def annualized_volatility(returns: Sequence[float], periods_per_year: int = 252, ddof: int = 1) -> float:
    """Calcule la volatilité annualisée."""
    n = len(returns)
    if n <= ddof:
        raise ValueError("Le nombre d'observations doit être strictement supérieur à ddof")
    mean_val = arithmetic_mean(returns)
    variance_val = sum((x - mean_val) ** 2 for x in returns) / (n - ddof)
    return float(math.sqrt(variance_val) * math.sqrt(periods_per_year))


def descriptive_summary(values: Sequence[float]) -> dict[str, float]:
    """Retourne un dictionnaire de statistiques descriptives (moyenne, variance, skewness, kurtosis...)."""
    n = len(values)
    if n == 0:
        raise ValueError("La liste des valeurs ne peut pas être vide")
    
    sorted_vals = sorted(values)
    min_val = float(sorted_vals[0])
    max_val = float(sorted_vals[-1])
    
    # Moyenne
    mean_val = sum(values) / n
    
    # Médiane
    if n % 2 == 1:
        median_val = float(sorted_vals[n // 2])
    else:
        median_val = float((sorted_vals[n // 2 - 1] + sorted_vals[n // 2]) / 2.0)
    
    # Variance et écart-type (non biaisés)
    if n > 1:
        variance_val = sum((x - mean_val) ** 2 for x in values) / (n - 1)
        std_val = math.sqrt(variance_val)
    else:
        variance_val = float("nan")
        std_val = float("nan")
        
    # Skewness (non biaisé comme dans pandas)
    if n > 2 and std_val > 0:
        sum_cubes = sum(((x - mean_val) / std_val) ** 3 for x in values)
        skew_val = (n / ((n - 1) * (n - 2))) * sum_cubes
    else:
        skew_val = float("nan")
        
    # Kurtosis excess (non biaisé comme dans pandas)
    if n > 3 and std_val > 0:
        sum_fourths = sum(((x - mean_val) / std_val) ** 4 for x in values)
        term1 = (n * (n + 1)) / ((n - 1) * (n - 2) * (n - 3))
        term2 = (3 * (n - 1) ** 2) / ((n - 2) * (n - 3))
        kurt_val = term1 * sum_fourths - term2
    else:
        kurt_val = float("nan")

    return {
        "count": float(n),
        "mean": mean_val,
        "median": median_val,
        "variance": variance_val,
        "std": std_val,
        "min": min_val,
        "max": max_val,
        "skewness": skew_val,
        "kurtosis_excess": kurt_val,
    }


def covariance(x: Sequence[float], y: Sequence[float], ddof: int = 1) -> float:
    """Calcule la covariance entre deux séries x et y."""
    n = len(x)
    if n != len(y):
        raise ValueError("Les séries x et y doivent avoir la même longueur")
    if n <= ddof:
        raise ValueError("Le nombre d'observations doit être strictement supérieur à ddof")
    mean_x = sum(x) / n
    mean_y = sum(y) / n
    return float(sum((xi - mean_x) * (yi - mean_y) for xi, yi in zip(x, y)) / (n - ddof))


def correlation(x: Sequence[float], y: Sequence[float]) -> float:
    """Calcule le coefficient de corrélation de Pearson entre deux séries x et y."""
    n = len(x)
    if n != len(y):
        raise ValueError("Les séries x et y doivent avoir la même longueur")
    if n <= 1:
        raise ValueError("Le calcul de la corrélation requiert au moins 2 observations")
    mean_x = sum(x) / n
    mean_y = sum(y) / n
    var_x = sum((xi - mean_x) ** 2 for xi in x)
    var_y = sum((yi - mean_y) ** 2 for yi in y)
    if var_x == 0 or var_y == 0:
        raise ValueError("La variance d'au moins une série est nulle, corrélation indéfinie")
    cov_xy = sum((xi - mean_x) * (yi - mean_y) for xi, yi in zip(x, y))
    return float(cov_xy / math.sqrt(var_x * var_y))


def covariance_matrix(data: Mapping[str, Sequence[float]]) -> dict[str, dict[str, float]]:
    """Calcule la matrice de covariance pour un dictionnaire de séries financières."""
    if not data:
        raise ValueError("data ne peut pas être vide")
    keys = list(data.keys())
    matrix: dict[str, dict[str, float]] = {k: {} for k in keys}
    for i, k1 in enumerate(keys):
        for k2 in keys[i:]:
            cov_val = covariance(data[k1], data[k2])
            matrix[k1][k2] = cov_val
            matrix[k2][k1] = cov_val
    return matrix


def correlation_matrix(data: Mapping[str, Sequence[float]]) -> dict[str, dict[str, float]]:
    """Calcule la matrice de corrélation pour un dictionnaire de séries financières."""
    if not data:
        raise ValueError("data ne peut pas être vide")
    keys = list(data.keys())
    matrix: dict[str, dict[str, float]] = {k: {} for k in keys}
    for i, k1 in enumerate(keys):
        for k2 in keys[i:]:
            corr_val = correlation(data[k1], data[k2])
            matrix[k1][k2] = corr_val
            matrix[k2][k1] = corr_val
    return matrix
