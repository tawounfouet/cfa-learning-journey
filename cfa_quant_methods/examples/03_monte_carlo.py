from cfa_quant.monte_carlo import simulate_gbm_paths

paths = simulate_gbm_paths(
    initial_price=100,
    drift=0.08,
    volatility=0.20,
    horizon_years=1,
    steps=252,
    simulations=500,
    seed=42,
)

print(paths.tail())
print("Prix terminal moyen :", paths.iloc[-1].mean())
