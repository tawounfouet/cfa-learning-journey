from cfafra.utils import safe_divide


def total_accruals(net_income: float, cash_from_operations: float) -> float:
    return net_income - cash_from_operations


def accrual_ratio(net_income: float, cash_from_operations: float, average_total_assets: float) -> float:
    return safe_divide(total_accruals(net_income, cash_from_operations), average_total_assets)


def cash_conversion_ratio(cash_from_operations: float, net_income: float) -> float:
    return safe_divide(cash_from_operations, net_income)


def operating_cash_margin(cash_from_operations: float, revenue: float) -> float:
    return safe_divide(cash_from_operations, revenue)
