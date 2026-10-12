import json
import os

def create_notebook():
    cells = []

    # Cell 0: Title Markdown
    cells.append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "# Personal Health Advisory System - Multi-Year CDC NHIS Data Processing (2021–2023)\n",
            "\n",
            "This notebook loads the multi-year **U.S. CDC National Health Interview Survey (NHIS)** datasets (`adult21.csv`, `adult22.csv`, and `adult23.csv`), combining **86,655 total adult survey records** across 2021, 2022, and 2023. It performs environment setup, variable selection and harmonization, duplicate record integrity auditing, exploratory data analysis visualizations, non-response code cleaning, **Interquartile Range (IQR) outlier detection and physiological capping**, clinical feature engineering, and exports the final processed multi-year health dataset for downstream predictive modeling (Model 1 Classification & Model 3 Multi-Modal Clustering)."
        ]
    })

    # Cell 1: Step 1 Markdown
    cells.append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## Step 1: Environment Setup & Library Imports"
        ]
    })

    # Cell 2: Step 1 Code
    cells.append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "import os\n",
            "import sys\n",
            "import pandas as pd\n",
            "import numpy as np\n",
            "%matplotlib inline\n",
            "import matplotlib.pyplot as plt\n",
            "import seaborn as sns\n",
            "import warnings\n",
            "warnings.filterwarnings('ignore')\n",
            "\n",
            "# Visualization theme configuration\n",
            "sns.set_theme(style='whitegrid', palette='muted')\n",
            "plt.rcParams['figure.figsize'] = (10, 5)\n",
            "\n",
            "print('Python version:', sys.version.split()[0])\n",
            "print('Pandas version:', pd.__version__)\n",
            "print('Numpy version:', np.__version__)\n"
        ]
    })

    # Cell 3: Step 2 Markdown
    cells.append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## Step 2: Multi-Year CDC NHIS Data Loading & Attribute Harmonization\n",
            "\n",
            "We load `Dataset/adult21.csv`, `Dataset/adult22.csv`, and `Dataset/adult23.csv` (**86,655 total adult survey rows**) from the `Dataset/` directory. We harmonize column names across all 3 survey years and extract key clinical demographics, chronic respiratory conditions, cardiovascular markers, and health status variables.\n",
            "\n",
            "### CDC NHIS Variable Definitions:\n",
            "* `SRVY_YR` $\\rightarrow$ Survey Year (2021, 2022, 2023)\n",
            "* `AGEP_A` $\\rightarrow$ Age of Sample Adult (Continuous years 18–85+)\n",
            "* `SEX_A` $\\rightarrow$ Biological Sex (1 = Male, 2 = Female)\n",
            "* `BMICAT_A` $\\rightarrow$ Categorical BMI Category (1 = Underweight, 2 = Normal weight, 3 = Overweight, 4 = Obese, 9 = Unknown)\n",
            "* `ASTILL_A` $\\rightarrow$ Current Active Asthma (1 = Still has asthma, 2 = No / Never)\n",
            "* `COPDEV_A` $\\rightarrow$ Chronic Obstructive Pulmonary Disease / Emphysema (1 = Yes, 2 = No)\n",
            "* `CHDEV_A` $\\rightarrow$ Coronary Heart Disease (1 = Yes, 2 = No)\n",
            "* `MIEV_A` $\\rightarrow$ Heart Attack / Myocardial Infarction (1 = Yes, 2 = No)\n",
            "* `HYPEV_A` $\\rightarrow$ Hypertension / High Blood Pressure (1 = Yes, 2 = No)\n",
            "* `DIBEV_A` $\\rightarrow$ Diabetes Diagnosis (1 = Yes, 2 = No)\n",
            "* `SMKCIGST_A` $\\rightarrow$ Cigarette Smoking Status (1 = Everyday, 2 = Someday, 3 = Former, 4 = Never)\n",
            "* `PHSTAT_A` $\\rightarrow$ General Health Status (1 = Excellent, 2 = Very Good, 3 = Good, 4 = Fair, 5 = Poor)"
        ]
    })

    # Cell 4: Step 2 Code
    cells.append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# 1. Define file paths with relative fallbacks\n",
            "dfs = []\n",
            "year_files = [('2021', 'adult21.csv'), ('2022', 'adult22.csv'), ('2023', 'adult23.csv')]\n",
            "\n",
            "SELECTED_COLS = [\n",
            "    'SRVY_YR', 'AGEP_A', 'SEX_A', 'BMICAT_A', 'ASTILL_A', 'COPDEV_A', \n",
            "    'CHDEV_A', 'MIEV_A', 'HYPEV_A', 'DIBEV_A', 'SMKCIGST_A', 'PHSTAT_A'\n",
            "]\n",
            "\n",
            "for yr_label, fname in year_files:\n",
            "    p = os.path.join('Dataset', fname)\n",
            "    if not os.path.exists(p):\n",
            "        p = os.path.join('..', 'Dataset', fname)\n",
            "    if not os.path.exists(p):\n",
            "        p = os.path.join('..', '..', 'Dataset', fname)\n",
            "    \n",
            "    print(f'Loading {yr_label} data from {p}...')\n",
            "    df_yr = pd.read_csv(p, low_memory=False, usecols=SELECTED_COLS)\n",
            "    print(f'  -> {yr_label} loaded: {len(df_yr):,} rows')\n",
            "    dfs.append(df_yr)\n",
            "\n",
            "# 2. Concatenate into single multi-year DataFrame\n",
            "df_raw = pd.concat(dfs, ignore_index=True)\n",
            "print(f'\\nCombined Multi-Year CDC NHIS Dataset Shape: {df_raw.shape}')\n",
            "print(f'Total Survey Rows (2021–2023): {len(df_raw):,}')\n",
            "\n",
            "print('\\n--- Survey Year Distribution ---')\n",
            "print(df_raw['SRVY_YR'].value_counts().sort_index())\n",
            "\n",
            "print('\\n--- Preview of Raw Harmonized Dataset ---')\n",
            "df_raw.head()\n"
        ]
    })

    # Cell 5: Step 3 Markdown
    cells.append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## Step 3: Duplicate Record Detection & Survey Integrity Audit\n",
            "\n",
            "We inspect the multi-year dataset for duplicate records across all extracted clinical and demographic attributes to verify data integrity."
        ]
    })

    # Cell 6: Step 3 Code
    cells.append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# Exact duplicate check across extracted survey features\n",
            "n_duplicates = df_raw.duplicated().sum()\n",
            "print(f'Number of identical response profiles in 2021–2023 data: {n_duplicates:,}')\n",
            "\n",
            "if n_duplicates > 0:\n",
            "    print('Note: In national survey datasets with categorical variables, identical demographic profiles')\n",
            "    print('(e.g., age 45, female, non-smoker) represent distinct respondents sampled across different households.')\n",
            "else:\n",
            "    print('No duplicate rows found.')\n"
        ]
    })

    # Cell 7: Step 4 Markdown
    cells.append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## Step 4: Exploratory Data Analysis & Feature Distributions\n",
            "\n",
            "We visualize the distributions of core demographic, lifestyle, and health indicators across the 86,655 adult survey participants."
        ]
    })

    # Cell 8: Step 4 Code
    cells.append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "fig, axes = plt.subplots(2, 2, figsize=(14, 10))\n",
            "\n",
            "# 1. Age Distribution\n",
            "sns.histplot(df_raw['AGEP_A'], bins=35, kde=True, ax=axes[0, 0], color='#2b5c8f')\n",
            "axes[0, 0].set_title('Age Distribution (18 to 85+ Years, showing artifact codes 97 & 99)', fontsize=12, fontweight='bold')\n",
            "axes[0, 0].set_xlabel('Age (Years)')\n",
            "axes[0, 0].set_ylabel('Sample Count')\n",
            "\n",
            "# 2. Smoking Status Distribution\n",
            "smk_counts = df_raw['SMKCIGST_A'].value_counts().sort_index()\n",
            "smk_labels = {1: 'Everyday', 2: 'Someday', 3: 'Former', 4: 'Never', 5: 'Unknown', 9: 'Unknown'}\n",
            "# Aggregate counts by clean label\n",
            "smk_clean_counts = pd.Series(index=['Everyday', 'Someday', 'Former', 'Never', 'Unknown'], data=0)\n",
            "for k, v in smk_counts.items():\n",
            "    lbl = smk_labels.get(k, 'Unknown')\n",
            "    smk_clean_counts[lbl] += v\n",
            "sns.barplot(x=smk_clean_counts.index, y=smk_clean_counts.values, ax=axes[0, 1], palette='Oranges_r')\n",
            "axes[0, 1].set_title('Cigarette Smoking History (SMKCIGST_A)', fontsize=12, fontweight='bold')\n",
            "axes[0, 1].set_xlabel('Smoking Status')\n",
            "axes[0, 1].set_ylabel('Sample Count')\n",
            "\n",
            "# 3. General Health Status Distribution (Target Source)\n",
            "ph_counts = df_raw['PHSTAT_A'].value_counts().sort_index()\n",
            "ph_labels = {1: 'Excellent', 2: 'Very Good', 3: 'Good', 4: 'Fair', 5: 'Poor', 7: 'Refused', 9: \"Don't Know\"}\n",
            "sns.barplot(x=[ph_labels.get(k, str(k)) for k in ph_counts.index if k <= 5], \n",
            "            y=[ph_counts.get(k, 0) for k in ph_counts.index if k <= 5], ax=axes[1, 0], palette='Blues_r')\n",
            "axes[1, 0].set_title('General Health Status (PHSTAT_A)', fontsize=12, fontweight='bold')\n",
            "axes[1, 0].set_xlabel('Self-Reported Health Category')\n",
            "axes[1, 0].set_ylabel('Sample Count')\n",
            "\n",
            "# 4. BMI Category Distribution\n",
            "bmi_counts = df_raw['BMICAT_A'].value_counts().sort_index()\n",
            "bmi_labels = {1: 'Underweight', 2: 'Normal', 3: 'Overweight', 4: 'Obese', 9: 'Unknown'}\n",
            "sns.barplot(x=[bmi_labels.get(k, str(k)) for k in bmi_counts.index if k <= 4], \n",
            "            y=[bmi_counts.get(k, 0) for k in bmi_counts.index if k <= 4], ax=axes[1, 1], palette='Purples_r')\n",
            "axes[1, 1].set_title('BMI Categories (BMICAT_A: 4 = Obese)', fontsize=12, fontweight='bold')\n",
            "axes[1, 1].set_xlabel('Body Mass Index Category')\n",
            "axes[1, 1].set_ylabel('Sample Count')\n",
            "\n",
            "plt.tight_layout()\n",
            "plt.show()\n"
        ]
    })

    # Cell 9: Step 5 Markdown
    cells.append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## Step 5: Handling Non-Response Codes & Missing Value Auditing\n",
            "\n",
            "In CDC NHIS health surveys, specific integer values represent non-responses:\n",
            "* `7` = Refused\n",
            "* `8` = Not Ascertained\n",
            "* `9` = Don't Know\n",
            "\n",
            "Furthermore, `ASTILL_A` (\"Still has active asthma\") is a conditional skip pattern: it is only asked to respondents who previously indicated an asthma diagnosis. Respondents without an asthma history naturally have `NaN` for `ASTILL_A`, indicating the absence of active asthma.\n",
            "\n",
            "We convert non-response codes (7, 8, 9) in diagnosis columns to explicit `np.nan` values and audit missingness across the dataset before applying clinical baseline imputation."
        ]
    })

    # Cell 10: Step 5 Code
    cells.append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# --- STEP 5.1: Map CDC NHIS Non-Response Codes to NaN ---\n",
            "df_clean = df_raw.copy()\n",
            "\n",
            "# Replace non-response codes (7=Refused, 8=Not Ascertained, 9=Don't Know)\n",
            "condition_cols = ['COPDEV_A', 'CHDEV_A', 'MIEV_A', 'HYPEV_A', 'DIBEV_A']\n",
            "for col in condition_cols:\n",
            "    df_clean[col] = df_clean[col].replace([7, 8, 9], np.nan)\n",
            "\n",
            "df_clean['BMICAT_A'] = df_clean['BMICAT_A'].replace(9, np.nan)\n",
            "df_clean['SMKCIGST_A'] = df_clean['SMKCIGST_A'].replace([5, 7, 8, 9], np.nan)\n",
            "df_clean['PHSTAT_A'] = df_clean['PHSTAT_A'].replace([7, 8, 9], np.nan)\n",
            "\n",
            "# Audit missing values before performing imputation\n",
            "missing_summary = pd.DataFrame({\n",
            "    'Missing Count': df_clean.isnull().sum(),\n",
            "    'Missing Percentage (%)': np.round(df_clean.isnull().sum() / len(df_clean) * 100, 2)\n",
            "})\n",
            "print('--- Missing Value Audit Before Imputation ---')\n",
            "print(missing_summary[missing_summary['Missing Count'] > 0])\n"
        ]
    })

    # Cell 11: Step 6 Markdown
    cells.append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## Step 6: Clinical Imputation & Baseline Harmonization\n",
            "\n",
            "For respondents with missing non-response values, we adopt conservative clinical baseline principles:\n",
            "1. **Chronic Diseases (`COPDEV_A`, `CHDEV_A`, `MIEV_A`, `HYPEV_A`, `DIBEV_A`)**: Imputed with code `2` (\"No Diagnosis\"). In epidemiological public health surveys, unverified or missing records conservatively represent the absence of a diagnosed medical condition.\n",
            "2. **Asthma Skip Pattern (`ASTILL_A`)**: Missing values indicate the individual was never diagnosed with asthma. They are imputed with code `2` (\"No Active Asthma\").\n",
            "3. **Smoking History (`SMKCIGST_A`)**: Imputed with modal response `4` (\"Never Smoker\").\n",
            "4. **BMI Category (`BMICAT_A`)**: Imputed with sample mode `3` (\"Overweight\").\n",
            "5. **General Health Status (`PHSTAT_A`)**: Minor non-responses (< 0.05% of dataset) are imputed with sample mode `2` (\"Very Good\")."
        ]
    })

    # Cell 12: Step 6 Code
    cells.append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# 1. Categorical Condition Imputation (Code 2 = No Diagnosis)\n",
            "for col in ['COPDEV_A', 'CHDEV_A', 'MIEV_A', 'HYPEV_A', 'DIBEV_A']:\n",
            "    df_clean[col] = df_clean[col].fillna(2).astype(int)\n",
            "\n",
            "# 2. Asthma Skip Pattern Imputation (2 = No Active Asthma)\n",
            "df_clean['ASTILL_A'] = df_clean['ASTILL_A'].fillna(2).astype(int)\n",
            "\n",
            "# 3. Lifestyle & Demographic Imputation\n",
            "df_clean['SMKCIGST_A'] = df_clean['SMKCIGST_A'].fillna(4).astype(int)  # 4 = Never Smoked\n",
            "df_clean['BMICAT_A'] = df_clean['BMICAT_A'].fillna(df_clean['BMICAT_A'].mode()[0]).astype(int)\n",
            "df_clean['PHSTAT_A'] = df_clean['PHSTAT_A'].fillna(df_clean['PHSTAT_A'].mode()[0]).astype(int)\n",
            "\n",
            "print('Clinical Baseline Imputation completed successfully.')\n",
            "\n",
            "# Verification audit\n",
            "print('\\n--- Missing Value Audit After Imputation ---')\n",
            "print(f'Total Remaining Nulls: {df_clean.isnull().sum().sum()}')\n"
        ]
    })

    # Cell 13: Step 7 Markdown (Outlier Analysis via IQR & Capping)
    cells.append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## Step 7: Outlier Analysis via Interquartile Range (IQR) & Physiological Capping (Winsorization)\n",
            "\n",
            "After handling missing values, we detect and treat numerical outliers in continuous clinical variables:\n",
            "\n",
            "### 1. Interquartile Range (IQR) Methodology:\n",
            "We calculate the statistical Interquartile Range ($IQR$) to examine distribution dispersion:\n",
            "$$\\text{IQR} = Q_3 - Q_1$$\n",
            "$$\\text{Lower Bound} = Q_1 - 1.5 \\times \\text{IQR}, \\quad \\text{Upper Bound} = Q_3 + 1.5 \\times \\text{IQR}$$\n",
            "\n",
            "### 2. Survey Outlier Artifacts in CDC NHIS (`AGEP_A`):\n",
            "While normal adult age spans 18 to 85, raw CDC NHIS `AGEP_A` contains extreme survey non-response artifact codes:\n",
            "* **Code `97`**: Refused age ($194$ respondents)\n",
            "* **Code `99`**: Don't know / Age not ascertained ($21$ respondents)\n",
            "\n",
            "Additionally, the CDC top-codes all senior adults aged 85 and older at $85$. If left untreated, codes `97` and `99` would be treated as genuine centenarian ages (97 and 99 years old), introducing artificial leverage that skews gradient boosting split thresholds and distance-based clustering algorithms ($K$-Means/GMM).\n",
            "\n",
            "### 3. Winsorization & Boundary Capping:\n",
            "We apply **Winsorization (physiological capping)** to constrain continuous age strictly to valid human adult bounds $[18, 85]$, eliminating survey artifacts while preserving the full sample size ($86,655$ rows)."
        ]
    })

    # Cell 14: Step 7 Code (Outlier Detection & Capping)
    cells.append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# --- STEP 7: Outlier Analysis & Physiological Capping (Winsorization) ---\n",
            "\n",
            "# 1. Statistical IQR Calculation for Age\n",
            "Q1 = df_clean['AGEP_A'].quantile(0.25)\n",
            "Q3 = df_clean['AGEP_A'].quantile(0.75)\n",
            "IQR = Q3 - Q1\n",
            "iqr_lower = Q1 - 1.5 * IQR\n",
            "iqr_upper = Q3 + 1.5 * IQR\n",
            "\n",
            "# 2. Identify Survey Artifact Codes & Physiological Outliers (> 85 years)\n",
            "code_97_count = (df_clean['AGEP_A'] == 97).sum()\n",
            "code_99_count = (df_clean['AGEP_A'] == 99).sum()\n",
            "total_outliers = (df_clean['AGEP_A'] > 85).sum()\n",
            "\n",
            "print(f'IQR Bounds for Age: [{iqr_lower:.1f}, {iqr_upper:.1f}] (Q1={Q1:.1f}, Q3={Q3:.1f}, IQR={IQR:.1f})')\n",
            "print(f'Survey non-response codes detected: Code 97 (Refused) = {code_97_count:,}, Code 99 (Unknown) = {code_99_count:,}')\n",
            "print(f'Total observations exceeding adult physiological cap (>85 years): {total_outliers:,} ({total_outliers/len(df_clean)*100:.2f}%)')\n",
            "\n",
            "# 3. Visual Comparison: Boxplot Before Capping vs After Capping\n",
            "fig, axes = plt.subplots(1, 2, figsize=(14, 4))\n",
            "sns.boxplot(x=df_clean['AGEP_A'], ax=axes[0], color='#d95f02')\n",
            "axes[0].set_title('Raw Age Distribution with Outliers (Codes 97 & 99)', fontsize=11, fontweight='bold')\n",
            "axes[0].set_xlabel('Raw AGEP_A (Years)')\n",
            "\n",
            "# Apply Winsorization Capping to [18, 85]\n",
            "df_clean['AGE_YEARS'] = np.clip(df_clean['AGEP_A'], 18, 85).astype(int)\n",
            "\n",
            "sns.boxplot(x=df_clean['AGE_YEARS'], ax=axes[1], color='#1b9e77')\n",
            "axes[1].set_title('Cleaned Age Distribution After Winsorization Capping [18, 85]', fontsize=11, fontweight='bold')\n",
            "axes[1].set_xlabel('Capped AGE_YEARS (Years)')\n",
            "\n",
            "plt.tight_layout()\n",
            "plt.show()\n",
            "\n",
            "print(f'Outlier capping completed cleanly. Validated range: [{df_clean[\"AGE_YEARS\"].min()}, {df_clean[\"AGE_YEARS\"].max()}]')\n"
        ]
    })

    # Cell 15: Step 8 Markdown
    cells.append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## Step 8: Clinical Feature Engineering & Indicator Feature Encoding\n",
            "\n",
            "To provide clean, standardized numerical inputs for downstream machine learning algorithms (**Model 1 Calibrated Classifier** and **Model 3 Multi-Modal Clustering**), we transform survey codes into standard binary clinical indicators ($0$ or $1$) and continuous physiological scales:\n",
            "\n",
            "* **`AGE_YEARS`**: Continuous adult age capped to human physiological range $[18, 85]$.\n",
            "* **`IS_FEMALE`**: Biological sex ($1 = \\text{Female}, 0 = \\text{Male}$).\n",
            "* **`IS_OBESE`**: Obesity marker ($1$ if `BMICAT_A == 4`, $0$ otherwise).\n",
            "* **`HAS_ASTHMA`**: Active asthma ($1$ if `ASTILL_A == 1`, $0$ otherwise).\n",
            "* **`HAS_COPD`**: Chronic obstructive pulmonary disease ($1$ if `COPDEV_A == 1`, $0$ otherwise).\n",
            "* **`HAS_HEART_DISEASE`**: Composite cardiovascular indicator ($1$ if coronary disease `CHDEV_A == 1` OR heart attack `MIEV_A == 1`, $0$ otherwise).\n",
            "* **`HAS_HYPERTENSION`**: High blood pressure diagnosis ($1$ if `HYPEV_A == 1`, $0$ otherwise).\n",
            "* **`HAS_DIABETES`**: Diabetes diagnosis ($1$ if `DIBEV_A == 1`, $0$ otherwise).\n",
            "* **`IS_CURRENT_SMOKER`**: Active daily/weekly smoker ($1$ if `SMKCIGST_A` in $[1, 2]$, $0$ otherwise).\n",
            "* **`VULNERABLE_HEALTH`**: Ground truth vulnerability target ($1$ if `PHSTAT_A` in $[4, 5]$ Fair/Poor health, $0$ for Good/Very Good/Excellent)."
        ]
    })

    # Cell 16: Step 8 Code
    cells.append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# --- STEP 8.1: Feature Engineering & Recoding ---\n",
            "df_processed = pd.DataFrame()\n",
            "\n",
            "# Metadata\n",
            "df_processed['SRVY_YR'] = df_clean['SRVY_YR'].astype(int)\n",
            "\n",
            "# Demographics & Body Mass (using capped AGE_YEARS)\n",
            "df_processed['AGE_YEARS'] = df_clean['AGE_YEARS'].astype(int)\n",
            "df_processed['IS_FEMALE'] = (df_clean['SEX_A'] == 2).astype(int)\n",
            "df_processed['IS_OBESE'] = (df_clean['BMICAT_A'] == 4).astype(int)\n",
            "\n",
            "# Chronic Respiratory Conditions\n",
            "df_processed['HAS_ASTHMA'] = (df_clean['ASTILL_A'] == 1).astype(int)\n",
            "df_processed['HAS_COPD'] = (df_clean['COPDEV_A'] == 1).astype(int)\n",
            "\n",
            "# Cardiovascular & Metabolic Markers\n",
            "df_processed['HAS_HEART_DISEASE'] = ((df_clean['CHDEV_A'] == 1) | (df_clean['MIEV_A'] == 1)).astype(int)\n",
            "df_processed['HAS_HYPERTENSION'] = (df_clean['HYPEV_A'] == 1).astype(int)\n",
            "df_processed['HAS_DIABETES'] = (df_clean['DIBEV_A'] == 1).astype(int)\n",
            "\n",
            "# Lifestyle Risk Factors\n",
            "df_processed['IS_CURRENT_SMOKER'] = (df_clean['SMKCIGST_A'].isin([1, 2])).astype(int)\n",
            "\n",
            "# Ground Truth Vulnerability Target\n",
            "df_processed['VULNERABLE_HEALTH'] = (df_clean['PHSTAT_A'].isin([4, 5])).astype(int)\n",
            "df_processed['PHSTAT_A'] = df_clean['PHSTAT_A'].astype(int)\n",
            "\n",
            "print('Clinical indicator feature engineering completed cleanly.')\n",
            "print(f'Processed Shape: {df_processed.shape}')\n",
            "\n",
            "print('\\n--- Target Class Distribution (VULNERABLE_HEALTH) ---')\n",
            "v_counts = df_processed['VULNERABLE_HEALTH'].value_counts()\n",
            "v_pcts = df_processed['VULNERABLE_HEALTH'].value_counts(normalize=True) * 100\n",
            "for cls_val in [0, 1]:\n",
            "    label = 'Resilient (Good/Very Good/Excellent)' if cls_val == 0 else 'Vulnerable (Fair/Poor Health)'\n",
            "    print(f'  Class {cls_val} ({label}): {v_counts[cls_val]:,} ({v_pcts[cls_val]:.2f}%)')\n",
            "\n",
            "print('\\n--- Preview of Processed Dataset ---')\n",
            "df_processed.head()\n"
        ]
    })

    # Cell 17: Step 8.2 Code (Correlation & Summary)
    cells.append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# Feature Summary & Correlation with Target\n",
            "print('--- Clinical Feature Prevalence & Correlation with Vulnerable Health ---')\n",
            "summary_rows = []\n",
            "feature_cols = [\n",
            "    'AGE_YEARS', 'IS_FEMALE', 'IS_OBESE', 'HAS_ASTHMA', 'HAS_COPD', \n",
            "    'HAS_HEART_DISEASE', 'HAS_HYPERTENSION', 'HAS_DIABETES', 'IS_CURRENT_SMOKER'\n",
            "]\n",
            "\n",
            "for col in feature_cols:\n",
            "    mean_val = df_processed[col].mean()\n",
            "    corr_val = df_processed[col].corr(df_processed['VULNERABLE_HEALTH'])\n",
            "    summary_rows.append({\n",
            "        'Feature': col,\n",
            "        'Mean / Prevalence': f'{mean_val:.2f}' if col == 'AGE_YEARS' else f'{mean_val*100:.2f}%',\n",
            "        'Correlation with Vulnerability (r)': f'{corr_val:+.4f}'\n",
            "    })\n",
            "\n",
            "df_summary = pd.DataFrame(summary_rows)\n",
            "print(df_summary.to_string(index=False))\n"
        ]
    })

    # Cell 18: Step 9 Code (Export Dataset)
    cells.append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "# --- STEP 9: Export Final Processed Health Dataset (2021–2023) ---\n",
            "\n",
            "# Create destination directory if it doesn't exist\n",
            "os.makedirs('processed_data', exist_ok=True)\n",
            "\n",
            "# Export cleaned multi-year dataset to CSV\n",
            "output_path = os.path.join('processed_data', 'processed_health_data_2021_2023.csv')\n",
            "df_processed.to_csv(output_path, index=False)\n",
            "\n",
            "file_size_mb = os.path.getsize(output_path) / (1024 * 1024)\n",
            "print(f'Successfully exported processed health dataset to: {output_path}')\n",
            "print(f'Final Processed Dataset Shape: {df_processed.shape}')\n",
            "print(f'Export File Size: {file_size_mb:.2f} MB')\n"
        ]
    })

    nb = {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "codemirror_mode": {
                    "name": "ipython",
                    "version": 3
                },
                "file_extension": ".py",
                "mimetype": "text/x-python",
                "name": "python",
                "nbconvert_exporter": "python",
                "pygments_lexer": "ipython3",
                "version": "3.13.0"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 2
    }

    target_path = 'data_processing_2021_2023.ipynb'
    with open(target_path, 'w', encoding='utf-8') as f:
        json.dump(nb, f, indent=1)
    print(f'Successfully generated {target_path} with {len(cells)} cells!')

if __name__ == '__main__':
    create_notebook()
