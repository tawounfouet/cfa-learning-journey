from __future__ import annotations

from datetime import date

from .journal import JournalEntry


def accrue_expense(entry_date: date, expense_account: str, payable_account: str, amount: float, description: str = "Charge à payer") -> JournalEntry:
    return JournalEntry.simple(entry_date, description, expense_account, payable_account, amount, is_adjusting=True)


def accrue_revenue(entry_date: date, receivable_account: str, revenue_account: str, amount: float, description: str = "Produit à recevoir") -> JournalEntry:
    return JournalEntry.simple(entry_date, description, receivable_account, revenue_account, amount, is_adjusting=True)


def recognize_prepaid_expense(entry_date: date, expense_account: str, prepaid_account: str, amount: float, description: str = "Consommation de charge payée d'avance") -> JournalEntry:
    return JournalEntry.simple(entry_date, description, expense_account, prepaid_account, amount, is_adjusting=True)


def recognize_deferred_revenue(entry_date: date, deferred_account: str, revenue_account: str, amount: float, description: str = "Produit différé désormais gagné") -> JournalEntry:
    return JournalEntry.simple(entry_date, description, deferred_account, revenue_account, amount, is_adjusting=True)


def record_depreciation(entry_date: date, expense_account: str, accumulated_depreciation_account: str, amount: float, description: str = "Dotation aux amortissements") -> JournalEntry:
    return JournalEntry.simple(entry_date, description, expense_account, accumulated_depreciation_account, amount, is_adjusting=True)
