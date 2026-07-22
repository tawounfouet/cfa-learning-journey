from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class NormalBalance(str, Enum):
    DEBIT = "debit"
    CREDIT = "credit"


class AccountType(str, Enum):
    ASSET = "asset"
    CONTRA_ASSET = "contra_asset"
    LIABILITY = "liability"
    EQUITY = "equity"
    REVENUE = "revenue"
    EXPENSE = "expense"
    DIVIDEND = "dividend"

    @property
    def normal_balance(self) -> NormalBalance:
        if self in {AccountType.ASSET, AccountType.EXPENSE, AccountType.DIVIDEND}:
            return NormalBalance.DEBIT
        return NormalBalance.CREDIT

    @property
    def temporary(self) -> bool:
        return self in {AccountType.REVENUE, AccountType.EXPENSE, AccountType.DIVIDEND}


@dataclass(frozen=True)
class Account:
    code: str
    name: str
    account_type: AccountType

    @property
    def normal_balance(self) -> NormalBalance:
        return self.account_type.normal_balance
