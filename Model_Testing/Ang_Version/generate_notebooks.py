import json
import os

ANG_DIR = os.path.dirname(os.path.abspath(__file__))

def save_notebook(filename, cells):
    nb = {
        'cells': cells,
        'metadata': {
            'language_info': {'name': 'python', 'version': '3.14'},
            'kernelspec': {'display_name': 'Python 3 (ipykernel)', 'language': 'python', 'name': 'python3'}
        },
        'nbformat': 4,
        'nbformat_minor': 2
    }
    filepath = os.path.join(ANG_DIR, filename)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(nb, f, indent=2)
    print(f"Successfully generated notebook: {filename}")

# -------------------------------------------------------------
# NOTEBOOK 1: Unsupervised Health Clustering
# -------------------------------------------------------------
cells_nb1 = [
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "# Model 1: Personal Health Profiling (Unsupervised Clustering)\n",
            "**Author / Version:** Ang's Version (Python 3.14 Compatible)\n",
            "\n",
            "## Objective:\n",
            "Segment user survey health records (`BMI`, `AGE_YEARS`, `HAS_CURRENT_ASTHMA`, `HAS_COPD`, `HAS_HEART_DISEASE`, `HAS_DIABETES`, `IS_OBESE`, `IS_CURRENT_SMOKER`, `IS_ACTIVE`) into natural health vulnerability archetypes using **K-Means** and **Agglomerative Clustering**.\n"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "import os\n",
            "import numpy as np\n",
            "import pandas as pd\n",
            "import matplotlib.pyplot as plt\n",
            "import seaborn as sns\n",
            "from sklearn.preprocessing import StandardScaler\n",
            "from sklearn.cluster import KMeans, AgglomerativeClustering\n",
            "from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score\n",
            "\n",
            "# Reproducibility seed\n",
            "RANDOM_STATE = 42\n",
            "np.random.seed(RANDOM_STATE)\n",
            "print('Environment and libraries imported successfully!')"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## Step 1: Load Processed Health Dataset\n"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "health_path = os.path.join('..', 'processed_health_data_2021_2023.csv')\n",
            "if not os.path.exists(health_path):\n",
            "    health_path = os.path.join('..', '..', 'processed_data', 'processed_health_data_2021_2023.csv')\n",
            "\n",
            "df_health = pd.read_csv(health_path)\n",
            "print(f'Loaded Health Dataset Shape: {df_health.shape}')\n",
            "df_health.head()"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## Step 2: Feature Selection & Standard Scaling\n"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "feature_cols = [\n",
            "    'BMI', 'AGE_YEARS', 'IS_FEMALE', 'HAS_CURRENT_ASTHMA', \n",
            "    'HAS_COPD', 'HAS_HEART_DISEASE', 'HAS_DIABETES', 'IS_OBESE', \n",
            "    'IS_CURRENT_SMOKER', 'IS_ACTIVE'\n",
            "]\n",
            "\n",
            "X_health = df_health[feature_cols].dropna()\n",
            "scaler = StandardScaler()\n",
            "X_scaled = scaler.fit_transform(X_health)\n",
            "print(f'Scaled Feature Matrix Shape: {X_scaled.shape}')"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## Step 3: Train K-Means & Agglomerative Clustering\n"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# Sample 5,000 observations for efficient silhouette computation\n",
            "sample_indices = np.random.choice(len(X_scaled), size=min(5000, len(X_scaled)), replace=False)\n",
            "X_sample = X_scaled[sample_indices]\n",
            "\n",
            "# 1. K-Means (K=3)\n",
            "kmeans = KMeans(n_clusters=3, random_state=RANDOM_STATE, n_init=10)\n",
            "kmeans_labels = kmeans.fit_predict(X_scaled)\n",
            "kmeans_sample_labels = kmeans_labels[sample_indices]\n",
            "\n",
            "# 2. Agglomerative Clustering (K=3)\n",
            "agg = AgglomerativeClustering(n_clusters=3)\n",
            "agg_sample_labels = agg.fit_predict(X_sample)\n",
            "\n",
            "# Evaluate metrics\n",
            "km_sil = silhouette_score(X_sample, kmeans_sample_labels)\n",
            "km_db = davies_bouldin_score(X_sample, kmeans_sample_labels)\n",
            "km_ch = calinski_harabasz_score(X_sample, kmeans_sample_labels)\n",
            "\n",
            "agg_sil = silhouette_score(X_sample, agg_sample_labels)\n",
            "agg_db = davies_bouldin_score(X_sample, agg_sample_labels)\n",
            "agg_ch = calinski_harabasz_score(X_sample, agg_sample_labels)\n",
            "\n",
            "results_df = pd.DataFrame({\n",
            "    'Algorithm': ['K-Means (K=3)', 'Agglomerative (K=3)'],\n",
            "    'Silhouette Score': [km_sil, agg_sil],\n",
            "    'Davies-Bouldin Index': [km_db, agg_db],\n",
            "    'Calinski-Harabasz Index': [km_ch, agg_ch]\n",
            "})\n",
            "results_df"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## Step 4: Centroid Profiling & Personal Vulnerability Derivation\n"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "df_health['Cluster_ID'] = kmeans_labels\n",
            "cluster_profiles = df_health.groupby('Cluster_ID')[feature_cols].mean()\n",
            "print('=== Cluster Centroid Feature Means ===')\n",
            "print(cluster_profiles.T)\n",
            "\n",
            "# Calculate continuous Personal Vulnerability Score V (0-100)\n",
            "df_health['Vulnerability_Score'] = np.clip(\n",
            "    df_health['HAS_COPD'] * 30 +\n",
            "    df_health['HAS_CURRENT_ASTHMA'] * 25 +\n",
            "    df_health['HAS_HEART_DISEASE'] * 25 +\n",
            "    df_health['IS_CURRENT_SMOKER'] * 10 +\n",
            "    (df_health['AGE_YEARS'] / 100.0) * 10,\n",
            "    0, 100\n",
            ")\n",
            "\n",
            "plt.figure(figsize=(8, 4))\n",
            "sns.histplot(df_health['Vulnerability_Score'], bins=20, kde=True, color='purple')\n",
            "plt.title('Distribution of Personal Vulnerability Score (0-100)')\n",
            "plt.xlabel('Vulnerability Score')\n",
            "plt.ylabel('Frequency')\n",
            "plt.show()"
        ]
    }
]

