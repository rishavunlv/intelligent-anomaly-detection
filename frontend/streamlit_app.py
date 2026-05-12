import os
import sys

import pandas as pd
import streamlit as st

# Make backend import work when running Streamlit from the frontend folder
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from backend.app.anomaly import generate_sample_data, detect_anomalies
from backend.app.llm_explainer import explain_anomalies

st.set_page_config(page_title="AI Anomaly Detector", layout="wide")

st.title("AI Ops Anomaly Detection Platform")
st.caption("Isolation Forest + local AI explanations with Ollama")

if "df" not in st.session_state:
    st.session_state.df = None
if "anomalies" not in st.session_state:
    st.session_state.anomalies = None
if "explanation" not in st.session_state:
    st.session_state.explanation = None

if st.button("Generate Sample Data and Detect Anomalies"):
    df = generate_sample_data()
    df = detect_anomalies(df)

    anomalies = df[df["anomaly_label"] == "Anomaly"].copy()
    anomaly_count = len(anomalies)

    try:
        explanation = explain_anomalies(anomaly_count)
    except Exception as e:
        explanation = f"Detected {anomaly_count} anomalies in the dataset."

    st.session_state.df = df
    st.session_state.anomalies = anomalies
    st.session_state.explanation = explanation

if st.session_state.df is not None:
    df = st.session_state.df
    anomalies = st.session_state.anomalies
    explanation = st.session_state.explanation

    st.subheader("Detected Results")
    st.dataframe(df, use_container_width=True)

    st.subheader("Anomaly Count")
    counts = df["anomaly_label"].value_counts().reset_index()
    counts.columns = ["anomaly_label", "count"]
    st.dataframe(counts, use_container_width=True)

    st.subheader("Simple Explanation")
    st.info(explanation)

    st.subheader("Quick Visual")
    chart_df = df["anomaly_label"].value_counts().reset_index()
    chart_df.columns = ["anomaly_label", "count"]
    st.bar_chart(chart_df.set_index("anomaly_label"))

else:
    st.subheader("Detected Results")
    st.write("Click the button above to generate sample data and detect anomalies.")