# Experimental risk score visualization

import streamlit as st
import joblib
import numpy as np
import pandas as pd

# Load models
reg = joblib.load("models/regression_model.pkl")
clf = joblib.load("models/classification_model.pkl")

st.title("🚁 Smart Drone Delivery ML Dashboard")

# User inputs
distance = st.slider("Distance (km)", 1.0, 15.0, 5.0)
payload = st.slider("Payload (kg)", 0.5, 5.0, 2.0)
wind = st.slider("Wind Speed (km/h)", 0.0, 20.0, 5.0)
battery = st.slider("Battery (%)", 30.0, 100.0, 80.0)

# Store history for real-time graph
if "history" not in st.session_state:
    st.session_state.history = []

# Predict button
if st.button("Predict"):

    # ----- ML Predictions -----
    time = reg.predict([[distance, payload, wind]])[0]
    safe = clf.predict([[distance, payload, wind, battery]])[0]
    prob = clf.predict_proba([[distance, payload, wind, battery]])[0][1]

    # Save probability for graph
    st.session_state.history.append(prob)

    # ----- Output Results -----
    st.write(f"⏱ Estimated Delivery Time: **{time:.2f} mins**")
    st.write(f"🧠 Safety Confidence: **{prob*100:.1f}%**")

    # ----- Failure Reason Logic -----
    failure_reasons = []

    if wind > 12:
        failure_reasons.append("High wind speed")

    if battery < 50:
        failure_reasons.append("Low battery level")

    if payload > 3:
        failure_reasons.append("Heavy payload")

    if distance > 10:
        failure_reasons.append("Long delivery distance")

    # ----- Final Decision Display -----
    if safe == 1:
        st.success("✅ Delivery Safe")
    else:
        st.error("❌ Delivery Unsafe – Abort Mission")
        st.write("🔍 Failure Reasons:")
        for reason in failure_reasons:
            st.write(f"- {reason}")

    # ----- Real-Time Safety Trend Graph -----
    df_hist = pd.DataFrame({
        "Attempt": range(1, len(st.session_state.history) + 1),
        "Safety Confidence (%)": [p * 100 for p in st.session_state.history]
    })

    st.subheader("📈 Real-Time Safety Trend")
    st.line_chart(df_hist.set_index("Attempt"))