# -------------------------------------------------------------
# NOTEBOOK 2: Environmental AQI Regression
# -------------------------------------------------------------
cells_nb2 = [
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "# Model 2: Environmental Air Quality Index (AQI) Regression\n",
            "**Author / Version:** Ang's Version (Python 3.14 Compatible)\n",
            "\n",
            "## Objective:\n",
            "Predict `DAILY_AQI` from chemical precursor indicators and hazardous air pollutants (HAPs) using **Random Forest Regressor**, **Gradient Boosting Regressor**, and **Linear Regression**.\n",
            "\n",
            "**Strict Data Leakage Rule:** Sub-AQI columns (`AQI_*`, `TRUNCATED_*`, `HI_*`, `RESPIRATORY_HAZARD_CONCERN`) are strictly dropped from predictor features.\n"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "import os\n",
            "import numpy as np\n",
            "import pandas as pd\n",
            "import matplotlib.pyplot as plt\n",
            "import seaborn as sns\n",
            "from sklearn.model_selection import train_test_split\n",
            "from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor\n",
            "from sklearn.linear_model import LinearRegression\n",
            "from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score\n",
            "\n",
            "RANDOM_STATE = 42\n",
            "np.random.seed(RANDOM_STATE)\n",
            "print('Imports successful!')"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## Step 1: Load Air Quality Dataset & Prevent Target Leakage\n"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "air_path = os.path.join('..', 'processed_air_quality_data_2021_2023.csv')\n",
            "if not os.path.exists(air_path):\n",
            "    air_path = os.path.join('..', '..', 'processed_data', 'processed_air_quality_data_2021_2023.csv')\n",
            "\n",
            "df_air = pd.read_csv(air_path)\n",
            "print(f'Loaded Air Quality Shape: {df_air.shape}')\n",
            "\n",
            "# Strict feature selection excluding leakage columns\n",
            "leakage_cols = [\n",
            "    'DAILY_AQI', 'AQI_CATEGORY', 'AQI_PM25', 'AQI_PM10', 'AQI_O3_Proxy',\n",
            "    'TRUNCATED_PM25', 'TRUNCATED_PM10', 'TRUNCATED_O3', 'HI_RESPIRATORY',\n",
            "    'HI_NEUROLOGICAL', 'HI_HEMATOLOGICAL', 'RESPIRATORY_HAZARD_CONCERN',\n",
            "    'DATE', 'STATE'\n",
            "]\n",
            "\n",
            "feature_cols = [c for c in df_air.columns if c not in leakage_cols]\n",
            "print(f'Predictor Features ({len(feature_cols)}): {feature_cols}')\n",
            "\n",
            "X = df_air[feature_cols]\n",
            "y = df_air['DAILY_AQI']"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## Step 2: Train-Test Split & Model Training\n"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=RANDOM_STATE)\n",
            "\n",
            "models = {\n",
            "    'Random Forest Regressor': RandomForestRegressor(n_estimators=200, random_state=RANDOM_STATE),\n",
            "    'Gradient Boosting Regressor': GradientBoostingRegressor(n_estimators=150, learning_rate=0.05, random_state=RANDOM_STATE),\n",
            "    'Linear Regression': LinearRegression()\n",
            "}\n",
            "\n",
            "reg_results = []\n",
            "for name, model in models.items():\n",
            "    model.fit(X_train, y_train)\n",
            "    preds = model.predict(X_test)\n",
            "    mae = mean_absolute_error(y_test, preds)\n",
            "    mse = mean_squared_error(y_test, preds)\n",
            "    rmse = np.sqrt(mse)\n",
            "    r2 = r2_score(y_test, preds)\n",
            "    reg_results.append({\n",
            "        'Model': name,\n",
            "        'MAE': mae,\n",
            "        'MSE': mse,\n",
            "        'RMSE': rmse,\n",
            "        'R2 Score': r2\n",
            "    })\n",
            "\n",
            "df_reg = pd.DataFrame(reg_results)\n",
            "df_reg"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## Step 3: Feature Importance Analysis\n"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "rf_reg = models['Random Forest Regressor']\n",
            "importances = pd.Series(rf_reg.feature_importances_, index=feature_cols).sort_values(ascending=False)\n",
            "\n",
            "plt.figure(figsize=(10, 5))\n",
            "sns.barplot(x=importances.values, y=importances.index, palette='viridis')\n",
            "plt.title('Feature Importance for Predicting DAILY_AQI')\n",
            "plt.xlabel('Importance Weight')\n",
            "plt.ylabel('Precursor / Chemical Indicator')\n",
            "plt.show()"
        ]
    }
]

