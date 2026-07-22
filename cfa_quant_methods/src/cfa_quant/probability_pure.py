"""Concepts de probabilité (version Python pur sans dépendance externe)."""

from __future__ import annotations

import math
from collections.abc import Sequence


def conditional_probability(joint_probability: float, conditioning_probability: float) -> float:
    """Calcule la probabilité conditionnelle P(A|B) = P(A et B) / P(B)."""
    if conditioning_probability <= 0:
        raise ValueError("conditioning_probability doit être strictement positive")
    return float(joint_probability / conditioning_probability)


def bayes_theorem(prior: float, likelihood: float, evidence: float) -> float:
    """Calcule la probabilité a posteriori en utilisant le théorème de Bayes."""
    if evidence <= 0:
        raise ValueError("evidence doit être strictement positive")
    return float(likelihood * prior / evidence)


def expected_value(outcomes: Sequence[float], probabilities: Sequence[float]) -> float:
    """Calcule l'espérance mathématique d'une variable aléatoire discrète."""
    if len(outcomes) != len(probabilities):
        raise ValueError("outcomes et probabilities doivent avoir la même forme")
    if not math.isclose(sum(probabilities), 1.0):
        raise ValueError("La somme des probabilités doit être égale à 1")
    return float(sum(o * p for o, p in zip(outcomes, probabilities)))


def variance(outcomes: Sequence[float], probabilities: Sequence[float]) -> float:
    """Calcule la variance d'une variable aléatoire discrète."""
    mean = expected_value(outcomes, probabilities)
    return float(sum(((o - mean) ** 2) * p for o, p in zip(outcomes, probabilities)))


def total_probability(conditionals: Sequence[float], priors: Sequence[float]) -> float:
    """Calcule la probabilité totale d'un événement."""
    if len(conditionals) != len(priors):
        raise ValueError("conditionals et priors doivent avoir la même forme")
    if not math.isclose(sum(priors), 1.0):
        raise ValueError("La somme des probabilités a priori doit être égale à 1")
    return float(sum(c * p for c, p in zip(conditionals, priors)))
