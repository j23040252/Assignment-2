from __future__ import annotations

import importlib
import importlib.util
from typing import Any

import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    accuracy_score,
    calinski_harabasz_score,
    classification_report,
    confusion_matrix,
    davies_bouldin_score,
    mean_absolute_error,
    mean_squared_error,
    precision_recall_fscore_support,
    r2_score,
    silhouette_score,
)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import LabelEncoder, OneHotEncoder, StandardScaler
from sklearn.utils.class_weight import compute_sample_weight

from .data import DataManager

class BaseModelEvaluator:
    """Shared model registration and preprocessing for supervised evaluation."""

    def __init__(self, data_manager: DataManager, target: str) -> None:
        self.data_manager = data_manager
        self.target = target
        self.models: dict[str, Any] = {}
        self.results = pd.DataFrame()
        self.predictions: dict[str, np.ndarray] = {}
        self.pipelines: dict[str, Pipeline] = {}

    def add_model(self, name: str, model: Any) -> None:
        if name in self.models:
            raise ValueError(f"A model named '{name}' has already been added.")
        self.models[name] = model

    @staticmethod
    def _preprocessor(X: pd.DataFrame) -> ColumnTransformer:
        numeric_columns = X.select_dtypes(include=["number", "bool"]).columns.tolist()
        categorical_columns = [
            column for column in X.columns if column not in numeric_columns
        ]
        transformers: list[tuple[str, Any, list[str]]] = []

        if numeric_columns:
            numeric_pipeline = Pipeline(
                steps=[
                    ("imputer", SimpleImputer(strategy="median")),
                    ("scaler", StandardScaler(with_mean=False)),
                ]
            )
            transformers.append(("numeric", numeric_pipeline, numeric_columns))
        if categorical_columns:
            categorical_pipeline = Pipeline(
                steps=[
                    ("imputer", SimpleImputer(strategy="most_frequent")),
                    (
                        "encoder",
                        OneHotEncoder(handle_unknown="ignore"),
                    ),
                ]
            )
            transformers.append(
                ("categorical", categorical_pipeline, categorical_columns)
            )
        return ColumnTransformer(transformers=transformers)

    def _pipeline(self, model: Any, X_train: pd.DataFrame) -> Pipeline:
        return Pipeline(
            steps=[
                ("preprocessor", self._preprocessor(X_train)),
                ("model", clone(model)),
            ]
        )

    def show_results(self) -> None:
        if self.results.empty:
            print("No results are available. Run the evaluator first.")
            return
        print(self.results.to_string(index=False))

class RegressionEvaluator(BaseModelEvaluator):
    """Trains and compares regression estimators on one shared split."""

    def run_all(self) -> pd.DataFrame:
        if not self.models:
            raise ValueError("Add at least one regression model before run_all().")
        prepared = self.data_manager.prepare_data(self.target)
        if not pd.api.types.is_numeric_dtype(prepared.y_train):
            raise TypeError(f"Regression target '{self.target}' must be numeric.")

        rows: list[dict[str, Any]] = []
        for name, model in self.models.items():
            pipeline = self._pipeline(model, prepared.X_train)
            pipeline.fit(prepared.X_train, prepared.y_train)
            predictions = np.asarray(pipeline.predict(prepared.X_test))
            self.pipelines[name] = pipeline
            self.predictions[name] = predictions
            mse = mean_squared_error(prepared.y_test, predictions)
            rows.append(
                {
                    "Model": name,
                    "Target": self.target,
                    "MAE": mean_absolute_error(prepared.y_test, predictions),
                    "MSE": mse,
                    "RMSE": float(np.sqrt(mse)),
                    "R2": r2_score(prepared.y_test, predictions),
                }
            )
        self.results = pd.DataFrame(rows)
        return self.results

