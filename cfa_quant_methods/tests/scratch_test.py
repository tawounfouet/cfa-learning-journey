import numpy as np
import numpy_financial as npf
import math

def annuity_present_value(payment: float, rate: float, periods: int, due: bool = False) -> float:
    if rate == 0:
        val = payment * periods
    else:
        factor = (1.0 - (1.0 + rate) ** -periods) / rate
        if due:
            factor *= (1.0 + rate)
        val = payment * factor
    return float(val)

def annuity_future_value(payment: float, rate: float, periods: int, due: bool = False) -> float:
    if rate == 0:
        val = payment * periods
    else:
        factor = ((1.0 + rate) ** periods - 1.0) / rate
        if due:
            factor *= (1.0 + rate)
        val = payment * factor
    return float(val)

def npv(rate: float, cashflows) -> float:
    return sum(cf / (1.0 + rate) ** t for t, cf in enumerate(cashflows))

def irr(cashflows) -> float:
    positives = [cf for cf in cashflows if cf > 0]
    negatives = [cf for cf in cashflows if cf < 0]
    if not positives or not negatives:
        raise ValueError("Aucun TRI réel n'a été trouvé")
    
    r = 0.1
    for _ in range(100):
        val = 0.0
        deriv = 0.0
        for t, cf in enumerate(cashflows):
            factor = (1.0 + r) ** t
            val += cf / factor
            if t > 0:
                deriv -= t * cf / (factor * (1.0 + r))
        if deriv == 0:
            break
        r_next = r - val / deriv
        if abs(r_next - r) < 1e-12:
            return float(r_next)
        r = r_next
    
    # Fallback to secant method
    r0, r1 = 0.0, 0.2
    def npv_f(rate: float) -> float:
        return sum(cf / (1.0 + rate) ** t for t, cf in enumerate(cashflows))
    f0 = npv_f(r0)
    f1 = npv_f(r1)
    for _ in range(100):
        if abs(f1 - f0) < 1e-15:
            break
        r_next = r1 - f1 * (r1 - r0) / (f1 - f0)
        if abs(r_next - r1) < 1e-12:
            if abs(npv_f(r_next)) < 1e-6:
                return float(r_next)
        r0, r1 = r1, r_next
        f0 = f1
        f1 = npv_f(r1)
        
    raise ValueError("Aucun TRI réel n'a été trouvé")

def mirr(cashflows, finance_rate: float, reinvest_rate: float) -> float:
    n = len(cashflows)
    positives = [cf if cf > 0 else 0.0 for cf in cashflows]
    negatives = [cf if cf < 0 else 0.0 for cf in cashflows]
    
    pv_neg = sum(neg / (1.0 + finance_rate) ** t for t, neg in enumerate(negatives))
    fv_pos = sum(pos * (1.0 + reinvest_rate) ** (n - 1 - t) for t, pos in enumerate(positives))
    
    if pv_neg == 0:
        raise ValueError("Aucune dépense (flux négatif) pour calculer le MIRR")
    
    return float((-fv_pos / pv_neg) ** (1.0 / (n - 1)) - 1.0)

# Run comparisons
print("--- TVM Comparisons ---")
# Annuity Present Value
apv_npf = -npf.pv(0.05, 10, 100, when="end")
apv_std = annuity_present_value(100, 0.05, 10, due=False)
print(f"APV (end) - NPF: {apv_npf}, STD: {apv_std}, Match: {math.isclose(apv_npf, apv_std)}")

apv_due_npf = -npf.pv(0.05, 10, 100, when="begin")
apv_due_std = annuity_present_value(100, 0.05, 10, due=True)
print(f"APV (begin) - NPF: {apv_due_npf}, STD: {apv_due_std}, Match: {math.isclose(apv_due_npf, apv_due_std)}")

# Annuity Future Value
afv_npf = -npf.fv(0.05, 10, 100, 0, when="end")
afv_std = annuity_future_value(100, 0.05, 10, due=False)
print(f"AFV (end) - NPF: {afv_npf}, STD: {afv_std}, Match: {math.isclose(afv_npf, afv_std)}")

afv_due_npf = -npf.fv(0.05, 10, 100, 0, when="begin")
afv_due_std = annuity_future_value(100, 0.05, 10, due=True)
print(f"AFV (begin) - NPF: {afv_due_npf}, STD: {afv_due_std}, Match: {math.isclose(afv_due_npf, afv_due_std)}")

print("\n--- DCF Comparisons ---")
# NPV
cfs = [-1000, 300, 400, 500]
npv_npf = cfs[0] + npf.npv(0.1, cfs[1:])
npv_std = npv(0.1, cfs)
print(f"NPV - NPF: {npv_npf}, STD: {npv_std}, Match: {math.isclose(npv_npf, npv_std)}")

# IRR
irr_npf = npf.irr(cfs)
irr_std = irr(cfs)
print(f"IRR - NPF: {irr_npf}, STD: {irr_std}, Match: {math.isclose(irr_npf, irr_std)}")

# MIRR
mirr_npf = npf.mirr(cfs, 0.05, 0.08)
mirr_std = mirr(cfs, 0.05, 0.08)
print(f"MIRR - NPF: {mirr_npf}, STD: {mirr_std}, Match: {math.isclose(mirr_npf, mirr_std)}")
