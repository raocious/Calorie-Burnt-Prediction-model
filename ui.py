import streamlit as st
import numpy as np
import pandas as pd
import pickle

st.set_page_config(
    page_title="Calories Burn Predictor",
    page_icon="🔥",
    layout="centered",
)


st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600&family=DM+Mono:wght@400;500&display=swap');

/* ── Global reset ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif !important;
}

/* ── Dark background ── */
.stApp {
    background: #181818 !important;
    background-image:
        radial-gradient(ellipse at 15% 15%, rgba(90,90,90,0.18) 0%, transparent 55%),
        radial-gradient(ellipse at 85% 85%, rgba(50,50,50,0.22) 0%, transparent 55%) !important;
}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container {
    max-width: 600px !important;
    padding: 3rem 1rem 4rem !important;
}

/* ── Glass card wrapper ── */
.glass-card {
    background: rgba(255,255,255,0.055);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 24px;
    padding: 2.5rem 2.5rem 2rem;
    position: relative;
    overflow: hidden;
    margin-bottom: 1.5rem;
}
.glass-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.22), transparent);
}

/* ── Title block ── */
.app-title {
    display: flex;
    align-items: center;
    gap: 14px;
    margin-bottom: 0.35rem;
}
.flame-icon {
    width: 46px; height: 46px;
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 12px;
    display: flex; align-items: center; justify-content: center;
    font-size: 22px;
    flex-shrink: 0;
}
.app-title h1 {
    font-size: 22px !important;
    font-weight: 500 !important;
    color: rgba(255,255,255,0.92) !important;
    letter-spacing: -0.3px !important;
    margin: 0 !important;
    padding: 0 !important;
}
.app-subtitle {
    font-size: 13px;
    color: rgba(255,255,255,0.38);
    margin-bottom: 1.75rem;
    margin-top: 4px;
}
.section-divider {
    height: 1px;
    background: rgba(255,255,255,0.07);
    margin-bottom: 1.5rem;
}
.section-label {
    font-size: 10px;
    font-weight: 500;
    letter-spacing: 1.4px;
    text-transform: uppercase;
    color: rgba(255,255,255,0.28);
    margin-bottom: 0.75rem;
}

/* ── Inputs ── */
div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div,
div[data-baseweb="base-input"] {
    background: rgba(255,255,255,0.06) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 10px !important;
    color: rgba(255,255,255,0.85) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 14px !important;
    transition: border-color 0.2s, background 0.2s !important;
}
div[data-baseweb="select"] > div:hover,
div[data-baseweb="base-input"]:focus-within {
    border-color: rgba(255,255,255,0.28) !important;
    background: rgba(255,255,255,0.09) !important;
}
input[type="number"],
input[type="text"] {
    color: rgba(255,255,255,0.85) !important;
    background: transparent !important;
}

/* ── Select dropdown list ── */
[data-baseweb="popover"] ul {
    background: #252525 !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 12px !important;
}
[data-baseweb="popover"] li {
    color: rgba(255,255,255,0.78) !important;
    font-size: 13px !important;
}
[data-baseweb="popover"] li:hover {
    background: rgba(255,255,255,0.08) !important;
}

/* ── Labels ── */
label[data-testid="stWidgetLabel"] p,
.stSelectbox label p,
.stNumberInput label p,
.stSlider label p {
    font-size: 11px !important;
    font-weight: 500 !important;
    color: rgba(255,255,255,0.45) !important;
    letter-spacing: 0.3px !important;
    text-transform: none !important;
    margin-bottom: 4px !important;
}

/* ── Radio (gender selector) ── */
.stRadio > label { display: none; }
.stRadio [role="radiogroup"] {
    display: flex !important;
    flex-direction: row !important;
    gap: 10px !important;
}
.stRadio [data-testid="stMarkdownContainer"] p {
    font-size: 13px !important;
    font-weight: 500 !important;
}
div[data-baseweb="radio"] {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 10px !important;
    padding: 10px 20px !important;
    color: rgba(255,255,255,0.55) !important;
    flex: 1 !important;
    justify-content: center !important;
    cursor: pointer !important;
    transition: all 0.2s !important;
}
div[data-baseweb="radio"]:hover {
    background: rgba(255,255,255,0.09) !important;
    color: rgba(255,255,255,0.8) !important;
}
/* selected radio */
div[data-baseweb="radio"][data-checked="true"],
div[data-baseweb="radio"] input:checked + div {
    background: rgba(255,255,255,0.12) !important;
    border-color: rgba(255,255,255,0.3) !important;
    color: rgba(255,255,255,0.92) !important;
}

