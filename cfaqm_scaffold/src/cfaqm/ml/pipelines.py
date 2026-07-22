"""Preconfigured ML pipelines."""
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from cfaqm.ml.transformers import ReturnFeatureTransformer
def build_direction_pipeline(*, lags: int=5) -> Pipeline: return Pipeline([('features',ReturnFeatureTransformer(lags)),('scale',StandardScaler()),('model',LogisticRegression(max_iter=1000))])
