"""OOP model-testing framework for joined health and air-quality data."""

from .comparison import ComparisonManager
from .data import DataManager, PreparedData
from .evaluators import (
    BaseModelEvaluator,
    ClassificationEvaluator,
    ClusteringEvaluator,
    RegressionEvaluator,
)
from .models import ModelFactory
from .visualization import Visualizer
from .workflow import evaluate_and_visualize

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
