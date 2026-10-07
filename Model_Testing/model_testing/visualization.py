from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.decomposition import PCA

class Visualizer:
    """Saves evaluation figures without requiring an interactive display."""

    def __init__(self, output_dir: str | Path) -> None:
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def regression(
        self,
        name: str,
        actual: pd.Series,
        predicted: np.ndarray,
        target: str,
    ) -> None:
        figure, axes = plt.subplots(1, 2, figsize=(12, 5))
        actual_values = np.asarray(actual, dtype=float)
        predicted_values = np.asarray(predicted, dtype=float)
        minimum = float(min(actual_values.min(), predicted_values.min()))
        maximum = float(max(actual_values.max(), predicted_values.max()))

        axes[0].scatter(actual_values, predicted_values, alpha=0.45, s=16)
        axes[0].plot([minimum, maximum], [minimum, maximum], "r--")
        axes[0].set(
            xlabel="Actual values",
            ylabel="Predicted values",
            title=f"{name}: actual vs predicted ({target})",
        )
        residuals = actual_values - predicted_values
        axes[1].scatter(predicted_values, residuals, alpha=0.45, s=16)
        axes[1].axhline(0, color="red", linestyle="--")
        axes[1].set(
            xlabel="Predicted values",
            ylabel="Residual (actual - predicted)",
            title=f"{name}: residuals",
        )
        figure.tight_layout()
        figure.savefig(self.output_dir / f"{self._filename(name)}_regression.png")
        plt.close(figure)

    def classification(
        self,
        name: str,
        matrix: np.ndarray,
        normalized_matrix: np.ndarray,
        class_names: list[str],
    ) -> None:
        figure, axes = plt.subplots(1, 2, figsize=(13, 5))
        for axis, values, title, fmt in (
            (axes[0], matrix, "Confusion matrix", "d"),
            (axes[1], normalized_matrix, "Normalized confusion matrix", ".2f"),
        ):
            image = axis.imshow(values, cmap="Blues")
            figure.colorbar(image, ax=axis, fraction=0.046, pad=0.04)
            axis.set(
                xticks=np.arange(len(class_names)),
                yticks=np.arange(len(class_names)),
                xticklabels=class_names,
                yticklabels=class_names,
                xlabel="Predicted class",
                ylabel="Actual class",
                title=f"{name}: {title}",
            )
            plt.setp(axis.get_xticklabels(), rotation=35, ha="right")
            threshold = np.nanmax(values) / 2 if np.size(values) else 0
            for row in range(values.shape[0]):
                for column in range(values.shape[1]):
                    axis.text(
                        column,
                        row,
                        format(values[row, column], fmt),
                        ha="center",
                        va="center",
                        color="white" if values[row, column] > threshold else "black",
                    )
        figure.tight_layout()
        figure.savefig(self.output_dir / f"{self._filename(name)}_classification.png")
        plt.close(figure)

    def clustering(self, labels: dict[str, np.ndarray], features: np.ndarray) -> None:
        pca = PCA(n_components=2, random_state=42)
        reduced = pca.fit_transform(features)
        for name, cluster_labels in labels.items():
            figure, axis = plt.subplots(figsize=(8, 6))
            points = axis.scatter(
                reduced[:, 0],
                reduced[:, 1],
                c=cluster_labels,
                cmap="tab10",
                s=18,
                alpha=0.7,
            )
            axis.set(
                xlabel="Principal component 1",
                ylabel="Principal component 2",
                title=f"{name}: clustering (PCA projection)",
            )
            figure.colorbar(points, ax=axis, label="Cluster label (-1 is noise)")
            figure.tight_layout()
            figure.savefig(self.output_dir / f"{self._filename(name)}_clustering.png")
            plt.close(figure)

    @staticmethod
    def _filename(name: str) -> str:
        return "".join(
            character.lower() if character.isalnum() else "_"
            for character in name
        ).strip("_")
