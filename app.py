import os
import json
import joblib
import numpy as np
import pandas as pd
import gradio as gr

# ==============================================================================
# 1. Load Pre-Trained Model Artifacts
# ==============================================================================
MODELS_DIR = "models"
m1_path = os.path.join(MODELS_DIR, "model1_vulnerability.joblib")
m2_path = os.path.join(MODELS_DIR, "daily_aqi_regressor.joblib")
m3_path = os.path.join(MODELS_DIR, "multimodal_kmeans.joblib")
map_path = os.path.join(MODELS_DIR, "exposure_group_map.json")

# Fallback for nested directories
if not os.path.exists(m1_path):
    m1_path = os.path.join("..", "models", "model1_vulnerability.joblib")
    m2_path = os.path.join("..", "models", "daily_aqi_regressor.joblib")
    m3_path = os.path.join("..", "models", "multimodal_kmeans.joblib")
    map_path = os.path.join("..", "models", "exposure_group_map.json")

model1 = joblib.load(m1_path)
model2 = joblib.load(m2_path)
m3_pkg = joblib.load(m3_path)
scaler_m3 = m3_pkg['scaler']
kmeans_m3 = m3_pkg['kmeans']

with open(map_path, 'r', encoding='utf-8') as f:
    exposure_map = json.load(f)

# Convert string keys to ints if needed
exposure_map = {int(k): v for k, v in exposure_map.items()}

# ==============================================================================
# 2. Adebayo-Ojo et al. (2023) WHO Multi-Pollutant AQHI Calculation
# ==============================================================================
def calculate_who_aqhi(p_hat: float, pm25: float, no2: float, so2: float, o3: float) -> tuple:
    WHO_AQG = {'PM2.5': 5.0, 'NO2': 10.0, 'SO2': 20.0, 'O3': 60.0}
    ER_PER_UNIT = {'PM2.5': 0.109, 'NO2': 0.241, 'SO2': 0.396, 'O3': 0.871}
    weights = {'PM2.5': 1.0, 'NO2': 0.451, 'SO2': 0.275, 'O3': 0.125}
    
    concs = {'PM2.5': max(0.0, pm25), 'NO2': max(0.0, no2), 'SO2': max(0.0, so2), 'O3': max(0.0, o3)}
    single_indices = {}
    
    for p, c in concs.items():
        beta = 0.00065 if p == 'PM2.5' else (0.00072 if p == 'NO2' else (0.00059 if p == 'SO2' else 0.00043))
        current_er = (np.exp(beta * c) - 1.0) * 100.0
        er_at_aqg = (np.exp(beta * WHO_AQG[p]) - 1.0) * 100.0
        idx = 3.0 + (current_er - er_at_aqg) / ER_PER_UNIT[p]
        single_indices[p] = max(1.0, idx)

    tot_w = sum(weights.values())
    w_sum = sum(idx * weights[p] for p, idx in single_indices.items())
    cont_aqhi = w_sum / tot_w
    official_aqhi = min(10, max(1, int(np.round(cont_aqhi))))
    band = "Low risk" if official_aqhi <= 3 else ("Moderate risk" if official_aqhi <= 6 else "High risk")
    app_score = round(p_hat * 10.0 * (cont_aqhi / 3.0), 2)
    return band, official_aqhi, app_score

