from cfaqm.financial.tvm import present_value
from cfaqm.risk.var import historical_var
from cfaqm.montecarlo.gbm import simulate_gbm
print('PV', present_value(1000,0.05,3))
print('VaR', historical_var([-0.02,0.01,-0.01,0.03]))
print('GBM', simulate_gbm(100,0.06,0.2,n_paths=2,n_steps=3,random_state=42))
