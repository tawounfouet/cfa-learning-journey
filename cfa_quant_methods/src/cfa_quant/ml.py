"""Pipeline pédagogique de machine learning appliqué aux rendements."""

from __future__ import annotations

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, roc_auc_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def make_return_direction_features(prices: pd.Series) -> pd.DataFrame:
    prices = pd.Series(prices, dtype=float)
    returns = prices.pct_change()
    frame = pd.DataFrame(
        {
            "return_1d": returns,
            "return_5d": prices.pct_change(5),
            "volatility_20d": returns.rolling(20).std(),
            "momentum_20d": prices / prices.shift(20) - 1.0,
            "target_up_next_day": (returns.shift(-1) > 0).astype(int),
        }
    )
    return frame.dropna()


def train_direction_classifier(frame: pd.DataFrame, test_fraction: float = 0.2) -> dict:
    if not 0 < test_fraction < 1:
        raise ValueError("test_fraction doit être compris entre 0 et 1")

    features = frame.drop(columns=["target_up_next_day"])
    target = frame["target_up_next_day"]
    split = int(len(frame) * (1 - test_fraction))

    x_train, x_test = features.iloc[:split], features.iloc[split:]
    y_train, y_test = target.iloc[:split], target.iloc[split:]

    numeric_features = list(features.columns)
    preprocessor = ColumnTransformer(
        [
            (
                "numeric",
                Pipeline(
                    [
                        ("imputer", SimpleImputer(strategy="median")),
                        ("scaler", StandardScaler()),
                    ]
                ),
                numeric_features,
            )
        ]
    )

    pipeline = Pipeline(
        [
            ("preprocessor", preprocessor),
            ("model", LogisticRegression(max_iter=1_000)),
        ]
    )
    pipeline.fit(x_train, y_train)

    predictions = pipeline.predict(x_test)
    probabilities = pipeline.predict_proba(x_test)[:, 1]

    return {
        "model": pipeline,
        "accuracy": float(accuracy_score(y_test, predictions)),
        "roc_auc": float(roc_auc_score(y_test, probabilities)),
        "classification_report": classification_report(y_test, predictions, output_dict=True),
        "test_index": x_test.index,
        "predictions": predictions,
        "probabilities": probabilities,
    }
