from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date

import pandas as pd

from .accounts import Account, AccountType
from .journal import JournalEntry, JournalLine
from .ledger import Ledger


@dataclass
class AccountingCycle:
    accounts: dict[str, Account]
    retained_earnings_account: str
    income_summary_account: str
    ledger: Ledger = field(init=False)
    closed: bool = False

    def __post_init__(self) -> None:
        if self.retained_earnings_account not in self.accounts:
            raise KeyError("Compte de résultats non distribués absent.")
        if self.income_summary_account not in self.accounts:
            raise KeyError("Compte de résultat de clôture absent.")
        self.ledger = Ledger(self.accounts)

    def post(self, entry: JournalEntry) -> None:
        if self.closed and not entry.is_closing:
            raise RuntimeError("La période est clôturée.")
        self.ledger.post(entry)

    def trial_balance(self) -> pd.DataFrame:
        return self.ledger.trial_balance()

    def close(self, closing_date: date) -> list[JournalEntry]:
        if self.closed:
            raise RuntimeError("La période est déjà clôturée.")
        entries: list[JournalEntry] = []
        revenue_lines: list[JournalLine] = []
        expense_lines: list[JournalLine] = []
        dividend_lines: list[JournalLine] = []

        revenue_total = expense_total = dividend_total = 0.0
        for code, account in self.accounts.items():
            bal = self.ledger.balance(code)
            if abs(bal) < 1e-10:
                continue
            if account.account_type == AccountType.REVENUE:
                revenue_lines.append(JournalLine(code, debit=bal))
                revenue_total += bal
            elif account.account_type == AccountType.EXPENSE:
                expense_lines.append(JournalLine(code, credit=bal))
                expense_total += bal
            elif account.account_type == AccountType.DIVIDEND:
                dividend_lines.append(JournalLine(code, credit=bal))
                dividend_total += bal

        if revenue_total:
            entry = JournalEntry(
                closing_date,
                "Clôture des produits",
                tuple(revenue_lines + [JournalLine(self.income_summary_account, credit=revenue_total)]),
                is_closing=True,
            )
            self.post(entry); entries.append(entry)
        if expense_total:
            entry = JournalEntry(
                closing_date,
                "Clôture des charges",
                tuple([JournalLine(self.income_summary_account, debit=expense_total)] + expense_lines),
                is_closing=True,
            )
            self.post(entry); entries.append(entry)

        income_summary_raw = self.ledger.raw_balance(self.income_summary_account)
        if abs(income_summary_raw) > 1e-10:
            if income_summary_raw < 0:  # credit balance = profit
                amount = -income_summary_raw
                lines = (
                    JournalLine(self.income_summary_account, debit=amount),
                    JournalLine(self.retained_earnings_account, credit=amount),
                )
            else:  # debit balance = loss
                amount = income_summary_raw
                lines = (
                    JournalLine(self.retained_earnings_account, debit=amount),
                    JournalLine(self.income_summary_account, credit=amount),
                )
            entry = JournalEntry(closing_date, "Transfert du résultat", lines, is_closing=True)
            self.post(entry); entries.append(entry)

        if dividend_total:
            entry = JournalEntry(
                closing_date,
                "Clôture des dividendes",
                tuple([JournalLine(self.retained_earnings_account, debit=dividend_total)] + dividend_lines),
                is_closing=True,
            )
            self.post(entry); entries.append(entry)
        self.closed = True
        return entries

    def post_closing_trial_balance(self) -> pd.DataFrame:
        if not self.closed:
            raise RuntimeError("Clôturez la période avant de produire la balance après clôture.")
        return self.ledger.trial_balance()
