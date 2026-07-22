def simple_free_cash_flow(cfo: float, capital_expenditures: float) -> float:
    return cfo - capital_expenditures


def fcff(cfo: float, interest_expense: float, tax_rate: float, capital_expenditures: float) -> float:
    """FCFF from CFO under the common CFA formulation."""
    return cfo + interest_expense * (1.0 - tax_rate) - capital_expenditures


def fcfe(cfo: float, capital_expenditures: float, net_borrowing: float) -> float:
    return cfo - capital_expenditures + net_borrowing
