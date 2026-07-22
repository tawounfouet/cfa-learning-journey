from cfafra.utils import safe_divide


def gross_margin(gross_profit: float, revenue: float) -> float:
    return safe_divide(gross_profit, revenue)


def operating_margin(ebit: float, revenue: float) -> float:
    return safe_divide(ebit, revenue)


def pretax_margin(earnings_before_tax: float, revenue: float) -> float:
    return safe_divide(earnings_before_tax, revenue)


def net_margin(net_income: float, revenue: float) -> float:
    return safe_divide(net_income, revenue)


def return_on_assets(net_income: float, average_assets: float) -> float:
    return safe_divide(net_income, average_assets)


def return_on_equity(net_income: float, average_equity: float) -> float:
    return safe_divide(net_income, average_equity)


def return_on_invested_capital(nopat: float, average_invested_capital: float) -> float:
    return safe_divide(nopat, average_invested_capital)


def effective_tax_rate(tax_expense: float, earnings_before_tax: float) -> float:
    return safe_divide(tax_expense, earnings_before_tax)


def nopat(ebit: float, tax_rate: float) -> float:
    return ebit * (1.0 - tax_rate)
