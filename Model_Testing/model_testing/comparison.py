from __future__ import annotations

import importlib.util
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

class ComparisonManager:
    """Keeps result categories separate, selects winners, and writes outputs."""

    def __init__(self) -> None:
        self.regression_results = pd.DataFrame()
        self.classification_results = pd.DataFrame()
        self.per_class_results = pd.DataFrame()
        self.clustering_results = pd.DataFrame()

    def add_regression_results(self, results: pd.DataFrame) -> None:
        self.regression_results = results.copy()

    def add_classification_results(
        self, results: pd.DataFrame, per_class_results: pd.DataFrame
    ) -> None:
        self.classification_results = results.copy()
        self.per_class_results = per_class_results.copy()

    def add_clustering_results(self, results: pd.DataFrame) -> None:
        self.clustering_results = results.copy()

    def best_models(self) -> dict[str, dict[str, Any] | None]:
        winners: dict[str, dict[str, Any] | None] = {
            "Regression": None,
            "Classification": None,
            "Clustering": None,
        }
        if not self.regression_results.empty:
            ranked = self.regression_results.sort_values(
                ["RMSE", "MAE", "R2"],
                ascending=[True, True, False],
                na_position="last",
            )
            row = ranked.iloc[0]
            lowest_mae = self.regression_results["MAE"].min()
            mae_note = (
                "It also has the lowest MAE."
                if np.isclose(row["MAE"], lowest_mae)
                else f"Lowest available MAE is {lowest_mae:.4f}."
            )
            winners["Regression"] = {
                "Model": row["Model"],
                "Reason": (
                    f"Ranked first by RMSE ({row['RMSE']:.4f}); "
                    f"MAE={row['MAE']:.4f}. {mae_note} "
                    f"R²={row['R2']:.4f}."
                ),
            }
        if not self.classification_results.empty:
            ranked = self.classification_results.sort_values(
                ["Macro F1-score", "Macro Recall", "Macro Precision", "Accuracy"],
                ascending=False,
                na_position="last",
            )
            row = ranked.iloc[0]
            tied_rows = self.classification_results.loc[
                self.classification_results[
                    ["Macro F1-score", "Macro Recall", "Macro Precision", "Accuracy"]
                ]
                .eq(row[["Macro F1-score", "Macro Recall", "Macro Precision", "Accuracy"]])
                .all(axis=1)
            ]
            tie_note = (
                f" Selected from {len(tied_rows)} tied model(s) by registration order."
                if len(tied_rows) > 1
                else ""
            )
            winners["Classification"] = {
                "Model": row["Model"],
                "Reason": (
                    f"Best Macro F1 ({row['Macro F1-score']:.4f}), followed by "
                    f"Macro Recall ({row['Macro Recall']:.4f}), Macro Precision "
                    f"({row['Macro Precision']:.4f}), and Accuracy "
                    f"({row['Accuracy']:.4f}).{tie_note}"
                ),
            }
        if not self.clustering_results.empty:
            ranked = self.clustering_results.sort_values(
                ["Silhouette", "Davies-Bouldin", "Calinski-Harabasz"],
                ascending=[False, True, False],
                na_position="last",
            )
            usable = ranked.dropna(
                subset=["Silhouette", "Davies-Bouldin", "Calinski-Harabasz"],
                how="all",
            )
            if not usable.empty:
                row = usable.iloc[0]
                winners["Clustering"] = {
                    "Model": row["Model"],
                    "Reason": (
                        f"Silhouette={row['Silhouette']:.4f}, "
                        f"Davies-Bouldin={row['Davies-Bouldin']:.4f}, "
                        f"Calinski-Harabasz={row['Calinski-Harabasz']:.4f}."
                    ),
                }
        return winners

    def show_final_summary(self) -> pd.DataFrame:
        winners = self.best_models()
        rows = [
            {
                "Category": category,
                "Best Model": winner["Model"] if winner else "Unavailable",
                "Reason": winner["Reason"] if winner else "No valid results.",
            }
            for category, winner in winners.items()
        ]
        summary = pd.DataFrame(rows)
        print("\nMODEL TESTING SUMMARY")
        for row in summary.to_dict(orient="records"):
            print(f"{row['Category']}: {row['Best Model']}\nReason: {row['Reason']}")
        return summary

    def save_results(
        self, output_dir: str | Path, summary: pd.DataFrame
    ) -> None:
        destination = Path(output_dir)
        destination.mkdir(parents=True, exist_ok=True)
        result_files = {
            "regression_results.csv": self.regression_results,
            "classification_results.csv": self.classification_results,
            "classification_per_class_results.csv": self.per_class_results,
            "clustering_results.csv": self.clustering_results,
            "model_summary.csv": summary,
        }
        for filename, frame in result_files.items():
            frame.to_csv(destination / filename, index=False)

        if importlib.util.find_spec("openpyxl") is None:
            print(
                "Excel workbook not created because openpyxl is not installed; "
                "all CSV result files were saved."
            )
            return
        workbook_path = destination / "model_results.xlsx"
        with pd.ExcelWriter(workbook_path, engine="openpyxl") as writer:
            self.regression_results.to_excel(
                writer, sheet_name="Regression", index=False
            )
            self.classification_results.to_excel(
                writer, sheet_name="Classification", index=False
            )
            self.per_class_results.to_excel(
                writer, sheet_name="Classification by class", index=False
            )
            self.clustering_results.to_excel(
                writer, sheet_name="Clustering", index=False
            )
            summary.to_excel(writer, sheet_name="Summary", index=False)
