import os
import json
import joblib
import datetime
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

# Fallback for nested or parent directory execution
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
    exposure_map = {int(k): v for k, v in json.load(f).items()}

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
# 3. Berkeley Earth Cigarette Equivalence Calculation
# ==============================================================================
def calculate_cigarette_equivalent(pm25: float, p_hat: float, is_smoker: bool) -> dict:
    """
    Berkeley Earth Methodology (Muller & Muller, 2015; Pope et al., 2016):
    1 cigarette per day is epidemiologically equivalent to 22.0 ug/m3 PM2.5 exposure over 24h.
    """
    safe_pm25 = max(0.0, float(pm25))
    base_cigs_day = safe_pm25 / 22.0
    effective_cigs_day = base_cigs_day * (1.0 + float(p_hat))
    annual_cigs = base_cigs_day * 365.25
    annual_packs = annual_cigs / 20.0
    
    return {
        'base_cigs_day': round(base_cigs_day, 2),
        'effective_cigs_day': round(effective_cigs_day, 2),
        'annual_cigs': int(round(annual_cigs)),
        'annual_packs': round(annual_packs, 1),
        'is_smoker': bool(is_smoker)
    }

# ==============================================================================
# 4. Model 2 Atmospheric AQI Regressor Inference
# ==============================================================================
def estimate_model2_aqi(pm25: float, no2: float, so2: float, o3: float) -> float:
    """Predict daily AQI from pollutant levels using Model 2 (RandomForestRegressor)."""
    now = datetime.datetime.now()
    # Conversion factors to match training units: NO2 (ppb), O3 (ppm), SO2 (ppb)
    no2_ppb = max(0.0, float(no2)) * 0.53
    o3_ppm = max(0.0, float(o3)) / 2000.0
    so2_ppb = max(0.0, float(so2)) * 0.38
    pm25_ug = max(0.0, float(pm25))
    pm10_ug = pm25_ug * 1.8  # Typical atmospheric PM10/PM2.5 ratio
    
    row = pd.DataFrame([{
        'NO2_CONC_PPB': no2_ppb,
        'OZONE_CONC_PPM': o3_ppm,
        'PM10_CONC_UGM3': pm10_ug,
        'PM25_CONC_UGM3': pm25_ug,
        'SO2_CONC_PPB': so2_ppb,
        'NO2_MAX_PPB': no2_ppb * 1.35,
        'OZONE_MAX_PPM': o3_ppm * 1.30,
        'PM10_MAX_UGM3': pm10_ug * 1.40,
        'PM25_MAX_UGM3': pm25_ug * 1.40,
        'SO2_MAX_PPB': so2_ppb * 1.30,
        'MONTH': now.month,
        'DAY_OF_WEEK': now.weekday(),
        'DAY_OF_YEAR': now.timetuple().tm_yday,
        'IS_WEEKEND': 1 if now.weekday() >= 5 else 0,
        'STATE_Illinois': 0,
        'STATE_New York': 1,
        'STATE_Texas': 0
    }])
    pred = float(model2.predict(row)[0])
    return max(0.0, round(pred, 1))

