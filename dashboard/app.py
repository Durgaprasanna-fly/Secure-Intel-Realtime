import sys
import os


# Ensure project root is on Python path

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)


# Imports

import streamlit as st
import pandas as pd
import xgboost as xgb
import matplotlib.pyplot as plt

from feature_engineering.feature_builder import build_features
from anomaly.anomaly_detector import score
from engine.risk_engine import compute
from engine.recommendation_engine import recommend
from explainability.shap_explainer import explain
from analytics.risk_timeseries import log


# Load model using absolute path

MODEL_PATH = os.path.join(PROJECT_ROOT, "ml", "model_xgb.json")

model = xgb.XGBClassifier()
model.load_model(MODEL_PATH)


# Streamlit UI

st.set_page_config(layout="wide")
st.title("Secure Code & Threat Intelligence Platform")

code = st.text_area("Paste Python Source Code", height=220)


# Run analysis

if st.button("Analyze Code"):
    # Feature engineering
    features = build_features(code)
    df = pd.DataFrame([features])

    # ML prediction
    pred = model.predict(df)[0]
    anomaly = score(df)
    risk = compute(pred, anomaly)

    # Log risk for analytics
    log(risk)

    # Metrics
    c1, c2, c3 = st.columns(3)
    c1.metric("Risk Score", f"{risk}/10")
    c2.metric("Severity", ["Safe", "Medium", "High", "Critical"][pred])
    c3.metric("Anomaly Score", anomaly)

    # Feature visualization
    st.subheader(" Feature Signals")
    st.bar_chart(df.T)

    
    # SHAP Explainability (KernelExplainer – SAFE)
    
    st.subheader(" Explainability (SHAP)")

    shap_values = explain(model, df, pred)

    fig, ax = plt.subplots()
    import shap
    shap.summary_plot(
        shap_values,
        df,
        plot_type="bar",
        show=False
    )
    st.pyplot(fig)

    
    # Recommendations
    
    st.subheader(" Recommended Fixes")
    for fix in recommend(features):
        st.success(fix)
