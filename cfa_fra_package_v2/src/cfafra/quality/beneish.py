from __future__ import annotations

from dataclasses import dataclass

from cfafra.utils import safe_divide


@dataclass(frozen=True)
class BeneishInputs:
    sales_t: float
    sales_t1: float
    receivables_t: float
    receivables_t1: float
    gross_profit_t: float
    gross_profit_t1: float
    current_assets_t: float
    current_assets_t1: float
    ppe_t: float
    ppe_t1: float
    total_assets_t: float
    total_assets_t1: float
    depreciation_t: float
    depreciation_t1: float
    sga_t: float
    sga_t1: float
    total_debt_t: float
    total_debt_t1: float
    income_from_operations_t: float
    cash_from_operations_t: float


@dataclass(frozen=True)
class BeneishResult:
    dsri: float
    gmi: float
    aqi: float
    sgi: float
    depi: float
    sgai: float
    lvgi: float
    tata: float
    m_score: float
    flag: bool
    threshold: float = -1.78


def beneish_m_score(x: BeneishInputs, threshold: float = -1.78) -> BeneishResult:
    dsri = safe_divide(safe_divide(x.receivables_t, x.sales_t), safe_divide(x.receivables_t1, x.sales_t1))
    gmi = safe_divide(safe_divide(x.gross_profit_t1, x.sales_t1), safe_divide(x.gross_profit_t, x.sales_t))
    aqi_t = 1.0 - safe_divide(x.current_assets_t + x.ppe_t, x.total_assets_t)
    aqi_t1 = 1.0 - safe_divide(x.current_assets_t1 + x.ppe_t1, x.total_assets_t1)
    aqi = safe_divide(aqi_t, aqi_t1)
    sgi = safe_divide(x.sales_t, x.sales_t1)
    dep_rate_t = safe_divide(x.depreciation_t, x.depreciation_t + x.ppe_t)
    dep_rate_t1 = safe_divide(x.depreciation_t1, x.depreciation_t1 + x.ppe_t1)
    depi = safe_divide(dep_rate_t1, dep_rate_t)
    sgai = safe_divide(safe_divide(x.sga_t, x.sales_t), safe_divide(x.sga_t1, x.sales_t1))
    lvgi = safe_divide(safe_divide(x.total_debt_t, x.total_assets_t), safe_divide(x.total_debt_t1, x.total_assets_t1))
    tata = safe_divide(x.income_from_operations_t - x.cash_from_operations_t, x.total_assets_t)
    m_score = (
        -4.84
        + 0.920 * dsri
        + 0.528 * gmi
        + 0.404 * aqi
        + 0.892 * sgi
        + 0.115 * depi
        - 0.172 * sgai
        + 4.679 * tata
        - 0.327 * lvgi
    )
    return BeneishResult(dsri, gmi, aqi, sgi, depi, sgai, lvgi, tata, m_score, m_score > threshold, threshold)