# ==============================================================================
# 5. Unified Inference Function
# ==============================================================================
def predict_health_advisory(age, is_female, is_obese, has_asthma, has_copd, has_heart_disease, 
                            has_hypertension, has_diabetes, is_smoker,
                            auto_predict_aqi, manual_aqi, pm25_ug, no2_ug, so2_ug, o3_ug):
    
    # 1. Feature DataFrame for Model 1 (Clinical Vulnerability)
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
    p_hat = float(model1.predict_proba(user_df)[0, 1])
    
    # 2. Determine Environmental AQI (via Model 2 Regression or Manual Slider)
    if auto_predict_aqi:
        pred_aqi = estimate_model2_aqi(pm25_ug, no2_ug, so2_ug, o3_ug)
        aqi_source_label = "Model 2 AI Regressor (Active)"
    else:
        pred_aqi = float(manual_aqi)
        aqi_source_label = "Manual Sensor Override"
    
    # 3. Model 3: Multi-Modal Exposure Clustering (Zero if/else)
    multimodal_in = pd.DataFrame(
        [[p_hat, float(pred_aqi), p_hat * float(pred_aqi)]],
        columns=m3_pkg['features']
    )
    scaled_in = scaler_m3.transform(multimodal_in)
    cluster_id = int(kmeans_m3.predict(scaled_in)[0])
    group_info = exposure_map[cluster_id]
    
    # 4. Integration Layer 1: WHO 2021 Multi-Pollutant AQHI
    who_band, who_aqhi, app_score = calculate_who_aqhi(p_hat, pm25_ug, no2_ug, so2_ug, o3_ug)
    
    # 5. Integration Layer 2: Berkeley Earth Cigarette Equivalence
    cig_info = calculate_cigarette_equivalent(pm25_ug, p_hat, is_smoker)
    base_cigs = cig_info['base_cigs_day']
    eff_cigs = cig_info['effective_cigs_day']
    ann_packs = cig_info['annual_packs']
    
    # UI Color Theme according to assigned cluster
    zone_name = group_info['Zone_Name']
    if "Green" in zone_name:
        theme_color = "#10B981"
        badge_bg = "#ECFDF5"
        badge_text = "#065F46"
    elif "Yellow" in zone_name:
        theme_color = "#F59E0B"
        badge_bg = "#FFFBEB"
        badge_text = "#92400E"
    elif "Orange" in zone_name:
        theme_color = "#F97316"
        badge_bg = "#FFF7ED"
        badge_text = "#9A3412"
    else:
        theme_color = "#EF4444"
        badge_bg = "#FEF2F2"
        badge_text = "#991B1B"
        
    # Personalized Tobacco Context Advice
    if is_smoker:
        smoking_alert = f"""
        <div style="background-color: #FEF2F2; border-left: 4px solid #EF4444; padding: 12px 14px; border-radius: 6px; margin-top: 10px;">
            <div style="font-weight: 600; color: #991B1B; font-size: 14px;">⚠️ Compound Synergistic Risk (Active Smoker + Ambient Pollution)</div>
            <div style="font-size: 13px; color: #7F1D1D; margin-top: 4px; line-height: 1.5;">
                You are already an active cigarette smoker. Inhaling an additional <strong>~{base_cigs} cigarette equivalents/day</strong> 
                from ambient PM2.5 severely compounds oxidative stress. Epidemiological evidence shows tobacco smoke and fine particulates 
                induce multiplicative damage to bronchial cilia and coronary vessels, greatly amplifying myocardial infarction and COPD exacerbation risks.
            </div>
        </div>
        """
    else:
        smoking_alert = f"""
        <div style="background-color: #F0FDF4; border-left: 4px solid #10B981; padding: 12px 14px; border-radius: 6px; margin-top: 10px;">
            <div style="font-weight: 600; color: #166534; font-size: 14px;">🚭 Involuntary Passive Particulate Exposure (Non-Smoker)</div>
            <div style="font-size: 13px; color: #14532D; margin-top: 4px; line-height: 1.5;">
                Even though you do not smoke, today's ambient PM2.5 imparts the biological toxic burden equivalent to smoking 
                <strong>~{base_cigs} cigarettes passively</strong>. When airborne particles bypass upper airways into the alveoli, 
                they trigger systemic vascular inflammation. Consider high-efficiency indoor filtration (HEPA) or an N95 mask during outdoor activity.
            </div>
        </div>
        """

    # Progress bar percentage (capped at 100% for 50 ug/m3 PM2.5 = 2.27 cigs)
    bar_pct = min(100.0, max(4.0, (pm25_ug / 50.0) * 100.0))
    
    output_html = f"""
    <div style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; padding: 22px; border-radius: 14px; border: 2px solid {theme_color}; background-color: #FFFFFF; box-shadow: 0 4px 16px rgba(0,0,0,0.06);">
        
        <!-- Header Banner -->
        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px; margin-bottom: 14px;">
            <div>
                <span style="background-color: {badge_bg}; color: {badge_text}; padding: 6px 14px; border-radius: 20px; font-weight: bold; font-size: 14px; border: 1px solid {theme_color}40;">
                    {zone_name}
                </span>
            </div>
            <div style="font-size: 13px; color: #6B7280; font-weight: 500;">
                AQI Engine: <span style="color: #1F2937; font-weight: 600;">{aqi_source_label}</span>
            </div>
        </div>
        
        <!-- Health Advisory Guidance -->
        <div style="background-color: #F9FAFB; padding: 16px; border-radius: 10px; border: 1px solid #E5E7EB; margin-bottom: 20px;">
            <div style="font-size: 14px; font-weight: 700; color: #1F2937; text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 6px;">
                📋 Actionable Clinical Guidance
            </div>
            <div style="font-size: 15px; line-height: 1.6; color: #374151;">
                {group_info['Health_Suggestion']}
            </div>
        </div>
        
        <!-- 4-Card Multi-Modal AI Overview -->
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 14px; margin-bottom: 22px;">
            <div style="background: #F9FAFB; padding: 14px; border-radius: 10px; border: 1px solid #E5E7EB; text-align: center;">
                <div style="font-size: 12px; font-weight: 600; color: #6B7280; text-transform: uppercase;">Model 1: Vulnerability (p̂)</div>
                <div style="font-size: 26px; font-weight: 800; color: #1F2937; margin: 4px 0;">{p_hat:.1%}</div>
                <div style="font-size: 11px; color: #9CA3AF;">Calibrated NHIS Classifier</div>
            </div>
            <div style="background: #F9FAFB; padding: 14px; border-radius: 10px; border: 1px solid #E5E7EB; text-align: center;">
                <div style="font-size: 12px; font-weight: 600; color: #6B7280; text-transform: uppercase;">Model 2: Ambient AQI</div>
                <div style="font-size: 26px; font-weight: 800; color: #1F2937; margin: 4px 0;">{pred_aqi:.1f}</div>
                <div style="font-size: 11px; color: #9CA3AF;">EPA Multi-Sensor Model</div>
            </div>
            <div style="background: #F9FAFB; padding: 14px; border-radius: 10px; border: 1px solid #E5E7EB; text-align: center;">
                <div style="font-size: 12px; font-weight: 600; color: #6B7280; text-transform: uppercase;">WHO AQHI Index</div>
                <div style="font-size: 26px; font-weight: 800; color: {theme_color}; margin: 4px 0;">{who_aqhi} <span style="font-size: 14px; font-weight: 600;">({who_band})</span></div>
                <div style="font-size: 11px; color: #9CA3AF;">Adebayo-Ojo et al. (2023)</div>
            </div>
            <div style="background: #F9FAFB; padding: 14px; border-radius: 10px; border: 1px solid #E5E7EB; text-align: center;">
                <div style="font-size: 12px; font-weight: 600; color: #6B7280; text-transform: uppercase;">App Risk Score</div>
                <div style="font-size: 26px; font-weight: 800; color: #8B5CF6; margin: 4px 0;">{app_score:.2f}</div>
                <div style="font-size: 11px; color: #9CA3AF;">Personal Susceptibility x Load</div>
            </div>
        </div>

        <!-- ========================================================== -->
        <!-- BERKELEY EARTH CIGARETTE EQUIVALENT TRANSLATION CARD -->
        <!-- ========================================================== -->
        <div style="background: #FFF; border: 1.5px solid #E5E7EB; border-radius: 12px; padding: 18px; box-shadow: 0 2px 8px rgba(0,0,0,0.03);">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; flex-wrap: wrap;">
                <div style="display: flex; align-items: center; gap: 8px;">
                    <span style="font-size: 22px;">🚬</span>
                    <span style="font-weight: 700; font-size: 16px; color: #111827;">Berkeley Earth Cigarette Equivalence of Air Pollution</span>
                </div>
                <span style="font-size: 12px; color: #6B7280; background: #F3F4F6; padding: 3px 8px; border-radius: 4px;">
                    Rule: 22.0 µg/m³ PM2.5 ≈ 1 Cigarette / Day
                </span>
            </div>

            <!-- 3 Stat Badges -->
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 12px; margin-bottom: 14px;">
                <div style="background: #FEF3C7; border: 1px solid #FDE68A; padding: 12px; border-radius: 8px; text-align: center;">
                    <div style="font-size: 11px; font-weight: 700; color: #92400E; text-transform: uppercase;">Daily Equivalent</div>
                    <div style="font-size: 24px; font-weight: 800; color: #78350F; margin: 2px 0;">~{base_cigs}</div>
                    <div style="font-size: 11px; color: #B45309;">cigarettes / day inhaled</div>
                </div>
                <div style="background: #EDE9FE; border: 1px solid #DDD6FE; padding: 12px; border-radius: 8px; text-align: center;">
                    <div style="font-size: 11px; font-weight: 700; color: #5B21B6; text-transform: uppercase;">Clinically Adjusted Burden</div>
                    <div style="font-size: 24px; font-weight: 800; color: #4C1D95; margin: 2px 0;">~{eff_cigs}</div>
                    <div style="font-size: 11px; color: #6D28D9;">bio-equivalent (with p̂)</div>
                </div>
                <div style="background: #F3F4F6; border: 1px solid #E5E7EB; padding: 12px; border-radius: 8px; text-align: center;">
                    <div style="font-size: 11px; font-weight: 700; color: #374151; text-transform: uppercase;">Annualized Inhalation</div>
                    <div style="font-size: 24px; font-weight: 800; color: #1F2937; margin: 2px 0;">~{ann_packs}</div>
                    <div style="font-size: 11px; color: #4B5563;">cigarette packs / year</div>
                </div>
            </div>

            <!-- Comparative Visual Scale Bar -->
            <div style="margin: 14px 0 10px 0;">
                <div style="display: flex; justify-content: space-between; font-size: 11px; color: #6B7280; margin-bottom: 4px;">
                    <span>WHO Guideline (5 µg/m³ ≈ 0.23 cigs)</span>
                    <span>1 Cigarette Threshold (22 µg/m³)</span>
                    <span>Severe (50+ µg/m³)</span>
                </div>
                <div style="background: #E5E7EB; border-radius: 6px; height: 10px; overflow: hidden; position: relative;">
                    <div style="background: linear-gradient(90deg, #10B981, #F59E0B, #EF4444); width: {bar_pct}%; height: 100%; border-radius: 6px;"></div>
                </div>
            </div>

            <!-- Personalized Alert Callout -->
            {smoking_alert}

            <!-- Scientific Citation Note -->
            <div style="font-size: 11px; color: #9CA3AF; margin-top: 10px; text-align: right; line-height: 1.4;">
                Methodology derived from Berkeley Earth (Muller & Muller, 2015; Pope et al., 2016, <i>Environmental Health Perspectives</i>). 
                Conversion: Daily Cigarettes = PM2.5 (µg/m³) ÷ 22.0.
            </div>
        </div>

    </div>
    """
    return output_html

