"""Compatibility exports; implementation lives in the model_testing package."""

from model_testing import (
    BaseModelEvaluator,
    ClassificationEvaluator,
    ClusteringEvaluator,
    ComparisonManager,
    DataManager,
    ModelFactory,
    PreparedData,
    RegressionEvaluator,
    Visualizer,
    evaluate_and_visualize,
)

__all__ = [
    "BaseModelEvaluator",
    "ClassificationEvaluator",
    "ClusteringEvaluator",
    "ComparisonManager",
    "DataManager",
    "ModelFactory",
    "PreparedData",
    "RegressionEvaluator",
    "Visualizer",
    "evaluate_and_visualize",
]
