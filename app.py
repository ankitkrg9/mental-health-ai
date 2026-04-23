import streamlit as st
import numpy as np

st.title("🧠 Mental Health Risk Detection System")

st.write("Multi-Modal AI Framework using Behavioral + Textual + Temporal Analysis")

# ------------------------
# INPUT SECTION
# ------------------------

st.header("User Input")

text = st.text_area("Enter your recent thoughts / message")

sleep = st.slider("Sleep Hours", 0, 12, 7)
calls = st.slider("Daily Social Interactions (calls/messages)", 0, 20, 10)
steps = st.slider("Daily Steps", 0, 10000, 5000)
usage = st.slider("App Usage (hours)", 0, 10, 3)

# ------------------------
# TEXT ANALYSIS
# ------------------------

def sentiment_score(text):
    negative_words = ["sad", "lonely", "hopeless", "tired", "depressed", "anxious", "stressed", "angry", "worried", "unhappy", "exhausted", "overwhelmed", "isolated", "empty", "worthless"]
    score = sum(word in text.lower() for word in negative_words)
    return score

text_score = sentiment_score(text)

# ------------------------
# BEHAVIORAL SCORE
# ------------------------

sleep_score = 1 - (sleep / 12)
social_score = 1 - (calls / 20)
activity_score = 1 - (steps / 10000)
usage_score = usage / 10

B = (sleep_score + social_score + activity_score + usage_score) / 4

# Debug outputs
st.write("Text score:", text_score)
st.write("Behavioral score (B):", B)

# ------------------------
# TEMPORAL + ANOMALY (SIMULATED)
# ------------------------

Dt = 0  # Set to 0 for deterministic behavior
A = 0   # Set to 0 for deterministic behavior

# ------------------------
# MHRI CALCULATION
# ------------------------

w1, w2, w3, w4 = 0.5, 0.5, 0, 0  # Adjusted weights to focus on behavioral and textual inputs

MHRI = (w1*B + w2*(text_score / 5) + w3*Dt + w4*A)
MHRI = MHRI * 100  # scale to 0–100

# ------------------------
# RISK LEVEL
# ------------------------

def risk_level(score):
    if score < 30:
        return "LOW"
    elif score < 60:
        return "MODERATE"
    else:
        return "HIGH"

risk = risk_level(MHRI)

# ------------------------
# OUTPUT
# ------------------------

st.header("Result")

st.metric("MHRI Score", round(MHRI,2))

if risk == "HIGH":
    st.error("⚠️ High Risk - Early intervention recommended")
elif risk == "MODERATE":
    st.warning("⚠️ Moderate Risk - Monitor closely")
else:
    st.success("✅ Low Risk - Normal condition")

st.write("Risk Level:", risk)