# ==============================================================================
# 6. Gradio UI Interface Definition
# ==============================================================================
with gr.Blocks(title="Personal Health & Air Quality Advisory System") as demo:
    gr.Markdown("# 🌬️ Personal Health & Air Quality Advisory System")
    gr.Markdown(
        "An end-to-end multi-modal machine learning platform combining **Model 1 (Clinical Vulnerability Classifier)**, "
        "**Model 2 (Atmospheric AQI Regressor)**, **Model 3 (Exposure Clustering)**, the **WHO 2021 Multi-Pollutant AQHI Framework**, "
        "and the **Berkeley Earth Cigarette Equivalence Metric**."
    )
    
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
            auto_predict_chk = gr.Checkbox(label="⚡ Auto-Predict AQI via Model 2 AI Regressor", value=True)
            manual_aqi_slider = gr.Slider(minimum=0, maximum=300, value=85, step=1, label="Manual Daily AQI Override (If Auto-Predict Disabled)")
            
            pm25_slider = gr.Slider(minimum=0.0, maximum=150.0, value=22.0, step=0.5, label="PM2.5 Concentration (µg/m³)")
            no2_slider = gr.Slider(minimum=0.0, maximum=120.0, value=25.0, step=0.5, label="NO2 Concentration (µg/m³)")
            so2_slider = gr.Slider(minimum=0.0, maximum=80.0, value=12.0, step=0.5, label="SO2 Concentration (µg/m³)")
            o3_slider = gr.Slider(minimum=0.0, maximum=180.0, value=55.0, step=0.5, label="Ozone (O3) Concentration (µg/m³)")
            
            predict_btn = gr.Button("🔍 Run Multi-Modal AI Health Advisory", variant="primary", size="lg")
            
    with gr.Row():
        advisory_output = gr.HTML(label="Personal Health Advisory Result")
        
    predict_btn.click(
        fn=predict_health_advisory,
        inputs=[
            age_slider, is_female_chk, is_obese_chk, has_asthma_chk, has_copd_chk, 
            has_heart_chk, has_hyp_chk, has_dib_chk, is_smoker_chk,
            auto_predict_chk, manual_aqi_slider, pm25_slider, no2_slider, so2_slider, o3_slider
        ],
        outputs=advisory_output
    )

if __name__ == "__main__":
    demo.launch(share=False)
