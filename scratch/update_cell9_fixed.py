import json

nb_path = 'AQI_2021_2023.ipynb'
with open(nb_path, encoding='utf-8') as f:
    nb = json.load(f)

# Update Cell 9 Markdown to accurately reference Dataset/2021_2023_DAILY_AQI.csv
nb['cells'][9]['source'] = [
    "## Step 5: Composite EPA Daily AQI Calculation & Ground-Truth Derivation\n",
    "\n",
    "### Why is this Formula Calculation Necessary? (为什么必须在此进行公式计算？)\n",
    "\n",
    "In this step, we derive the **Composite EPA Daily AQI ($0 \\to 500$)**, which serves as the **Ground-Truth Target Label ($Y$)** for our downstream environmental regressor (Model 2). The mathematical derivation is essential for four core reasons:\n",
    "\n",
    "#### 1. Generating Ground Truth for Supervised Machine Learning (为监督学习生成“标准答案”)\n",
    "Supervised regression requires an answer key:\n",
    "- **Predictor Features ($X$):** Ambient pollutant concentrations, seasonal indicators (`MONTH`, `DAY_OF_YEAR`), and state topography.\n",
    "- **Target Label ($Y$):** `DAILY_AQI`.\n",
    "\n",
    "Without deriving this standardized composite score, Model 2 would have no supervisory target to train on. Model 2 subsequently learns the complex mapping from $(X \\to Y)$ without needing the formula during deployment.\n",
    "\n",
    "#### 2. Resolving the Physical Unit Disparity Problem (解决不同物理量纲无法直接计算的问题)\n",
    "Criteria pollutants are monitored in completely incompatible physical units:\n",
    "- **Ground-Level Ozone ($O_3$):** Measured in **parts per million ($\\text{ppm}$)** (e.g., $0.065\\text{ ppm}$).\n",
    "- **Particulate Matter ($\\text{PM}_{2.5}$ & $\\text{PM}_{10}$):** Measured in **micrograms per cubic meter ($\\mu\\text{g/m}^3$)** (e.g., $35.4\\,\\mu\\text{g/m}^3$).\n",
    "\n",
    "Because one cannot add or average $\\text{ppm}$ with $\\mu\\text{g/m}^3$, the EPA converts each pollutant into a dimensionless, normalized health risk sub-index ($0 \\to 500$) using piecewise linear interpolation:\n",
    "$$I_p = \\frac{I_{Hi} - I_{Lo}}{BP_{Hi} - BP_{Lo}} (C_p - BP_{Lo}) + I_{Lo}$$\n",
    "Where $C_p$ is pollutant concentration, $[BP_{Lo}, BP_{Hi}]$ is the concentration bracket, and $[I_{Lo}, I_{Hi}]$ is the corresponding AQI index bracket.\n",
    "\n",
    "#### 3. Overcoming Raw Sensor Data Incompleteness & Calibration Anomalies (规避原始数据的缺失与异常值)\n",
    "Monitor records in `Dataset/2021_2023_DAILY_AQI.csv` contain over **217,887 missing AQI values** (1-hour PM2.5 samples where EPA does not report a daily sub-index) and localized sensor blowout spikes (AQI values up to $8,368$). By applying the official EPA piecewise equations to our cleaned, $3.0 \\times \\text{IQR}$-capped daily peak state concentrations, we guarantee a **100% complete, non-null, calibrated target** ($0 \\le \\text{AQI} \\le 500$) for every state and date.\n",
    "\n",
    "#### 4. The EPA \"Governing Pollutant\" Rule (`np.maximum.reduce`) (遵循 EPA 官方“最大危害决定制”)\n",
    "Under human toxicological principles, if Ozone is clean ($\\text{AQI} = 30$) but wildfire smoke drives $\\text{PM}_{2.5}$ to dangerous levels ($\\text{AQI} = 180$), the air is **NOT** the average ($105$). Breathing smoke damages pulmonary alveoli regardless of ozone levels. The EPA mandates that the composite Daily AQI is strictly governed by the **single worst pollutant**:\n",
    "$$\\text{DAILY\\_AQI} = \\max(\\text{AQI}_{O_3}, \\text{AQI}_{\\text{PM}_{2.5}}, \\text{AQI}_{\\text{PM}_{10}})$$\n",
    "\n",
    "#### 5. Clinical Health Alerts (`HIGH_AQI_ALERT`) (临床健康警戒线)\n",
    "Finally, we assign the official 6-tier EPA categories (`Good`, `Moderate`, `Unhealthy for Sensitive Groups`, `Unhealthy`, `Very Unhealthy`, `Hazardous`) and set a clinical triage trigger:\n",
    "$$\\text{HIGH\\_AQI\\_ALERT} = \\mathbb{I}(\\text{DAILY\\_AQI} > 100)$$"
]

with open(nb_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)

print('Updated Cell 9 Markdown to explicitly reference Dataset/2021_2023_DAILY_AQI.csv!')
