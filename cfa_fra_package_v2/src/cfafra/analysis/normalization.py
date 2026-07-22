from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class NormalizedEarnings:
    reported_net_income: float
    after_tax_nonrecurring_gains: float
    after_tax_nonrecurring_losses: float
    normalized_net_income: float


def normalize_earnings(
    reported_net_income: float,
    nonrecurring_gains_pretax: float = 0.0,
    nonrecurring_losses_pretax: float = 0.0,
    tax_rate: float = 0.0,
) -> NormalizedEarnings:
    gains_after_tax = nonrecurring_gains_pretax * (1.0 - tax_rate)
    losses_after_tax = nonrecurring_losses_pretax * (1.0 - tax_rate)
    normalized = reported_net_income - gains_after_tax + losses_after_tax
    return NormalizedEarnings(reported_net_income, gains_after_tax, losses_after_tax, normalized)
