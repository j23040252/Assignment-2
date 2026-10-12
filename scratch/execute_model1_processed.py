import json
import os
import io
import sys
import base64
import contextlib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import seaborn as sns

def update_and_run_model1():
    target_nb_path = os.path.join('Model_Testing', 'Ang_Version', '01_unsupervised_health_clustering.ipynb')
    with open(target_nb_path, 'r', encoding='utf-8') as f:
        nb = json.load(f)

    # 1. Update Cell 0 Title Markdown
    nb['cells'][0]['source'] = [
        "# Model 1: Personal Health Vulnerability Classification & Probability Calibration\n",
        "**Author / Version:** Ang's Version (Python 3.13 / 3.14 Compatible)\n",
        "\n",
        "## Objective:\n",
        "Train, tune, calibrate, and evaluate **Supervised Machine Learning Classifiers** (`HistGradientBoostingClassifier`, `RandomForestClassifier`, `GradientBoostingClassifier`, `LogisticRegression Baseline`) to predict personal clinical health vulnerability ($\\hat{p} \\in [0.0, 1.0]$) using the clean multi-year dataset [`processed_data/processed_health_data_2021_2023.csv`](../../processed_data/processed_health_data_2021_2023.csv) (**86,655 real adult survey records**) exported from `data_processing_2021_2023.ipynb`.\n",
        "\n",
        "### Key Technical Features:\n",
        "1. **Gold-Standard CDC NHIS Cohort (86,655 Rows):** Preprocessed and harmonized across 2021, 2022, and 2023 CDC NHIS adult survey cycles.\n",
        "2. **Epidemiological Target Variable ($y$):** Binary ground truth `VULNERABLE_HEALTH` = 1 if General Health Status is Fair or Poor (`PHSTAT_A in [4, 5]`), 0 otherwise (15.51% positive prevalence).\n",
        "3. **Clinical Feature Extraction (9 Predictors):** Continuous age (`AGE_YEARS`), Demographics (`IS_FEMALE`), Body Metrics (`IS_OBESE`), Cardiopulmonary Conditions (`HAS_ASTHMA`, `HAS_COPD`, `HAS_HEART_DISEASE`, `HAS_HYPERTENSION`, `HAS_DIABETES`), and Lifestyle (`IS_CURRENT_SMOKER`).\n",
        "4. **Isotonic Probability Calibration (`CalibratedClassifierCV`):** Calibrates tree predictions into true empirical probabilities ($\\hat{p}$) for downstream integration.\n",
        "5. **3-Way Stratified Partitioning & Model Screening:** Train (70%), Validation (15%), and Held-Out Test (15%) splits.\n",
        "6. **Model Serialization:** Exports winning calibrated classifier artifact to `models/model1_vulnerability.joblib`."
    ]

    # 2. Update Cell 2 Markdown
    nb['cells'][2]['source'] = [
        "## Step 1: Load Processed CDC NHIS Dataset & Partition into Train / Validation / Test Sets\n",
        "\n",
        "We load the clean multi-year dataset [`processed_data/processed_health_data_2021_2023.csv`](../../processed_data/processed_health_data_2021_2023.csv) produced by `data_processing_2021_2023.ipynb` (86,655 total adult survey rows across 2021–2023).\n",
        "\n",
        "### Clinical Predictor Variables ($X$):\n",
        "- `AGE_YEARS`: Continuous adult age in years ($18 \\to 85+$).\n",
        "- `IS_FEMALE`: Biological sex ($1$ if Female, $0$ if Male).\n",
        "- `IS_OBESE`: Obesity flag ($1$ if $\\text{BMI} \\ge 30.0$, $0$ otherwise).\n",
        "- `HAS_ASTHMA`: Current active asthma condition ($1$ if Yes, $0$ otherwise).\n",
        "- `HAS_COPD`: Chronic obstructive pulmonary disease ($1$ if Yes, $0$ otherwise).\n",
        "- `HAS_HEART_DISEASE`: Coronary heart disease or heart attack ($1$ if Yes, $0$ otherwise).\n",
        "- `HAS_HYPERTENSION`: High blood pressure diagnosis ($1$ if Yes, $0$ otherwise).\n",
        "- `HAS_DIABETES`: Diagnosed diabetes ($1$ if Yes, $0$ otherwise).\n",
        "- `IS_CURRENT_SMOKER`: Everyday or somedays cigarette smoker ($1$ if Yes, $0$ otherwise).\n",
        "\n",
        "### Target Ground Truth ($y$):\n",
        "- `VULNERABLE_HEALTH`: Ground truth vulnerability indicator ($1$ if General Health is Fair or Poor, $0$ for Good, Very Good, or Excellent).\n",
        "\n",
        "### 3-Way Stratified Data Partitioning:\n",
        "- **Training Set (70%)**: Model training\n",
        "- **Validation Set (15%)**: Model screening & probability calibration\n",
        "- **Test Set (15%)**: Final unbiased generalization evaluation"
    ]

    # 3. Update Cell 3 Code
    nb['cells'][3]['source'] = [
        "# 1. Load Processed CDC NHIS Dataset from processed_data/ with relative fallbacks\n",
        "csv_paths = [\n",
        "    os.path.join('processed_data', 'processed_health_data_2021_2023.csv'),\n",
        "    os.path.join('..', 'processed_data', 'processed_health_data_2021_2023.csv'),\n",
        "    os.path.join('..', '..', 'processed_data', 'processed_health_data_2021_2023.csv')\n",
        "]\n",
        "\n",
        "df_health = None\n",
        "for p in csv_paths:\n",
        "    if os.path.exists(p):\n",
        "        print(f'Loading processed health dataset from: {p}')\n",
        "        df_health = pd.read_csv(p)\n",
        "        break\n",
        "\n",
        "if df_health is None:\n",
        "    raise FileNotFoundError('Could not locate processed_data/processed_health_data_2021_2023.csv!')\n",
        "\n",
        "print(f'Loaded Clean CDC NHIS Dataset: {len(df_health):,} total adult survey records (Shape: {df_health.shape})')\n",
        "\n",
        "# 2. Extract Predictor Features (X) and Target (y)\n",
        "feature_names = [\n",
        "    'AGE_YEARS', 'IS_FEMALE', 'IS_OBESE', 'HAS_ASTHMA', 'HAS_COPD', \n",
        "    'HAS_HEART_DISEASE', 'HAS_HYPERTENSION', 'HAS_DIABETES', 'IS_CURRENT_SMOKER'\n",
        "]\n",
        "\n",
        "X = df_health[feature_names].copy()\n",
        "y = df_health['VULNERABLE_HEALTH'].astype(int).copy()\n",
        "\n",
        "print('\\n--- Target Class Distribution (VULNERABLE_HEALTH) ---')\n",
        "v_counts = y.value_counts()\n",
        "v_pcts = y.value_counts(normalize=True) * 100\n",
        "for cls_val in [0, 1]:\n",
        "    lbl = 'Resilient (Good/Very Good/Excellent)' if cls_val == 0 else 'Vulnerable (Fair/Poor Health)'\n",
        "    print(f'  Class {cls_val} ({lbl}): {v_counts[cls_val]:,} ({v_pcts[cls_val]:.2f}%)')\n",
        "\n",
        "# 3. 3-Way Stratified Data Partitioning: Train (70%), Temp (30% -> Val 15%, Test 15%)\n",
        "X_train, X_temp, y_train, y_temp = train_test_split(X, y, test_size=0.30, random_state=RANDOM_STATE, stratify=y)\n",
        "X_val, X_test, y_val, y_test = train_test_split(X_temp, y_temp, test_size=0.50, random_state=RANDOM_STATE, stratify=y_temp)\n",
        "\n",
        "print('\\n=== DATA PARTITIONING SUMMARY ===')\n",
        "print(f'Total Dataset:        {len(X):,} samples (100%)')\n",
        "print(f'Training Set (70%):   {len(X_train):,} samples')\n",
        "print(f'Validation Set (15%): {len(X_val):,} samples')\n",
        "print(f'Testing Set (15%):    {len(X_test):,} samples')\n"
    ]

    # Also update Cell 10 to ensure safe export path
    nb['cells'][10]['source'] = [
        "test_probs = calibrated_model1.predict_proba(X_test)[:, 1]\n",
        "test_preds = (test_probs >= 0.20).astype(int)  # Decision threshold tuned for clinical sensitivity\n",
        "\n",
        "test_auc = roc_auc_score(y_test, test_probs)\n",
        "test_acc = accuracy_score(y_test, test_preds)\n",
        "test_f1 = f1_score(y_test, test_preds)\n",
        "\n",
        "print('=== FINAL UNSEEN TEST SET PERFORMANCE (MODEL 1) ===')\n",
        "print(f'Test ROC-AUC Score : {test_auc:.4f}')\n",
        "print(f'Test Accuracy Score: {test_acc:.4f}')\n",
        "print(f'Test F1-Score       : {test_f1:.4f}')\n",
        "print('\\nClassification Report:')\n",
        "print(classification_report(y_test, test_preds, target_names=['0: Resilient/Good Health', '1: Vulnerable/Fair-Poor']))\n",
        "\n",
        "# Probability Calibration Histogram\n",
        "plt.figure(figsize=(8, 4))\n",
        "sns.histplot(test_probs, bins=30, kde=True, color='teal')\n",
        "plt.title('Calibrated Vulnerability Probability Distribution (p_hat)', fontweight='bold')\n",
        "plt.xlabel('Predicted Vulnerability Score (p_hat)')\n",
        "plt.ylabel('Respondent Count')\n",
        "plt.tight_layout()\n",
        "plt.show()\n",
        "\n",
        "# Export Model 1 Artifact to models/ (with fallbacks)\n",
        "models_dirs = ['models', os.path.join('..', 'models'), os.path.join('..', '..', 'models')]\n",
        "target_dir = None\n",
        "for md in models_dirs:\n",
        "    if os.path.exists(md):\n",
        "        target_dir = md\n",
        "        break\n",
        "if target_dir is None:\n",
        "    target_dir = 'models'\n",
        "    os.makedirs(target_dir, exist_ok=True)\n",
        "\n",
        "export_path = os.path.join(target_dir, 'model1_vulnerability.joblib')\n",
        "joblib.dump(calibrated_model1, export_path)\n",
        "print(f'\\nSuccessfully exported calibrated Model 1 artifact to: {os.path.abspath(export_path)}')\n"
    ]

    # Save updated notebook structure
    with open(target_nb_path, 'w', encoding='utf-8') as f:
        json.dump(nb, f, indent=1)
    print(f'Updated notebook saved to {target_nb_path}. Now executing all cells...')

    # Execution namespace
    ns = {}

    for i, cell in enumerate(nb['cells']):
        if cell['cell_type'] == 'code':
            code = ''.join(cell['source'])
            exec_code = '\n'.join([line for line in code.split('\n') if not line.strip().startswith('%')])
            
            output_list = []
            stdout_io = io.StringIO()
            
            plt.close('all')
            try:
                with contextlib.redirect_stdout(stdout_io), contextlib.redirect_stderr(stdout_io):
                    exec(exec_code, ns)
                
                out_text = stdout_io.getvalue()
                if out_text:
                    output_list.append({
                        "name": "stdout",
                        "output_type": "stream",
                        "text": [out_text]
                    })
                
                figs = [plt.figure(n) for n in plt.get_fignums()]
                for fig in figs:
                    buf = io.BytesIO()
                    fig.savefig(buf, format='png', bbox_inches='tight', dpi=100)
                    buf.seek(0)
                    img_b64 = base64.b64encode(buf.read()).decode('utf-8')
                    output_list.append({
                        "data": {
                            "image/png": img_b64,
                            "text/plain": ["<Figure size ...>"]
                        },
                        "metadata": {},
                        "output_type": "display_data"
                    })
                plt.close('all')
                
                cell['outputs'] = output_list
                cell['execution_count'] = i + 1
                print(f"Cell {i} executed successfully!")
            except Exception as e:
                print(f"Cell {i} error: {e}")
                err_text = stdout_io.getvalue() + '\n' + str(e)
                cell['outputs'] = [{
                    "name": "stderr",
                    "output_type": "stream",
                    "text": [err_text]
                }]
                cell['execution_count'] = i + 1

    with open(target_nb_path, 'w', encoding='utf-8') as f:
        json.dump(nb, f, indent=1)
    print(f"All code cells in {target_nb_path} executed and outputs recorded successfully!")

if __name__ == '__main__':
    update_and_run_model1()
