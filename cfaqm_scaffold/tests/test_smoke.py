import numpy as np
from cfaqm.financial.tvm import future_value, present_value
from cfaqm.montecarlo.gbm import simulate_gbm
from cfaqm.portfolio.optimization import minimum_variance

def test_tvm_roundtrip(): assert np.isclose(present_value(future_value(100,0.05,3),0.05,3),100)
def test_gbm_shape(): assert simulate_gbm(100,0.05,0.2,n_paths=3,n_steps=5,random_state=1).shape==(3,6)
def test_min_variance():
    r=minimum_variance([0.05,0.08],[[0.04,0.01],[0.01,0.09]])
    assert r.success and np.isclose(r.weights.sum(),1)
