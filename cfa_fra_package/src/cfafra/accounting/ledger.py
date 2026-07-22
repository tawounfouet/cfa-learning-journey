from __future__ import annotations

from dataclasses import dataclass, field

import pandas as pd

from .accounts import Account, NormalBalance
from .journal import JournalEntry


@dataclass
class Ledger:
    accounts: dict[str, Account]
    entries: list[JournalEntry] = field(default_factory=list)

    def post(self, entry: JournalEntry) -> None:
        unknown = {line.account_code for line in entry.lines if line.account_code not in self.accounts}
        if unknown:
            raise KeyError(f"Comptes inconnus: {sorted(unknown)}")
        self.entries.append(entry)

    def raw_balance(self, account_code: str) -> float:
        debit = credit = 0.0
        for entry in self.entries:
            for line in entry.lines:
                if line.account_code == account_code:
                    debit += line.debit
                    credit += line.credit
        return debit - credit

    def balance(self, account_code: str) -> float:
        account = self.accounts[account_code]
        raw = self.raw_balance(account_code)
        return raw if account.normal_balance == NormalBalance.DEBIT else -raw

    def account_activity(self, account_code: str) -> pd.DataFrame:
        rows: list[dict[str, object]] = []
        for entry in self.entries:
            for line in entry.lines:
                if line.account_code == account_code:
                    rows.append({
                        "date": entry.entry_date,
                        "reference": entry.reference,
                        "description": entry.description,
                        "debit": line.debit,
                        "credit": line.credit,
                        "adjusting": entry.is_adjusting,
                        "closing": entry.is_closing,
                    })
        return pd.DataFrame(rows)

    def trial_balance(self, *, include_zero: bool = False) -> pd.DataFrame:
        rows: list[dict[str, object]] = []
        for code, account in sorted(self.accounts.items()):
            raw = self.raw_balance(code)
            if not include_zero and abs(raw) < 1e-10:
                continue
            rows.append({
                "code": code,
                "account": account.name,
                "type": account.account_type.value,
                "debit": max(raw, 0.0),
                "credit": max(-raw, 0.0),
            })
        df = pd.DataFrame(rows)
        if not df.empty:
            totals = {"code": "TOTAL", "account": "", "type": "", "debit": df["debit"].sum(), "credit": df["credit"].sum()}
            df = pd.concat([df, pd.DataFrame([totals])], ignore_index=True)
        return df

    def temporary_account_balances(self) -> dict[str, float]:
        return {
            code: self.balance(code)
            for code, account in self.accounts.items()
            if account.account_type.temporary and abs(self.balance(code)) > 1e-10
        }
