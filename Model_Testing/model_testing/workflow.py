from __future__ import annotations

from pathlib import Path

from .comparison import ComparisonManager
from .evaluators import ClassificationEvaluator, ClusteringEvaluator, RegressionEvaluator
from .visualization import Visualizer

def evaluate_and_visualize(
    regression: RegressionEvaluator,
    classification: ClassificationEvaluator,
    clustering: ClusteringEvaluator,
    comparison: ComparisonManager,
    output_dir: str | Path,
) -> None:
    """Run registered evaluators, save figures, and collect result tables."""
    visualizer = Visualizer(Path(output_dir) / "figures")
    regression_results = regression.run_all()
    prepared_regression = regression.data_manager.prepare_data(regression.target)
    for name, predictions in regression.predictions.items():
        visualizer.regression(
            name,
            prepared_regression.y_test,
            predictions,
            regression.target,
        )
    comparison.add_regression_results(regression_results)

    classification_results = classification.run_all()
    for name in classification.models:
        visualizer.classification(
            name,
            classification.confusion_matrices[name],
            classification.normalized_confusion_matrices[name],
            classification.class_names,
        )
    comparison.add_classification_results(
        classification_results, classification.per_class_results
    )

    clustering_results = clustering.run_all()
    assert clustering._transformed is not None
    visualizer.clustering(clustering.labels, clustering._transformed)
    comparison.add_clustering_results(clustering_results)
