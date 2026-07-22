from cfafra.utils import safe_divide


def inventory_turnover(cost_of_goods_sold: float, average_inventory: float) -> float:
    return safe_divide(cost_of_goods_sold, average_inventory)


def days_inventory_on_hand(cost_of_goods_sold: float, average_inventory: float, days: int = 365) -> float:
    turnover = inventory_turnover(cost_of_goods_sold, average_inventory)
    return safe_divide(days, turnover)


def receivables_turnover(revenue_on_credit: float, average_receivables: float) -> float:
    return safe_divide(revenue_on_credit, average_receivables)


def days_sales_outstanding(revenue_on_credit: float, average_receivables: float, days: int = 365) -> float:
    turnover = receivables_turnover(revenue_on_credit, average_receivables)
    return safe_divide(days, turnover)


def payables_turnover(purchases: float, average_payables: float) -> float:
    return safe_divide(purchases, average_payables)


def days_payables_outstanding(purchases: float, average_payables: float, days: int = 365) -> float:
    turnover = payables_turnover(purchases, average_payables)
    return safe_divide(days, turnover)


def cash_conversion_cycle(dio: float, dso: float, dpo: float) -> float:
    return dio + dso - dpo


def total_asset_turnover(revenue: float, average_assets: float) -> float:
    return safe_divide(revenue, average_assets)


def fixed_asset_turnover(revenue: float, average_net_ppe: float) -> float:
    return safe_divide(revenue, average_net_ppe)


def working_capital_turnover(revenue: float, average_working_capital: float) -> float:
    return safe_divide(revenue, average_working_capital)


def estimate_purchases(cost_of_goods_sold: float, ending_inventory: float, beginning_inventory: float) -> float:
    return cost_of_goods_sold + ending_inventory - beginning_inventory
