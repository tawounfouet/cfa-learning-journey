from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date

from cfafra.exceptions import UnbalancedEntryError


@dataclass(frozen=True)
class JournalLine:
    account_code: str
    debit: float = 0.0
    credit: float = 0.0
    memo: str = ""

    def __post_init__(self) -> None:
        if self.debit < 0 or self.credit < 0:
            raise ValueError("Débits et crédits doivent être positifs.")
        if self.debit and self.credit:
            raise ValueError("Une ligne ne peut pas être simultanément débitée et créditée.")
        if not self.debit and not self.credit:
            raise ValueError("Une ligne doit porter un débit ou un crédit.")


@dataclass(frozen=True)
class JournalEntry:
    entry_date: date
    description: str
    lines: tuple[JournalLine, ...]
    reference: str = ""
    is_adjusting: bool = False
    is_closing: bool = False
    metadata: dict[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if len(self.lines) < 2:
            raise ValueError("Une écriture doit contenir au moins deux lignes.")
        if abs(self.total_debits - self.total_credits) > 1e-8:
            raise UnbalancedEntryError(
                f"Écriture déséquilibrée: débits={self.total_debits:.2f}, crédits={self.total_credits:.2f}"
            )

    @property
    def total_debits(self) -> float:
        return sum(line.debit for line in self.lines)

    @property
    def total_credits(self) -> float:
        return sum(line.credit for line in self.lines)

    @classmethod
    def simple(
        cls,
        entry_date: date,
        description: str,
        debit_account: str,
        credit_account: str,
        amount: float,
        **kwargs: object,
    ) -> "JournalEntry":
        if amount <= 0:
            raise ValueError("Le montant doit être strictement positif.")
        return cls(
            entry_date=entry_date,
            description=description,
            lines=(
                JournalLine(debit_account, debit=amount),
                JournalLine(credit_account, credit=amount),
            ),
            **kwargs,
        )
