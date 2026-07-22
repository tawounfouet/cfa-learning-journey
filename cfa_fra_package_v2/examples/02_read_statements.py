from cfafra.analysis import common_size_balance_sheet, common_size_income_statement
from cfafra.datasets import sample_company

current, _ = sample_company()
print(current.income_statement.as_dict())
print(common_size_income_statement(current.income_statement).round(4))
print(common_size_balance_sheet(current.balance_sheet).round(4))