class ClassificationEvaluator(BaseModelEvaluator):
    """Evaluates binary or multiclass models and one-vs-rest class metrics."""

    def __init__(self, data_manager: DataManager, target: str) -> None:
        super().__init__(data_manager, target)
        self.per_class_results = pd.DataFrame()
        self.reports: dict[str, str] = {}
        self.confusion_matrices: dict[str, np.ndarray] = {}
        self.normalized_confusion_matrices: dict[str, np.ndarray] = {}
        self.class_names: list[str] = []

    def run_all(self) -> pd.DataFrame:
        if not self.models:
            raise ValueError("Add at least one classification model before run_all().")
        prepared = self.data_manager.prepare_data(
            self.target, classification=True
        )
        encoder = LabelEncoder()
        encoded_train = encoder.fit_transform(prepared.y_train.astype(str))
        encoded_test = encoder.transform(prepared.y_test.astype(str))
        self.class_names = encoder.classes_.tolist()
        result_rows: list[dict[str, Any]] = []
        per_class_rows: list[dict[str, Any]] = []
        for name, model in self.models.items():
            pipeline = self._pipeline(model, prepared.X_train)
            sample_weights = compute_sample_weight(
                class_weight="balanced", y=encoded_train
            )
            pipeline.fit(
                prepared.X_train,
                encoded_train,
                model__sample_weight=sample_weights,
            )
            encoded_predictions = np.asarray(
                pipeline.predict(prepared.X_test), dtype=int
            )
            predictions = encoder.inverse_transform(encoded_predictions)
            actual = encoder.inverse_transform(encoded_test)
            self.pipelines[name] = pipeline
            self.predictions[name] = predictions

            precision_macro, recall_macro, f1_macro, _ = (
                precision_recall_fscore_support(
                    actual,
                    predictions,
                    labels=self.class_names,
                    average="macro",
                    zero_division=0,
                )
            )
            precision_weighted, recall_weighted, f1_weighted, _ = (
                precision_recall_fscore_support(
                    actual,
                    predictions,
                    labels=self.class_names,
                    average="weighted",
                    zero_division=0,
                )
            )
            result_rows.append(
                {
                    "Model": name,
                    "Target": self.target,
                    "Accuracy": accuracy_score(actual, predictions),
                    "Precision": precision_weighted,
                    "Recall": recall_weighted,
                    "F1-score": f1_weighted,
                    "Macro Precision": precision_macro,
                    "Macro Recall": recall_macro,
                    "Macro F1-score": f1_macro,
                    "Weighted Precision": precision_weighted,
                    "Weighted Recall": recall_weighted,
                    "Weighted F1-score": f1_weighted,
                }
            )
            self.reports[name] = classification_report(
                actual,
                predictions,
                labels=self.class_names,
                target_names=self.class_names,
                zero_division=0,
            )
            matrix = confusion_matrix(
                actual, predictions, labels=self.class_names
            )
            normalized = confusion_matrix(
                actual,
                predictions,
                labels=self.class_names,
                normalize="true",
            )
            self.confusion_matrices[name] = matrix
            self.normalized_confusion_matrices[name] = normalized

            for class_index, class_name in enumerate(self.class_names):
                tp = int(matrix[class_index, class_index])
                fn = int(matrix[class_index, :].sum() - tp)
                fp = int(matrix[:, class_index].sum() - tp)
                tn = int(matrix.sum() - tp - fn - fp)
                denominator_precision = tp + fp
                denominator_recall = tp + fn
                precision = (
                    tp / denominator_precision if denominator_precision else 0.0
                )
                recall = tp / denominator_recall if denominator_recall else 0.0
                f1 = (
                    2 * precision * recall / (precision + recall)
                    if precision + recall
                    else 0.0
                )
                per_class_rows.append(
                    {
                        "Model": name,
                        "Class": class_name,
                        "TP": tp,
                        "TN": tn,
                        "FP": fp,
                        "FN": fn,
                        "Precision": precision,
                        "Recall": recall,
                        "F1-score": f1,
                    }
                )

        self.results = pd.DataFrame(result_rows)
        self.per_class_results = pd.DataFrame(per_class_rows)
        return self.results

    def show_results(self) -> None:
        super().show_results()
        for name, report in self.reports.items():
            print(f"\n{name} classification report:\n{report}")

