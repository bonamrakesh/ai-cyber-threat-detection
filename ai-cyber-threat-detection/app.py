import streamlit as st
import pandas as pd
import numpy as np
import joblib
from pathlib import Path
import plotly.express as px
from src.predictor import predict_dataframe, load_artifacts
from src.simulator import generate_demo_traffic

st.set_page_config(page_title="AI Cyber Threat Detection", page_icon="🛡️", layout="wide")
st.title("🛡️ AI-Powered Cyber Attack Detection")
st.caption("Machine-learning network-flow monitoring | Educational project")

artifacts = load_artifacts()
model_ready = artifacts is not None

with st.sidebar:
    st.header("Monitoring controls")
    mode = st.radio("Traffic source", ["Demo traffic", "Upload network-flow CSV"])
    rows = st.slider("Demo records", 50, 1000, 250, 50)
    st.info("Demo traffic is synthetic. Upload CICIDS2017/UNSW-NB15 flow CSV data for dataset-based predictions.")

if mode == "Demo traffic":
    df = generate_demo_traffic(rows)
    if model_ready:
        st.warning("A trained model was found. Demo rows are scored by the model, but their synthetic features are illustrative.")
    else:
        st.warning("No trained model found. Showing illustrative demo classifications, not ML predictions.")
        df["Prediction"] = np.where(df["Flow Duration"] > 700000, "Suspicious", "Normal")
        df["Risk Score"] = np.where(df["Prediction"] == "Suspicious", 82, 8)
        df["Attack Category"] = np.where(df["Prediction"] == "Suspicious", "Anomaly", "BENIGN")
else:
    uploaded = st.file_uploader("Upload a CSV containing network-flow features", type=["csv"])
    if uploaded is None:
        st.info("Upload a CSV to begin analysis.")
        st.stop()
    df = pd.read_csv(uploaded)
    if not model_ready:
        st.error("Model not found. Put your dataset in data/raw and run: python train.py")
        st.stop()
    try:
        df = predict_dataframe(df, artifacts)
    except Exception as exc:
        st.error(f"Could not process this CSV: {exc}")
        st.stop()

if mode == "Demo traffic" and model_ready:
    try:
        df = predict_dataframe(df, artifacts)
    except Exception:
        pass

total = len(df)
suspicious = int((df["Prediction"].astype(str).str.lower() != "normal").sum())
normal = total - suspicious
avg_risk = float(df["Risk Score"].mean()) if total else 0
c1, c2, c3, c4 = st.columns(4)
c1.metric("Flows analyzed", f"{total:,}")
c2.metric("Suspicious flows", f"{suspicious:,}")
c3.metric("Normal flows", f"{normal:,}")
c4.metric("Average risk", f"{avg_risk:.1f}/100")

left, right = st.columns(2)
with left:
    st.subheader("Traffic classification")
    counts = df["Prediction"].value_counts().rename_axis("Class").reset_index(name="Flows")
    st.plotly_chart(px.pie(counts, names="Class", values="Flows", hole=.45), use_container_width=True)
with right:
    st.subheader("Risk score distribution")
    st.plotly_chart(px.histogram(df, x="Risk Score", nbins=20, color="Prediction"), use_container_width=True)

st.subheader("🚨 Security alerts")
alerts = df[df["Prediction"].astype(str).str.lower() != "normal"].copy()
if alerts.empty:
    st.success("No suspicious flows found in the displayed records.")
else:
    st.dataframe(alerts.head(100), use_container_width=True)

st.subheader("Network traffic records")
st.dataframe(df.head(500), use_container_width=True)
st.download_button("Download analyzed results", df.to_csv(index=False).encode("utf-8"),
                   "threat_detection_results.csv", "text/csv")
