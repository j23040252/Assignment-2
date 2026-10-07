from __future__ import annotations

import importlib
import importlib.util
from typing import Any

from sklearn.cluster import AgglomerativeClustering, KMeans
from sklearn.ensemble import (
    GradientBoostingRegressor,
    RandomForestClassifier,
    RandomForestRegressor,
)
from sklearn.linear_model import LinearRegression, LogisticRegression

class ModelFactory:
    """Creates the requested model collections with reproducible settings."""

    @staticmethod
    def _xgboost_models() -> tuple[Any, Any]:
        if importlib.util.find_spec("xgboost") is None:
            raise ImportError(
                "XGBoost models were requested, but xgboost is not installed. "
                "Install the dependencies with `pip install -r requirements.txt` "
                "or run the program with --skip-xgboost."
            )
        xgboost = importlib.import_module("xgboost")

        return (
            xgboost.XGBRegressor(
                objective="reg:squarederror",
                n_estimators=200,
                learning_rate=0.05,
                max_depth=5,
                subsample=0.8,
                colsample_bytree=0.8,
                random_state=42,
                n_jobs=-1,
            ),
            xgboost.XGBClassifier(
                n_estimators=200,
                learning_rate=0.05,
                max_depth=5,
                subsample=0.8,
                colsample_bytree=0.8,
                eval_metric="mlogloss",
                random_state=42,
                n_jobs=-1,
            ),
        )

    @classmethod
    def regression_models(
        cls, random_state: int = 42, include_xgboost: bool = True
    ) -> dict[str, Any]:
        models: dict[str, Any] = {
            "Random Forest Regressor": RandomForestRegressor(
                n_estimators=300, random_state=random_state, n_jobs=-1
            ),
            "Multiple Linear Regression": LinearRegression(),
            "Gradient Boosting Regressor": GradientBoostingRegressor(
                n_estimators=200,
                learning_rate=0.05,
                max_depth=3,
                random_state=random_state,
            ),
        }
        if include_xgboost:
            xgb_regressor, _ = cls._xgboost_models()
            models = {"XGBoost Regressor": xgb_regressor, **models}
        return models

    @classmethod
    def classification_models(
        cls, random_state: int = 42, include_xgboost: bool = True
    ) -> dict[str, Any]:
        if importlib.util.find_spec("lightgbm") is None:
            raise ImportError(
                "LightGBM was requested, but lightgbm is not installed. "
                "Install the project dependencies with `pip install -r requirements.txt`."
            )
        lightgbm = importlib.import_module("lightgbm")
        models: dict[str, Any] = {
            "LightGBM Classifier": lightgbm.LGBMClassifier(
                n_estimators=200,
                learning_rate=0.05,
                random_state=random_state,
                n_jobs=-1,
                verbosity=-1,
            ),
            "Random Forest Classifier": RandomForestClassifier(
                n_estimators=300,
                random_state=random_state,
                n_jobs=-1,
            ),
            "Multinomial Logistic Regression": LogisticRegression(
                max_iter=2000,
                random_state=random_state,
                solver="lbfgs",
            ),
        }
        if include_xgboost:
            _, xgb_classifier = cls._xgboost_models()
            models["XGBoost Classifier"] = xgb_classifier
        return models

    @staticmethod
    def clustering_models(random_state: int = 42) -> dict[str, Any]:
        if importlib.util.find_spec("kmodes") is None:
            raise ImportError(
                "K-Prototypes was requested, but kmodes is not installed. "
                "Install the project dependencies with `pip install -r requirements.txt`."
            )
        kmodes = importlib.import_module("kmodes.kprototypes")

        return {
            "K-Prototypes": kmodes.KPrototypes(
                n_clusters=3,
                init="Huang",
                n_init=5,
                random_state=random_state,
                n_jobs=-1,
                verbose=0,
            ),
            "Agglomerative Hierarchical Clustering": AgglomerativeClustering(
                n_clusters=3
            ),
            "K-Means": KMeans(
                n_clusters=3, n_init=10, random_state=random_state
            ),
        }