/* ── Predict button ── */
.stButton > button {
    width: 100% !important;
    background: rgba(255,255,255,0.1) !important;
    border: 1px solid rgba(255,255,255,0.18) !important;
    border-radius: 12px !important;
    color: rgba(255,255,255,0.88) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 15px !important;
    font-weight: 500 !important;
    padding: 0.7rem 1rem !important;
    letter-spacing: 0.2px !important;
    transition: all 0.2s !important;
    margin-top: 1rem !important;
}
.stButton > button:hover {
    background: rgba(255,255,255,0.16) !important;
    border-color: rgba(255,255,255,0.28) !important;
    transform: translateY(-1px) !important;
}
.stButton > button:active {
    transform: translateY(0px) !important;
}

/* ── Result box ── */
.result-box {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 14px;
    padding: 1.25rem 1.5rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-top: 1rem;
}
.result-label-text {
    font-size: 12px;
    color: rgba(255,255,255,0.4);
    letter-spacing: 0.3px;
}
.result-value-text {
    font-family: 'DM Mono', monospace;
    font-size: 28px;
    font-weight: 500;
    color: rgba(255,255,255,0.92);
}
.result-unit-text {
    font-family: 'DM Sans', sans-serif;
    font-size: 13px;
    color: rgba(255,255,255,0.4);
    font-weight: 400;
    margin-left: 5px;
}

/* ── Column gaps ── */
[data-testid="column"] { padding: 0 6px !important; }
[data-testid="column"]:first-child { padding-left: 0 !important; }
[data-testid="column"]:last-child { padding-right: 0 !important; }
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def load_model():
    rfr = pickle.load(open('rfr.pkl', 'rb'))
    x_train = pd.read_csv('X_train.csv')
    return rfr, x_train

rfr, x_train = load_model()


def predict_calories(gender, age, height, weight, duration, heart_rate, body_temp):
    features = np.array([[gender, age, height, weight, duration, heart_rate, body_temp]])
    return rfr.predict(features).reshape(1, -1)[0]

st.markdown("""
<div class="glass-card">
  <div class="app-title">
    <h1>Calories Burn Predictor</h1>
  </div>
  <p class="app-subtitle">Enter your workout details to estimate calories burned</p>
</div>
  <div class="section-divider"></div>
  <p class="section-label">Personal Info</p>
""", unsafe_allow_html=True)

# Gender
gender_input = st.radio(
    "Gender",
    options=["♂  Male", "♀  Female"],
    horizontal=True,
)
gender_val = 1 if "Male" in gender_input else 0

# Row: Age & Weight
col1, col2 = st.columns(2)
with col1:
    age_val = st.selectbox("Age (years)", sorted(x_train["Age"].unique()))
with col2:
    weight_val = st.selectbox("Weight (kg)", sorted(x_train["Weight"].unique()))

# Row: Height & Duration
col3, col4 = st.columns(2)
with col3:
    height_val = st.selectbox("Height (cm)", sorted(x_train["Height"].unique()))
with col4:
    duration_val = st.selectbox("Duration (min)", sorted(x_train["Duration"].unique()))

st.markdown('  <div class="section-divider"></div>'
'<p class="section-label" style="margin-top:1.5rem;">Vitals During Exercise</p>', unsafe_allow_html=True)

# Row: Heart Rate & Body Temp
col5, col6 = st.columns(2)
with col5:
    hr_val = st.selectbox("Heart Rate (bpm)", sorted(x_train["Heart_Rate"].unique()))
with col6:
    temp_val = st.selectbox("Body Temperature (°C)", sorted(x_train["Body_Temp"].unique()))

# Predict button
if st.button("Predict Calories Burned"):
    result = predict_calories(
        gender_val, age_val, height_val, weight_val,
        duration_val, hr_val, temp_val
    )
    calories = round(float(result[0]), 1)
    st.markdown(f"""
    <div class="result-box">
        <span class="result-label-text">Estimated calories burned</span>
        <div>
            <span class="result-value-text">{calories}</span>
            <span class="result-unit-text">kcal</span>
        </div>
    </div>
    """, unsafe_allow_html=True)