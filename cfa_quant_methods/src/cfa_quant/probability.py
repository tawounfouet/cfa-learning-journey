"""Concepts de probabilité."""

from __future__ import annotations

import numpy as np


def conditional_probability(joint_probability: float, conditioning_probability: float) -> float:
    if conditioning_probability <= 0:
        raise ValueError("conditioning_probability doit être strictement positive")
    return float(joint_probability / conditioning_probability)


def bayes_theorem(prior: float, likelihood: float, evidence: float) -> float:
    if evidence <= 0:
        raise ValueError("evidence doit être strictement positive")
    return float(likelihood * prior / evidence)


def expected_value(outcomes, probabilities) -> float:
    outcomes_array = np.asarray(outcomes, dtype=float)
    probabilities_array = np.asarray(probabilities, dtype=float)
    if outcomes_array.shape != probabilities_array.shape:
        raise ValueError("outcomes et probabilities doivent avoir la même forme")
    if not np.isclose(probabilities_array.sum(), 1.0):
        raise ValueError("La somme des probabilités doit être égale à 1")
    return float(np.dot(outcomes_array, probabilities_array))


def variance(outcomes, probabilities) -> float:
    mean = expected_value(outcomes, probabilities)
    outcomes_array = np.asarray(outcomes, dtype=float)
    probabilities_array = np.asarray(probabilities, dtype=float)
    return float(np.dot((outcomes_array - mean) ** 2, probabilities_array))


def total_probability(conditionals, priors) -> float:
    conditionals_array = np.asarray(conditionals, dtype=float)
    priors_array = np.asarray(priors, dtype=float)
    if conditionals_array.shape != priors_array.shape:
        raise ValueError("conditionals et priors doivent avoir la même forme")
    if not np.isclose(priors_array.sum(), 1.0):
        raise ValueError("La somme des probabilités a priori doit être égale à 1")
    return float(np.dot(conditionals_array, priors_array))