# ==============================================================================
# 3. Unified Inference Function
# ==============================================================================
def predict_health_advisory(age, is_female, is_obese, has_asthma, has_copd, has_heart_disease, 
                            has_hypertension, has_diabetes, is_smoker, 
                            pred_aqi, pm25_ug, no2_ug, so2_ug, o3_ug):
    
    # 1. Feature DataFrame for Model 1
    user_df = pd.DataFrame([{
        'AGE_YEARS': float(age),
        'IS_FEMALE': 1 if is_female else 0,
        'IS_OBESE': 1 if is_obese else 0,
        'HAS_ASTHMA': 1 if has_asthma else 0,
        'HAS_COPD': 1 if has_copd else 0,
        'HAS_HEART_DISEASE': 1 if has_heart_disease else 0,
        'HAS_HYPERTENSION': 1 if has_hypertension else 0,
        'HAS_DIABETES': 1 if has_diabetes else 0,
        'IS_CURRENT_SMOKER': 1 if is_smoker else 0
    }])
    
    # Model 1: Predict Vulnerability Probability
    p_hat = float(model1.predict_proba(user_df)[0, 1])
    
    # Model 3: Multi-Modal Exposure Clustering (Zero if/else)
    multimodal_in = pd.DataFrame(
        [[p_hat, float(pred_aqi), p_hat * float(pred_aqi)]],
        columns=m3_pkg['features']
    )
    scaled_in = scaler_m3.transform(multimodal_in)
    cluster_id = int(kmeans_m3.predict(scaled_in)[0])
    group_info = exposure_map[cluster_id]
    
    # Integration Layer: WHO 2021 Multi-Pollutant AQHI
    who_band, who_aqhi, app_score = calculate_who_aqhi(p_hat, pm25_ug, no2_ug, so2_ug, o3_ug)
    
    # Format Visual Output Card (Markdown)
    zone_color = {
        "Group 0: Green Zone (Low Dual-Risk)": "#2ECC71",
        "Group 1: Yellow Zone (Environmental Warning)": "#F1C40F",
        "Group 2: Orange Zone (Personal Sensitivity Advisory)": "#E67E22",
        "Group 3: Red Zone (Severe Dual-Risk Danger)": "#E74C3C"
    }.get(group_info['Zone_Name'], "#3498DB")
    
    output_html = f"""
    <div style="padding: 18px; border-radius: 12px; border: 2px solid {zone_color}; background-color: #FAFAFA;">
        <h2 style="color: {zone_color}; margin-top: 0;">🛡️ Assigned Zone: {group_info['Zone_Name']}</h2>
        <p style="font-size: 16px; line-height: 1.6;"><strong>Actionable Health Guidance:</strong><br>{group_info['Health_Suggestion']}</p>
        <hr style="border: 0.5px solid #DDD; margin: 15px 0;">
        <div style="display: flex; gap: 20px; flex-wrap: wrap;">
            <div style="flex: 1; min-width: 180px; background: #FFF; padding: 12px; border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">
                <div style="font-size: 13px; color: #777;">Model 1: Vulnerability (p̂)</div>
                <div style="font-size: 22px; font-weight: bold; color: #2C3E50;">{p_hat:.2%}</div>
            </div>
            <div style="flex: 1; min-width: 180px; background: #FFF; padding: 12px; border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">
                <div style="font-size: 13px; color: #777;">Model 2: Environmental AQI</div>
                <div style="font-size: 22px; font-weight: bold; color: #2C3E50;">{pred_aqi:.1f}</div>
            </div>
            <div style="flex: 1; min-width: 180px; background: #FFF; padding: 12px; border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">
                <div style="font-size: 13px; color: #777;">WHO AQHI Index</div>
                <div style="font-size: 22px; font-weight: bold; color: {zone_color};">{who_aqhi} ({who_band})</div>
            </div>
            <div style="flex: 1; min-width: 180px; background: #FFF; padding: 12px; border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">
                <div style="font-size: 13px; color: #777;">Personal App Risk Score</div>
                <div style="font-size: 22px; font-weight: bold; color: #8E44AD;">{app_score:.2f}</div>
            </div>
        </div>
    </div>
    """
    return output_html

# ==============================================================================
# 4. Gradio UI Interface Definition
# ==============================================================================
with gr.Blocks(title="Personal Health & Air Quality Advisory System") as demo:
    gr.Markdown("# 🌬️ Personal Health & Air Quality Advisory System")
    gr.Markdown("An integrated multi-modal AI system combining **Model 1 (Vulnerability Classifier)**, **Model 2 (Daily AQI Regressor)**, **Model 3 (Exposure Clustering)**, and the **WHO 2021 Multi-Pollutant Framework**.")
    
    with gr.Row():
        with gr.Column(scale=1):
            gr.Markdown("### 👤 Personal Clinical Profile")
            age_slider = gr.Slider(minimum=18, maximum=85, value=45, step=1, label="Age (Years)")
            is_female_chk = gr.Checkbox(label="Biological Female", value=False)
            is_obese_chk = gr.Checkbox(label="Obese (BMI ≥ 30)", value=False)
            has_asthma_chk = gr.Checkbox(label="Current Asthma", value=False)
            has_copd_chk = gr.Checkbox(label="COPD / Chronic Bronchitis", value=False)
            has_heart_chk = gr.Checkbox(label="Heart Disease / Angina", value=False)
            has_hyp_chk = gr.Checkbox(label="Hypertension (High Blood Pressure)", value=False)
            has_dib_chk = gr.Checkbox(label="Diabetes", value=False)
            is_smoker_chk = gr.Checkbox(label="Current Cigarette Smoker", value=False)
            
        with gr.Column(scale=1):
            gr.Markdown("### 🌫️ Atmospheric Environmental Readings")
            pred_aqi_slider = gr.Slider(minimum=0, maximum=300, value=85, step=1, label="Predicted Daily AQI (0 - 500)")
            pm25_slider = gr.Slider(minimum=0.0, maximum=150.0, value=18.5, step=0.5, label="PM2.5 Concentration (µg/m³)")
            no2_slider = gr.Slider(minimum=0.0, maximum=120.0, value=25.0, step=0.5, label="NO2 Concentration (µg/m³)")
            so2_slider = gr.Slider(minimum=0.0, maximum=80.0, value=12.0, step=0.5, label="SO2 Concentration (µg/m³)")
            o3_slider = gr.Slider(minimum=0.0, maximum=180.0, value=55.0, step=0.5, label="Ozone (O3) Concentration (µg/m³)")
            
            predict_btn = gr.Button("🔍 Run Multi-Modal AI Health Advisory", variant="primary")
            
    with gr.Row():
        advisory_output = gr.HTML(label="Personal Health Advisory Result")
        
    predict_btn.click(
        fn=predict_health_advisory,
        inputs=[
            age_slider, is_female_chk, is_obese_chk, has_asthma_chk, has_copd_chk, 
            has_heart_chk, has_hyp_chk, has_dib_chk, is_smoker_chk,
            pred_aqi_slider, pm25_slider, no2_slider, so2_slider, o3_slider
        ],
        outputs=advisory_output
    )

if __name__ == "__main__":
    demo.launch(share=False)
