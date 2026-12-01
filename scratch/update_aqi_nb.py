{
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Personal Health Advisory System — EPA Criteria Air Pollutants & Daily AQI Processing (2021–2023)\n",
    "\n",
    "This notebook processes the multi-year EPA Ambient Criteria Air Quality dataset (`2021_2023_AQI.csv`) for the four target states (**California, Illinois, New York, Texas**) across **2021–2023**.\n",
    "\n",
    "### Target Criteria Pollutants & Features Extracted:\n",
    "- **Ground-Level Ozone ($O_3$):** State Daily Mean & Peak Concentrations ($\\text{ppm}$) & Sub-Index.\n",
    "- **Fine Particulate Matter ($\\text{PM}_{2.5}$):** State Daily Mean & Peak Concentrations ($\\mu\\text{g/m}^3$) & Sub-Index.\n",
    "- **Coarse Particulate Matter ($\\text{PM}_{10}$):** State Daily Mean & Peak Concentrations ($\\mu\\text{g/m}^3$) & Sub-Index.\n",
    "- **Composite Daily AQI:** Official EPA maximum daily sub-index across criteria pollutants.\n",
    "\n",
    "### Notebook Workflow Pipeline:\n",
    "1. **Step 1:** Environment Setup & Library Imports\n",
    "2. **Step 2:** Data Loading & Initial Quality Inspection\n",
    "3. **Step 3:** Data Cleaning, Outlier Capping & Sensor Baseline Calibration\n",
    "4. **Step 4:** State Daily Mean & Peak Feature Aggregation & Pivoting\n",
    "5. **Step 5:** EPA AQI Health Risk Categorization & Advisory Alerts\n",
    "6. **Step 6:** Visualizations (Daily AQI Trends & Criteria Pollutant Profiles)\n",
    "7. **Step 7:** Export Processed Daily AQI Dataset"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## Step 1: Environment Setup & Library Imports\n",
    "\n",
    "We initialize the Python data science stack (`pandas`, `numpy`, `matplotlib`, `seaborn`) and configure display settings for scientific reporting."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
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
    "\n",
    "warnings.filterwarnings('ignore')\n",
    "\n",
    "print('Python Version:', sys.version)\n",
    "print('Pandas Version:', pd.__version__)"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## Step 2: Data Loading & Initial Quality Inspection\n",
    "\n",
    "We load the target filtered EPA daily criteria air quality dataset (`2021_2023_AQI.csv`) containing records across California, Illinois, New York, and Texas."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "CSV_PATH = os.path.join('Dataset', '2021_2023_AQI.csv')\n",
    "\n",
    "print(f'Loading dataset from: {CSV_PATH}')\n",
    "df_raw = pd.read_csv(CSV_PATH)\n",
    "\n",
    "print(f'Raw Dataset Shape: {df_raw.shape[0]:,} rows, {df_raw.shape[1]} columns')\n",
    "print('\\n--- Essential Columns Present ---')\n",
    "print(list(df_raw.columns))\n",
    "\n",
    "print('\\n--- Records per Target State ---')\n",
    "print(df_raw['State Name'].value_counts())\n",
    "\n",
    "print('\\n--- Criteria Pollutants Covered ---')\n",
    "print(df_raw['Parameter Name'].value_counts())\n",
    "\n",
    "df_raw.head()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## Step 3: Data Cleaning, Outlier Capping & Baseline Calibration\n",
    "\n",
    "We perform systematic data cleaning on raw monitor records:\n",
    "1. **Duplicate Removal:** Drop repeated monitoring station records.\n",
    "2. **Column Standardisation:** Rename variables to clean UPPERCASE identifiers (`STATE`, `DATE`, `POLLUTANT`, `CONCENTRATION`, `MAX_VALUE`, `RAW_AQI`).\n",
    "3. **Sensor Baseline Clipping:** Clip negative sensor dip values ($< 0$) to $0.0$.\n",
    "4. **AQI Scale Capping:** Cap raw AQI sub-index values to standard EPA bounds $[0, 500]$.\n",
    "5. **Outlier Capping ($3.0 \\times \\text{IQR}$):** Cap extreme concentration spikes per pollutant to prevent sensor glitch distortion while preserving seasonal signals."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# 1. Drop duplicate monitor records\n",
    "n_dups = df_raw.duplicated().sum()\n",
    "print(f'Exact duplicate rows found: {n_dups:,}')\n",
    "df_clean = df_raw.drop_duplicates().reset_index(drop=True) if n_dups > 0 else df_raw.copy()\n",
    "\n",
    "# 2. Rename & standardize columns\n",
    "df_clean.rename(columns={\n",
    "    'State Name': 'STATE',\n",
    "    'County Name': 'COUNTY',\n",
    "    'Date Local': 'DATE',\n",
    "    'Parameter Name': 'POLLUTANT',\n",
    "    'Arithmetic Mean': 'CONCENTRATION',\n",
    "    '1st Max Value': 'MAX_VALUE',\n",
    "    'AQI': 'RAW_AQI',\n",
    "    'Units of Measure': 'UNIT'\n",
    "}, inplace=True)\n",
    "\n",
    "df_clean['DATE'] = pd.to_datetime(df_clean['DATE'], errors='coerce')\n",
    "\n",
    "# 3. Clip negative baseline sensor dips & cap AQI scale to standard EPA [0, 500]\n",
    "df_clean['CONCENTRATION'] = df_clean['CONCENTRATION'].clip(lower=0.0)\n",
    "df_clean['MAX_VALUE'] = df_clean['MAX_VALUE'].clip(lower=0.0)\n",
    "df_clean['RAW_AQI'] = df_clean['RAW_AQI'].clip(lower=0.0, upper=500.0)\n",
    "\n",
    "# Standardize pollutant names\n",
    "POLLUTANT_MAP = {\n",
    "    'Ozone': 'Ozone',\n",
    "    'PM2.5 - Local Conditions': 'PM25',\n",
    "    'PM10 Total 0-10um STP': 'PM10'\n",
    "}\n",
    "df_clean['POLLUTANT'] = df_clean['POLLUTANT'].map(POLLUTANT_MAP).fillna(df_clean['POLLUTANT'])\n",
    "\n",
    "# 4. Outlier Capping (3.0 * IQR per pollutant)\n",
    "df_clean['CONCENTRATION_CLEAN'] = df_clean['CONCENTRATION'].copy()\n",
    "df_clean['MAX_VALUE_CLEAN'] = df_clean['MAX_VALUE'].copy()\n",
    "for p in df_clean['POLLUTANT'].unique():\n",
    "    mask = df_clean['POLLUTANT'] == p\n",
    "    vals = df_clean.loc[mask, 'CONCENTRATION']\n",
    "    q1, q3 = vals.quantile(0.25), vals.quantile(0.75)\n",
    "    iqr = q3 - q1\n",
    "    upper = q3 + 3.0 * iqr\n",
    "    df_clean.loc[mask, 'CONCENTRATION_CLEAN'] = vals.clip(lower=0.0, upper=upper)\n",
    "    \n",
    "    max_vals = df_clean.loc[mask, 'MAX_VALUE']\n",
    "    mq1, mq3 = max_vals.quantile(0.25), max_vals.quantile(0.75)\n",
    "    miqr = mq3 - mq1\n",
    "    mupper = mq3 + 3.0 * miqr\n",
    "    df_clean.loc[mask, 'MAX_VALUE_CLEAN'] = max_vals.clip(lower=0.0, upper=mupper)\n",
    "\n",
    "print(f'Cleaned Dataset Shape: {df_clean.shape[0]:,} rows')\n",
    "df_clean.head()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## Step 4: State Daily Mean & Peak Feature Aggregation & Pivoting\n",
    "\n",
    "We aggregate monitor measurements by state and date to extract both **Daily Mean Concentrations** AND **Daily Peak Concentrations** (`OZONE_MAX_PPM`, `PM25_MAX_UGM3`, `PM10_MAX_UGM3`). Peak concentrations eliminate the information gap when predicting peak EPA daily AQI scores.\n",
    "\n",
    "We pivot into structured feature columns:\n",
    "- `OZONE_CONC_PPM` (Mean Ozone) & `OZONE_MAX_PPM` (Peak Ozone)\n",
    "- `PM25_CONC_UGM3` (Mean PM2.5) & `PM25_MAX_UGM3` (Peak PM2.5)\n",
    "- `PM10_CONC_UGM3` (Mean PM10) & `PM10_MAX_UGM3` (Peak PM10)\n",
    "- `DAILY_AQI` (Composite Daily Maximum AQI)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Aggregate concentration mean, peak max, and AQI per State, Date, Pollutant\n",
    "df_daily = df_clean.groupby(['STATE', 'DATE', 'POLLUTANT']).agg({\n",
    "    'CONCENTRATION_CLEAN': 'mean',\n",
    "    'MAX_VALUE_CLEAN': 'max',\n",
    "    'RAW_AQI': 'max'\n",
    "}).reset_index()\n",
    "\n",
    "# Pivot Pollutant Mean Concentrations\n",
    "df_piv_mean = df_daily.pivot(index=['STATE', 'DATE'], columns='POLLUTANT', values='CONCENTRATION_CLEAN').reset_index()\n",
    "df_piv_mean.columns.name = None\n",
    "df_piv_mean.rename(columns={\n",
    "    'Ozone': 'OZONE_CONC_PPM',\n",
    "    'PM25': 'PM25_CONC_UGM3',\n",
    "    'PM10': 'PM10_CONC_UGM3'\n",
    "}, inplace=True)\n",
    "\n",
    "# Pivot Pollutant Peak Max Concentrations\n",
    "df_piv_max = df_daily.pivot(index=['STATE', 'DATE'], columns='POLLUTANT', values='MAX_VALUE_CLEAN').reset_index()\n",
    "df_piv_max.columns.name = None\n",
    "df_piv_max.rename(columns={\n",
    "    'Ozone': 'OZONE_MAX_PPM',\n",
    "    'PM25': 'PM25_MAX_UGM3',\n",
    "    'PM10': 'PM10_MAX_UGM3'\n",
    "}, inplace=True)\n",
    "\n",
    "# Pivot Pollutant AQI Sub-Indices & Calculate Composite Daily AQI\n",
    "df_piv_aqi = df_daily.pivot(index=['STATE', 'DATE'], columns='POLLUTANT', values='RAW_AQI').reset_index()\n",
    "df_piv_aqi.columns.name = None\n",
    "df_piv_aqi['DAILY_AQI'] = df_piv_aqi[['Ozone', 'PM25', 'PM10']].max(axis=1)\n",
    "\n",
    "# Merge Pivoted Features\n",
    "df_final_aqi = pd.merge(df_piv_mean, df_piv_max, on=['STATE', 'DATE'], how='left')\n",
    "df_final_aqi = pd.merge(df_final_aqi, df_piv_aqi[['STATE', 'DATE', 'DAILY_AQI']], on=['STATE', 'DATE'], how='left')\n",
    "df_final_aqi = df_final_aqi.sort_values(['STATE', 'DATE']).reset_index(drop=True)\n",
    "\n",
    "# Forward fill and backward fill missing monitor days per state\n",
    "num_cols = ['OZONE_CONC_PPM', 'PM25_CONC_UGM3', 'PM10_CONC_UGM3', 'OZONE_MAX_PPM', 'PM25_MAX_UGM3', 'PM10_MAX_UGM3', 'DAILY_AQI']\n",
    "for col in num_cols:\n",
    "    if col in df_final_aqi.columns:\n",
    "        df_final_aqi[col] = df_final_aqi.groupby('STATE')[col].ffill().bfill()\n",
    "\n",
    "print(f'Pivoted Daily State Dataset Shape: {df_final_aqi.shape[0]:,} rows, {df_final_aqi.shape[1]} columns')\n",
    "df_final_aqi.head()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## Step 5: EPA AQI Categorization & Health Risk Alerts\n",
    "\n",
    "We classify `DAILY_AQI` scores into official EPA Air Quality Index categories and generate binary risk alert indicators:\n",
    "- **Good ($0 - 50$):** Air quality is satisfactory; little to no risk.\n",
    "- **Moderate ($51 - 100$):** Air quality is acceptable; potential moderate risk for sensitive individuals.\n",
    "- **Unhealthy for Sensitive Groups ($101 - 150$):** Sensitive groups may experience health effects.\n",
    "- **Unhealthy ($151 - 200$):** Health warning; general public may experience health effects.\n",
    "- **Very Unhealthy ($201 - 300$):** Health alert; risk of serious health effects for everyone.\n",
    "- **Hazardous ($301+$):** Health warning of emergency conditions."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "def get_epa_category(val):\n",
    "    if val <= 50: return 'Good'\n",
    "    elif val <= 100: return 'Moderate'\n",
    "    elif val <= 150: return 'Unhealthy for Sensitive Groups'\n",
    "    elif val <= 200: return 'Unhealthy'\n",
    "    elif val <= 300: return 'Very Unhealthy'\n",
    "    else: return 'Hazardous'\n",
    "\n",
    "df_final_aqi['AQI_CATEGORY'] = df_final_aqi['DAILY_AQI'].apply(get_epa_category)\n",
    "df_final_aqi['HIGH_AQI_ALERT'] = (df_final_aqi['DAILY_AQI'] > 100).astype(int)\n",
    "\n",
    "print('=== Summary Statistics of Processed Daily AQI (2021–2023) ===')\n",
    "print(df_final_aqi[['DAILY_AQI', 'OZONE_CONC_PPM', 'OZONE_MAX_PPM', 'PM25_CONC_UGM3', 'PM25_MAX_UGM3', 'PM10_CONC_UGM3', 'PM10_MAX_UGM3']].describe())\n",
    "\n",
    "print('\\n--- AQI Category Distribution ---')\n",
    "print(df_final_aqi['AQI_CATEGORY'].value_counts())"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## Step 6: Visualizations — Air Quality Trends & Pollutant Profiles\n",
    "\n",
    "We visualize daily AQI trajectories and criteria pollutant concentrations across California, Illinois, New York, and Texas."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "sns.set_theme(style='whitegrid', palette='muted')\n",
    "fig, axes = plt.subplots(2, 2, figsize=(16, 10), sharex=True)\n",
    "\n",
    "# 1. Daily Composite AQI Trend\n",
    "sns.lineplot(data=df_final_aqi, x='DATE', y='DAILY_AQI', hue='STATE', ax=axes[0, 0])\n",
    "axes[0, 0].set_title('1. Daily EPA Air Quality Index (AQI) Trend (2021–2023)', fontweight='bold')\n",
    "axes[0, 0].set_ylabel('AQI Score')\n",
    "\n",
    "# 2. Ground-Level Ozone Concentration Trend\n",
    "sns.lineplot(data=df_final_aqi, x='DATE', y='OZONE_CONC_PPM', hue='STATE', ax=axes[0, 1])\n",
    "axes[0, 1].set_title('2. Ground-Level Ozone Concentration (ppm)', fontweight='bold')\n",
    "axes[0, 1].set_ylabel('Ozone (ppm)')\n",
    "\n",
    "# 3. PM2.5 Concentration Trend\n",
    "sns.lineplot(data=df_final_aqi, x='DATE', y='PM25_CONC_UGM3', hue='STATE', ax=axes[1, 0])\n",
    "axes[1, 0].set_title('3. Fine Particulate Matter (PM2.5 Concentration µg/m³)', fontweight='bold')\n",
    "axes[1, 0].set_ylabel('PM2.5 (µg/m³)')\n",
    "\n",
    "# 4. PM10 Concentration Trend\n",
    "sns.lineplot(data=df_final_aqi, x='DATE', y='PM10_CONC_UGM3', hue='STATE', ax=axes[1, 1])\n",
    "axes[1, 1].set_title('4. Coarse Particulate Matter (PM10 Concentration µg/m³)', fontweight='bold')\n",
    "axes[1, 1].set_ylabel('PM10 (µg/m³)')\n",
    "\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## Step 7: Export Processed Daily AQI Dataset\n",
    "\n",
    "We export the processed daily AQI dataset to `processed_data/processed_daily_aqi_2021_2023.csv` for integration into the downstream Health Advisory Risk Prediction Model."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "os.makedirs('processed_data', exist_ok=True)\n",
    "output_path = os.path.join('processed_data', 'processed_daily_aqi_2021_2023.csv')\n",
    "df_final_aqi.to_csv(output_path, index=False)\n",
    "\n",
    "print(f'Successfully exported processed AQI dataset to: {output_path}')\n",
    "print(f'Final Output Shape: {df_final_aqi.shape[0]:,} rows, {df_final_aqi.shape[1]} columns')\n",
    "print('\\nFinal Features Exported:')\n",
    "print(list(df_final_aqi.columns))"
   ]
  }
 ],
 "metadata": {
  "language_info": {
   "name": "python"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 2
}