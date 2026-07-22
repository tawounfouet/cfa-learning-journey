from datetime import date

import pytest

from cfafra.accounting import Account, AccountType, AccountingCycle, JournalEntry, JournalLine
from cfafra.exceptions import UnbalancedEntryError


def chart():
    return {
        "1000": Account("1000", "Cash", AccountType.ASSET),
        "2000": Account("2000", "Payables", AccountType.LIABILITY),
        "3000": Account("3000", "Capital", AccountType.EQUITY),
        "3100": Account("3100", "Retained earnings", AccountType.EQUITY),
        "3999": Account("3999", "Income summary", AccountType.EQUITY),
        "4000": Account("4000", "Revenue", AccountType.REVENUE),
        "5000": Account("5000", "Expense", AccountType.EXPENSE),
        "6000": Account("6000", "Dividends", AccountType.DIVIDEND),
    }


def test_unbalanced_entry_rejected():
    with pytest.raises(UnbalancedEntryError):
        JournalEntry(date.today(), "bad", (JournalLine("1000", debit=100), JournalLine("3000", credit=90)))


def test_accounting_cycle_and_closing():
    cycle = AccountingCycle(chart(), "3100", "3999")
    cycle.post(JournalEntry.simple(date(2025, 1, 1), "Capital", "1000", "3000", 1000))
    cycle.post(JournalEntry.simple(date(2025, 6, 1), "Sale", "1000", "4000", 300))
    cycle.post(JournalEntry.simple(date(2025, 6, 2), "Expense", "5000", "1000", 100))
    cycle.post(JournalEntry.simple(date(2025, 6, 3), "Dividend", "6000", "1000", 20))
    assert cycle.ledger.balance("4000") == 300
    assert cycle.ledger.balance("5000") == 100
    cycle.close(date(2025, 12, 31))
    assert cycle.ledger.balance("4000") == 0
    assert cycle.ledger.balance("5000") == 0
    assert cycle.ledger.balance("6000") == 0
    assert cycle.ledger.balance("3100") == 180
