from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from sklearn.model_selection import GroupShuffleSplit

@dataclass
class PreparedData:
    """Raw train/test partitions shared by every model for one target."""

    X_train: pd.DataFrame
    X_test: pd.DataFrame
    y_train: pd.Series
    y_test: pd.Series
    train_groups: pd.Series
    test_groups: pd.Series
    target: str

class DataManager:
    """Loads, validates, joins, and splits the input datasets."""

    KEY_COLUMNS = ("STATE", "DATE")

    def __init__(
        self,
        air_quality_path: str | Path,
        health_data_path: str | Path,
        random_state: int = 42,
    ) -> None:
        self.air_quality_path = Path(air_quality_path)
        self.health_data_path = Path(health_data_path)
        self.random_state = random_state
        self.air_quality: pd.DataFrame | None = None
        self.health_data: pd.DataFrame | None = None
        self.data: pd.DataFrame | None = None
        self._prepared: dict[tuple[Any, ...], PreparedData] = {}
        self.join_report: dict[str, int] = {}

    def load_data(self) -> None:
        """Read each source CSV once."""
        for path in (self.air_quality_path, self.health_data_path):
            if not path.is_file():
                raise FileNotFoundError(f"Dataset file not found: {path}")

        self.air_quality = pd.read_csv(self.air_quality_path)
        self.health_data = pd.read_csv(self.health_data_path)

    def clean_data(self) -> pd.DataFrame:
        """Normalize join keys and join each person record to its daily reading."""
        if self.air_quality is None or self.health_data is None:
            self.load_data()
        assert self.air_quality is not None
        assert self.health_data is not None

        required_keys = set(self.KEY_COLUMNS)
        for name, frame in (
            ("air-quality", self.air_quality),
            ("health", self.health_data),
        ):
            missing = required_keys.difference(frame.columns)
            if missing:
                raise ValueError(
                    f"The {name} dataset is missing join column(s): "
                    f"{', '.join(sorted(missing))}"
                )

        air = self.air_quality.copy()
        health = self.health_data.copy()
        air["DATE"] = pd.to_datetime(air["DATE"], errors="coerce")

        health_dates = health["DATE"].astype("string").str.strip().str.zfill(8)
        health["DATE"] = pd.to_datetime(
            health_dates, format="%m%d%Y", errors="coerce"
        )
        invalid_air_dates = int(air["DATE"].isna().sum())
        invalid_health_dates = int(health["DATE"].isna().sum())
        if invalid_air_dates or invalid_health_dates:
            raise ValueError(
                "Invalid dates prevent a reliable join: "
                f"{invalid_air_dates} air-quality rows and "
                f"{invalid_health_dates} health rows."
            )

        air["STATE"] = air["STATE"].astype("string").str.strip()
        health["STATE"] = health["STATE"].astype("string").str.strip()
        if air.duplicated(list(self.KEY_COLUMNS)).any():
            raise ValueError(
                "Air-quality data must contain at most one row per STATE and DATE."
            )

        merged = health.merge(
            air,
            on=list(self.KEY_COLUMNS),
            how="left",
            validate="many_to_one",
            indicator=True,
            suffixes=("_health", "_air"),
        )
        unmatched = int(merged["_merge"].eq("left_only").sum())
        matched = merged.loc[merged["_merge"].eq("both")].drop(columns="_merge")
        matched["YEAR"] = matched["DATE"].dt.year
        matched["MONTH"] = matched["DATE"].dt.month
        matched["DAY_OF_WEEK"] = matched["DATE"].dt.dayofweek

        if matched.empty:
            raise ValueError("No health rows matched air-quality readings.")

        self.join_report = {
            "health_rows": len(health),
            "air_quality_rows": len(air),
            "matched_rows": len(matched),
            "unmatched_health_rows": unmatched,
        }
        self.air_quality = air
        self.health_data = health
        self.data = matched.reset_index(drop=True)
        self._prepared.clear()
        return self.data

    def prepare_data(
        self,
        target: str,
        test_size: float = 0.2,
        random_state: int | None = None,
        feature_columns: list[str] | None = None,
        classification: bool = False,
    ) -> PreparedData:
        """Create and cache one grouped split for all models using this target."""
        if self.data is None:
            self.clean_data()
        assert self.data is not None

        if not 0 < test_size < 1:
            raise ValueError("test_size must be between 0 and 1.")
        if target not in self.data.columns:
            raise ValueError(
                f"Target '{target}' is not in the joined dataset. "
                f"Available columns: {', '.join(self.data.columns)}"
            )

        seed = self.random_state if random_state is None else random_state
        feature_key = tuple(feature_columns) if feature_columns is not None else None
        cache_key = (target, test_size, seed, feature_key, classification)
        if cache_key in self._prepared:
            return self._prepared[cache_key]

        data = self.data.loc[self.data[target].notna()].copy()
        if feature_columns is None:
            excluded = {"DATE", target}
            excluded.update(self._target_leakage_columns(target, data.columns))
            feature_columns = [
                column
                for column in data.columns
                if column not in excluded and column != "_merge"
            ]
        else:
            missing = set(feature_columns).difference(data.columns)
            if missing:
                raise ValueError(
                    f"Unknown feature column(s): {', '.join(sorted(missing))}"
                )
            if target in feature_columns:
                raise ValueError("The target column cannot also be a feature.")

        if not feature_columns:
            raise ValueError("No feature columns remain after excluding the target.")
        y = data[target].copy()
        if classification and y.nunique() < 2:
            raise ValueError(
                "The selected classification target has fewer than two classes."
            )
        if not pd.api.types.is_numeric_dtype(data[target]):
            if data[target].astype("string").nunique() < 2:
                raise ValueError("The selected target contains fewer than two classes.")

        X = data.loc[:, feature_columns].copy()
        groups = (
            data["STATE"].astype("string")
            + "|"
            + data["DATE"].dt.strftime("%Y-%m-%d")
        )

        split: tuple[np.ndarray, np.ndarray] | None = None
        for attempt in range(50):
            splitter = GroupShuffleSplit(
                n_splits=1,
                test_size=test_size,
                random_state=seed + attempt,
            )
            train_indices, test_indices = next(splitter.split(X, y, groups))
            if not classification or (
                set(y.unique()).issubset(set(y.iloc[train_indices].unique()))
                and set(y.unique()).issubset(set(y.iloc[test_indices].unique()))
            ):
                split = (train_indices, test_indices)
                break

        if split is None:
            raise ValueError(
                f"Could not create a grouped train/test split where every class in "
                f"'{target}' appears on both sides. Consider a larger test_size or "
                "a different classification target."
            )

        train_indices, test_indices = split
        prepared = PreparedData(
            X_train=X.iloc[train_indices].reset_index(drop=True),
            X_test=X.iloc[test_indices].reset_index(drop=True),
            y_train=y.iloc[train_indices].reset_index(drop=True),
            y_test=y.iloc[test_indices].reset_index(drop=True),
            train_groups=groups.iloc[train_indices].reset_index(drop=True),
            test_groups=groups.iloc[test_indices].reset_index(drop=True),
            target=target,
        )
        self._prepared[cache_key] = prepared
        return prepared

    def clustering_data(self) -> pd.DataFrame:
        """Return one row per state-day, not duplicated person-level records."""
        if self.air_quality is None:
            self.load_data()
        assert self.air_quality is not None
        return self.air_quality.reset_index(drop=True).copy()

    @staticmethod
    def _target_leakage_columns(
        target: str, columns: pd.Index
    ) -> set[str]:
        if target == "AQI_CATEGORY" or target == "DAILY_AQI":
            return {
                column
                for column in columns
                if column == "DAILY_AQI"
                or column.startswith("AQI_")
                or column.startswith("TRUNCATED_PM")
                or column == "TRUNCATED_O3"
            }
        if target.startswith("HI_"):
            return {
                column
                for column in columns
                if column.startswith("HI_")
                or column == "RESPIRATORY_HAZARD_CONCERN"
            }
        return set()