# -------------------------------------------------------------
# NOTEBOOK 3: Composite Health Impact Classification
# -------------------------------------------------------------
cells_nb3 = [
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "# Model 3: Composite Health Impact Engine & Supervised Classification\n",
            "**Author / Version:** Ang's Version (Python 3.14 Compatible)\n",
            "\n",
            "## Objective:\n",
            "1. Standardize date formats and join health data with air quality data on `STATE` and `DATE`.\n",
            "2. Combine Module 1 Personal Vulnerability Score ($V$) + Module 2 Predicted AQI ($A$) into a composite **`HealthImpactScore` (0–100)** and bin into **`HealthImpactClass` (0 to 4)**.\n",
            "3. Train Supervised Classifiers (**Random Forest Classifier**, **Gradient Boosting Classifier**, **Logistic Regression**) to classify health impact tiers.\n"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "import os\n",
            "from datetime import datetime\n",
            "import numpy as np\n",
            "import pandas as pd\n",
            "import matplotlib.pyplot as plt\n",
            "import seaborn as sns\n",
            "from sklearn.model_selection import train_test_split\n",
            "from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier\n",
            "from sklearn.linear_model import LogisticRegression\n",
            "from sklearn.metrics import classification_report, confusion_matrix, accuracy_score, f1_score\n",
            "\n",
            "RANDOM_STATE = 42\n",
            "np.random.seed(RANDOM_STATE)\n",
            "print('Libraries initialized successfully!')"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## Step 1: Standardize Dates and Merge Datasets\n"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "health_path = os.path.join('..', 'processed_health_data_2021_2023.csv')\n",
            "if not os.path.exists(health_path):\n",
            "    health_path = os.path.join('..', '..', 'processed_data', 'processed_health_data_2021_2023.csv')\n",
            "\n",
            "air_path = os.path.join('..', 'processed_air_quality_data_2021_2023.csv')\n",
            "if not os.path.exists(air_path):\n",
            "    air_path = os.path.join('..', '..', 'processed_data', 'processed_air_quality_data_2021_2023.csv')\n",
            "\n",
            "df_health = pd.read_csv(health_path)\n",
            "df_air = pd.read_csv(air_path)\n",
            "\n",
            "# Convert MMDDYYYY -> YYYY-MM-DD\n",
            "def convert_health_date(d_str):\n",
            "    d_str = str(d_str).strip().zfill(8)\n",
            "    return datetime.strptime(d_str, '%m%d%Y').strftime('%Y-%m-%d')\n",
            "\n",
            "df_health['DATE'] = df_health['DATE'].apply(convert_health_date)\n",
            "df_merged = pd.merge(df_health, df_air, on=['STATE', 'DATE'], how='inner')\n",
            "print(f'Merged Dataset Shape: {df_merged.shape}')\n",
            "df_merged.head(3)"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## Step 2: Compute HealthImpactScore (0-100) & HealthImpactClass (0-4)\n"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# Personal Vulnerability V (0-100)\n",
            "df_merged['Vulnerability_Score'] = np.clip(\n",
            "    df_merged['HAS_COPD'] * 30 +\n",
            "    df_merged['HAS_CURRENT_ASTHMA'] * 25 +\n",
            "    df_merged['HAS_HEART_DISEASE'] * 25 +\n",
            "    df_merged['IS_CURRENT_SMOKER'] * 10 +\n",
            "    (df_merged['AGE_YEARS'] / 100.0) * 10,\n",
            "    0, 100\n",
            ")\n",
            "\n",
            "# Normalized AQI Exposure Score A_norm (0-100)\n",
            "df_merged['AQI_Norm'] = np.minimum(100.0, (df_merged['DAILY_AQI'] / 300.0) * 100.0)\n",
            "\n",
            "# Composite Health Impact Score (50% AQI + 50% Vulnerability + Interaction Bonus)\n",
            "df_merged['HealthImpactScore'] = 0.5 * df_merged['AQI_Norm'] + 0.5 * df_merged['Vulnerability_Score']\n",
            "df_merged.loc[(df_merged['DAILY_AQI'] >= 150) & (df_merged['Vulnerability_Score'] >= 60), 'HealthImpactScore'] += 15.0\n",
            "df_merged['HealthImpactScore'] = np.minimum(100.0, df_merged['HealthImpactScore'])\n",
            "\n",
            "# Bin into HealthImpactClass (0: Very High, 1: High, 2: Moderate, 3: Low, 4: Very Low)\n",
            "def assign_class(score):\n",
            "    if score >= 80: return 0  # Very High\n",
            "    elif score >= 60: return 1  # High\n",
            "    elif score >= 40: return 2  # Moderate\n",
            "    elif score >= 20: return 3  # Low\n",
            "    else: return 4  # Very Low\n",
            "\n",
            "df_merged['HealthImpactClass'] = df_merged['HealthImpactScore'].apply(assign_class)\n",
            "print('Health Impact Class Distribution:')\n",
            "print(df_merged['HealthImpactClass'].value_counts().sort_index())"
        ]
    },
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## Step 3: Supervised Classifier Training & Evaluation\n"
        ]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "feature_cols = [\n",
            "    'BMI', 'AGE_YEARS', 'IS_FEMALE', 'HAS_CURRENT_ASTHMA', 'HAS_COPD',\n",
            "    'HAS_HEART_DISEASE', 'HAS_DIABETES', 'IS_OBESE', 'IS_CURRENT_SMOKER', 'IS_ACTIVE',\n",
            "    'OFP_Ozone_Precursor_Index', 'Nitrogenous_VOC_Index', 'Combustion_VOC_Index',\n",
            "    'Formaldehyde', 'Benzene', 'PM25_Toxic_Metal_Score'\n",
            "]\n",
            "X = df_merged[feature_cols]\n",
            "y = df_merged['HealthImpactClass']\n",
            "\n",
            "X_train, X_test, y_train, y_test = train_test_split(\n",
            "    X, y, test_size=0.2, random_state=RANDOM_STATE, stratify=y\n",
            ")\n",
            "\n",
            "clf_models = {\n",
            "    'Random Forest Classifier': RandomForestClassifier(n_estimators=200, class_weight='balanced', random_state=RANDOM_STATE),\n",
            "    'Gradient Boosting Classifier': GradientBoostingClassifier(n_estimators=100, random_state=RANDOM_STATE),\n",
            "    'Logistic Regression': LogisticRegression(max_iter=1000, class_weight='balanced', random_state=RANDOM_STATE)\n",
            "}\n",
            "\n",
            "clf_results = []\n",
            "for name, model in clf_models.items():\n",
            "    model.fit(X_train, y_train)\n",
            "    preds = model.predict(X_test)\n",
            "    acc = accuracy_score(y_test, preds)\n",
            "    f1 = f1_score(y_test, preds, average='weighted')\n",
            "    clf_results.append({'Model': name, 'Accuracy': acc, 'Weighted F1-Score': f1})\n",
            "    print(f'=== {name} Classification Report ===')\n",
            "    print(classification_report(y_test, preds, zero_division=0))\n",
            "\n",
            "df_clf = pd.DataFrame(clf_results)\n",
            "df_clf"
        ]
    }
]

# Generate all 3 notebooks
save_notebook('01_unsupervised_health_clustering.ipynb', cells_nb1)
save_notebook('02_environmental_aqi_regression.ipynb', cells_nb2)
save_notebook('03_composite_health_impact_classification.ipynb', cells_nb3)
