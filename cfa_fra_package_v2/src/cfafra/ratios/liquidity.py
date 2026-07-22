from cfafra.utils import safe_divide


def working_capital(current_assets: float, current_liabilities: float) -> float:
    return current_assets - current_liabilities


def current_ratio(current_assets: float, current_liabilities: float) -> float:
    return safe_divide(current_assets, current_liabilities)


def quick_ratio(cash: float, marketable_securities: float, receivables: float, current_liabilities: float) -> float:
    return safe_divide(cash + marketable_securities + receivables, current_liabilities)


def cash_ratio(cash: float, marketable_securities: float, current_liabilities: float) -> float:
    return safe_divide(cash + marketable_securities, current_liabilities)


def defensive_interval(cash: float, marketable_securities: float, receivables: float, annual_cash_expenditures: float, days: int = 365) -> float:
    daily_expenditures = safe_divide(annual_cash_expenditures, days)
    return safe_divide(cash + marketable_securities + receivables, daily_expenditures)
