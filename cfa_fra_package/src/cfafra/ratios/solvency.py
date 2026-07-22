from cfafra.utils import safe_divide


def debt_to_assets(total_debt: float, total_assets: float) -> float:
    return safe_divide(total_debt, total_assets)


def debt_to_equity(total_debt: float, total_equity: float) -> float:
    return safe_divide(total_debt, total_equity)


def debt_to_capital(total_debt: float, total_equity: float) -> float:
    return safe_divide(total_debt, total_debt + total_equity)


def financial_leverage(average_assets: float, average_equity: float) -> float:
    return safe_divide(average_assets, average_equity)


def interest_coverage(ebit: float, interest_expense: float) -> float:
    return safe_divide(ebit, interest_expense)


def fixed_charge_coverage(ebit: float, lease_payments: float, interest_expense: float) -> float:
    return safe_divide(ebit + lease_payments, interest_expense + lease_payments)


def cash_flow_to_debt(cfo: float, average_debt: float) -> float:
    return safe_divide(cfo, average_debt)


def net_debt_to_ebitda(net_debt: float, ebitda: float) -> float:
    return safe_divide(net_debt, ebitda)
