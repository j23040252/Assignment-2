"""Run regression, classification, and clustering comparisons."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from model_testing import (
    ClassificationEvaluator,
    ClusteringEvaluator,
    ComparisonManager,
    DataManager,
    ModelFactory,
    RegressionEvaluator,
    evaluate_and_visualize,
)


PROJECT_DIR = Path(__file__).resolve().parent


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Evaluate models using joined health and air-quality data."
    )
    parser.add_argument(
        "--regression-target",
        default="DAILY_AQI",
        help="Numeric target column (default: DAILY_AQI).",
    )
    parser.add_argument(
        "--classification-target",
        default="AQI_CATEGORY",
        help="Categorical target column (default: AQI_CATEGORY).",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=PROJECT_DIR / "results",
        help="Directory for CSV results and visualizations.",
    )
    parser.add_argument(
        "--skip-xgboost",
        action="store_true",
        help="Skip the XGBoost regressor and classifier.",
    )
    return parser.parse_args()


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")

    args = parse_args()
    data_manager = DataManager(
        air_quality_path=PROJECT_DIR / "processed_air_quality_data_2021_2023.csv",
        health_data_path=PROJECT_DIR / "processed_health_data_2021_2023.csv",
    )
    data_manager.load_data()
    joined_data = data_manager.clean_data()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    joined_data.to_csv(args.output_dir / "combined_health_air_quality.csv", index=False)
    print(
        "Joined data: "
        f"{data_manager.join_report['matched_rows']:,} matched rows; "
        f"{data_manager.join_report['unmatched_health_rows']:,} health rows "
        "had no matching air-quality date."
    )
    if args.classification_target == "AQI_CATEGORY":
        print(
            "AQI_CATEGORY currently has only Good and Moderate labels, so the "
            "classification task is binary and strongly imbalanced."
        )
        print(
            "The target is derived from same-day air-quality readings. A high "
            "score evaluates classification of those readings, not future "
            "forecasting or a causal health effect."
        )

    include_xgboost = not args.skip_xgboost
    regression = RegressionEvaluator(data_manager, args.regression_target)
    for name, model in ModelFactory.regression_models(
        include_xgboost=include_xgboost
    ).items():
        regression.add_model(name, model)

    classification = ClassificationEvaluator(
        data_manager, args.classification_target
    )
    for name, model in ModelFactory.classification_models(
        include_xgboost=include_xgboost
    ).items():
        classification.add_model(name, model)

    clustering = ClusteringEvaluator(data_manager)
    for name, model in ModelFactory.clustering_models().items():
        clustering.add_model(name, model)

    comparison = ComparisonManager()
    evaluate_and_visualize(
        regression,
        classification,
        clustering,
        comparison,
        args.output_dir,
    )
    print("\nREGRESSION RESULTS")
    regression.show_results()
    print("\nCLASSIFICATION RESULTS")
    classification.show_results()
    print("\nCLUSTERING RESULTS")
    clustering.show_results()
    summary = comparison.show_final_summary()
    comparison.save_results(args.output_dir, summary)
    print(f"\nResults saved under: {args.output_dir.resolve()}")
    print(
        f"Joined modelling dataset contains {len(joined_data):,} rows. "
        "All supervised models for a target share the same state-date split."
    )


if __name__ == "__main__":
    main()
