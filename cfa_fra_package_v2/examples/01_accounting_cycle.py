from datetime import date

from cfafra.accounting import Account, AccountType, AccountingCycle, JournalEntry
from cfafra.accounting.adjustments import accrue_expense, record_depreciation

accounts = {
    "1000": Account("1000", "Banque", AccountType.ASSET),
    "2100": Account("2100", "Fournisseurs", AccountType.LIABILITY),
    "2800": Account("2800", "Amortissements cumulés", AccountType.CONTRA_ASSET),
    "3000": Account("3000", "Capital", AccountType.EQUITY),
    "3100": Account("3100", "Résultats non distribués", AccountType.EQUITY),
    "3999": Account("3999", "Compte de résultat", AccountType.EQUITY),
    "4000": Account("4000", "Chiffre d'affaires", AccountType.REVENUE),
    "5000": Account("5000", "Charges d'exploitation", AccountType.EXPENSE),
    "5100": Account("5100", "Dotation aux amortissements", AccountType.EXPENSE),
}

cycle = AccountingCycle(accounts, retained_earnings_account="3100", income_summary_account="3999")
cycle.post(JournalEntry.simple(date(2025, 1, 1), "Apport", "1000", "3000", 20_000))
cycle.post(JournalEntry.simple(date(2025, 1, 15), "Vente encaissée", "1000", "4000", 8_000))
cycle.post(accrue_expense(date(2025, 12, 31), "5000", "2100", 500))
cycle.post(record_depreciation(date(2025, 12, 31), "5100", "2800", 100))
print(cycle.trial_balance())
cycle.close(date(2025, 12, 31))
print(cycle.post_closing_trial_balance())
