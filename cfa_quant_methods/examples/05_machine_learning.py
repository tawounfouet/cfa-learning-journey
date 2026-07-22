import numpy as np
import pandas as pd

from cfa_quant.ml import make_return_direction_features, train_direction_classifier

rng = np.random.default_rng(42)
returns = rng.normal(0.0003, 0.01, 1_500)
prices = pd.Series(100 * np.cumprod(1 + returns))

features = make_return_direction_features(prices)
result = train_direction_classifier(features)

print("Accuracy :", result["accuracy"])
print("ROC AUC :", result["roc_auc"])