class ClusteringEvaluator:
    """Compares unsupervised models on a deterministic state-day sample."""

    LABEL_COLUMNS = {
        "DAILY_AQI",
        "AQI_CATEGORY",
        "AQI_PM25",
        "AQI_PM10",
        "AQI_O3_Proxy",
        "HI_RESPIRATORY",
        "HI_NEUROLOGICAL",
        "HI_HEMATOLOGICAL",
        "RESPIRATORY_HAZARD_CONCERN",
    }

    def __init__(
        self,
        data_manager: DataManager,
        random_state: int = 42,
        sample_size: int = 3000,
    ) -> None:
        self.data_manager = data_manager
        self.random_state = random_state
        self.sample_size = sample_size
        self.models: dict[str, Any] = {}
        self.results = pd.DataFrame()
        self.labels: dict[str, np.ndarray] = {}
        self._features: pd.DataFrame | None = None
        self._transformed: np.ndarray | None = None

    def add_model(self, name: str, model: Any) -> None:
        if name in self.models:
            raise ValueError(f"A model named '{name}' has already been added.")
        self.models[name] = model

    def run_all(self) -> pd.DataFrame:
        if not self.models:
            raise ValueError("Add at least one clustering model before run_all().")
        frame = self.data_manager.clustering_data()
        features = frame.drop(
            columns=[
                column for column in self.LABEL_COLUMNS if column in frame.columns
            ]
            + ["DATE"],
            errors="ignore",
        )
        features = features.dropna(axis=1, how="all")
        if features.empty:
            raise ValueError("No usable air-quality columns are available to cluster.")

        if len(features) > self.sample_size:
            features = features.sample(
                n=self.sample_size, random_state=self.random_state
            )
        self._features = features.reset_index(drop=True)
        preprocessor = BaseModelEvaluator._preprocessor(self._features)
        transformed = preprocessor.fit_transform(self._features)
        if hasattr(transformed, "toarray"):
            transformed = transformed.toarray()
        transformed = np.asarray(transformed, dtype=float)
        if not np.isfinite(transformed).all():
            raise ValueError("Clustering preprocessing produced non-finite values.")
        self._transformed = transformed

        rows: list[dict[str, Any]] = []
        for name, model in self.models.items():
            estimator = clone(model)
            if estimator.__class__.__name__ == "KPrototypes":
                if importlib.util.find_spec("kmodes") is None:
                    raise ImportError(
                        "K-Prototypes evaluation requires the kmodes package."
                    )
                mixed_data, categorical_indices = self._kprototypes_data(
                    self._features
                )
                labels = np.asarray(
                    estimator.fit_predict(
                        mixed_data, categorical=categorical_indices
                    )
                )
            else:
                labels = np.asarray(estimator.fit_predict(transformed))
            self.labels[name] = labels
            noise_mask = labels != -1
            valid_labels = labels[noise_mask]
            valid_features = transformed[noise_mask]
            cluster_count = len(set(valid_labels))
            silhouette = np.nan
            davies_bouldin = np.nan
            calinski_harabasz = np.nan
            if cluster_count >= 2 and len(valid_labels) > cluster_count:
                silhouette_features = valid_features
                silhouette_labels = valid_labels
                if len(valid_labels) > 2000:
                    sample_indices = np.random.default_rng(
                        self.random_state
                    ).choice(len(valid_labels), size=2000, replace=False)
                    sample_labels = valid_labels[sample_indices]
                    if (
                        set(sample_labels) == set(valid_labels)
                        and len(set(sample_labels)) < len(sample_labels)
                    ):
                        silhouette_features = valid_features[sample_indices]
                        silhouette_labels = sample_labels

                silhouette = silhouette_score(
                    silhouette_features,
                    silhouette_labels,
                )
                davies_bouldin = davies_bouldin_score(
                    valid_features, valid_labels
                )
                calinski_harabasz = calinski_harabasz_score(
                    valid_features, valid_labels
                )

            rows.append(
                {
                    "Model": name,
                    "Number of Clusters": cluster_count,
                    "Noise Points": int((labels == -1).sum()),
                    "Observations": len(labels),
                    "Silhouette": silhouette,
                    "Davies-Bouldin": davies_bouldin,
                    "Calinski-Harabasz": calinski_harabasz,
                }
            )

        self.results = pd.DataFrame(rows)
        return self.results

    @staticmethod
    def _kprototypes_data(
        features: pd.DataFrame,
    ) -> tuple[np.ndarray, list[int]]:
        categorical_columns = features.select_dtypes(
            include=["object", "category", "bool", "string"]
        ).columns.tolist()
        numeric_columns = [
            column for column in features.columns if column not in categorical_columns
        ]
        if not categorical_columns:
            raise ValueError(
                "K-Prototypes requires at least one categorical feature; "
                "use K-Means or Agglomerative Clustering for numeric-only data."
            )

        data_parts: list[np.ndarray] = []
        categorical_indices: list[int] = []
        if numeric_columns:
            numeric_values = SimpleImputer(strategy="median").fit_transform(
                features[numeric_columns]
            )
            numeric_values = StandardScaler().fit_transform(numeric_values)
            data_parts.append(numeric_values.astype(object))

        categorical_values = SimpleImputer(
            strategy="most_frequent"
        ).fit_transform(features[categorical_columns].astype(object))
        categorical_indices = list(
            range(len(numeric_columns), len(numeric_columns) + len(categorical_columns))
        )
        data_parts.append(categorical_values.astype(str))
        return np.column_stack(data_parts), categorical_indices

    def show_results(self) -> None:
        if self.results.empty:
            print("No results are available. Run the evaluator first.")
            return
        print(self.results.to_string(index=False))
