from cfafra.cashflow import IndirectCashFlowBridge

bridge = IndirectCashFlowBridge(
    net_income=100,
    depreciation_amortization=30,
    increase_in_receivables=40,
    increase_in_inventory=20,
    increase_in_payables=15,
)
for label, amount in bridge.bridge():
    print(f"{label:35s} {amount:8.2f}")
