from cfa_quant.dcf import irr, npv
from cfa_quant.tvm import annuity_present_value, future_value

print("Valeur future :", future_value(1_000, rate=0.05, periods=10))
print("VA annuité :", annuity_present_value(100, rate=0.05, periods=10))

cashflows = [-1_000, 250, 300, 350, 400]
print("VAN :", npv(0.08, cashflows))
print("TRI :", irr(cashflows))
