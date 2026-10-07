# Health and Air-Quality Model Evaluation

This folder contains a reusable evaluation framework for the health and air-quality CSV files.

## Project structure

```text
Model_Testing/
├── model_testing/
│   ├── data.py             # Loading, date normalization, joining, shared splits
│   ├── models.py           # Regression, classification, and clustering factories
│   ├── evaluators.py       # Shared base and category-specific evaluators
│   ├── comparison.py       # Tables, rankings, summaries, and result exports
│   ├── visualization.py   # Regression, classification, and clustering plots
│   └── workflow.py         # Connects evaluation and visualization steps
├── run_model_evaluation.py # Main command-line entry point
├── model_evaluation.py     # Backwards-compatible exports
├── processed_*.csv         # Input datasets
└── results/                # Joined data, result tables, workbook, and figures
```

## Data join and targets

The framework normalizes health dates (`MMDDYYYY`) and air-quality dates (`YYYY-MM-DD`), then joins on `STATE` and `DATE`. Since each air-quality row describes a state-day and health rows describe individuals, the join is intentionally one-to-many. Health rows without a matching reading are excluded from modelling and counted in the run summary.

Defaults use `DAILY_AQI` for regression and `AQI_CATEGORY` for classification. The air-quality file has no `API` column; it does contain `DAILY_AQI` and several hazard-index columns, such as `HI_RESPIRATORY`. The current AQI category column contains only `Good` and `Moderate`, with a strong class imbalance. The framework detects the classes from the selected target and supports multiclass targets too.

The default model set is:

| Category | Models |
|---|---|
| Regression | XGBoost Regressor, Random Forest Regressor, Multiple Linear Regression, Gradient Boosting Regressor |
| Classification | LightGBM Classifier, Random Forest Classifier, Multinomial Logistic Regression, XGBoost Classifier |
| Clustering | K-Prototypes, Agglomerative Hierarchical Clustering, K-Means |

K-Prototypes keeps categorical columns (such as state) as categories and scales numeric columns separately. Multinomial Logistic Regression uses scikit-learn's `LogisticRegression`; with this input's two classes it performs binary logistic regression, and uses the multinomial objective when the selected target has more than two classes.

For an AQI target, AQI-derived columns are excluded from its predictors to reduce target leakage. For hazard-index targets, the other HI columns and `RESPIRATORY_HAZARD_CONCERN` are excluded. Supervised splits keep all rows from a state-date group on the same side of the split. Imputers, encoders, and scalers are fitted inside each model pipeline using its training data only.

`AQI_CATEGORY` is a label derived from same-day AQI readings, and the current input data contains only `Good` and `Moderate`. A high score therefore measures classification of those readings; it is not a forecast of future air quality or evidence that pollution caused an individual's health condition.

Clustering uses the air-quality table directly, so a state-day is not repeated once for every health record. It excludes known label/target columns and uses a deterministic sample of up to 3,000 state-days to keep Agglomerative Clustering and DBSCAN practical.

## Run

In Windows PowerShell, create and activate an environment outside the OneDrive
project path, then install dependencies. Keeping the environment outside a
non-ASCII Windows path avoids native-library loading issues with packages such
as NumPy:

```powershell
py -3.11 -m venv "$env:USERPROFILE\.venvs\Model_Testing"
& "$env:USERPROFILE\.venvs\Model_Testing\Scripts\Activate.ps1"
python -m pip install -r .\requirements.txt
```

Run all model categories:

```powershell
python .\run_model_evaluation.py
```

To omit the XGBoost models (LightGBM and K-Prototypes remain enabled):

```powershell
python .\run_model_evaluation.py --skip-xgboost
```

Choose different targets when needed:

```powershell
python .\run_model_evaluation.py --regression-target HI_RESPIRATORY --classification-target HAS_CURRENT_ASTHMA
```

The script writes `combined_health_air_quality.csv`, the requested result CSVs, an Excel workbook when `openpyxl` is available, and model plots under `results/`. Clustering parameters such as DBSCAN `eps` may need tuning for a particular research question.
