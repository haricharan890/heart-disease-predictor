import streamlit as st
import pickle
import numpy as np

# Page config
st.set_page_config(page_title="Heart Disease Predictor", page_icon="❤️", layout="wide")

# Load model
model = pickle.load(open('model.pkl', 'rb'))

# ----------- CUSTOM CSS -----------
st.markdown("""
<style>
body {
    background-color: #0e1117;
}
.main {
    background: linear-gradient(135deg, #1f2937, #111827);
    color: white;
}
.card {
    background: rgba(255,255,255,0.05);
    padding: 20px;
    border-radius: 15px;
    backdrop-filter: blur(10px);
    box-shadow: 0 4px 30px rgba(0,0,0,0.3);
}
.title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #ff4b4b;
}
.subtitle {
    text-align: center;
    color: #aaa;
    margin-bottom: 20px;
}
</style>
""", unsafe_allow_html=True)

# ----------- HEADER -----------
st.markdown('<div class="title">❤️ Heart Disease Predictor</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">AI-based Health Risk Analysis System</div>', unsafe_allow_html=True)

# ----------- SIDEBAR -----------
st.sidebar.title("⚙️ Settings")
st.sidebar.info("Fill patient data and click predict")

st.sidebar.markdown("### Model Info")
st.sidebar.metric("Accuracy", "87%")
st.sidebar.success("Model: Random Forest")

# ----------- INPUT UI -----------
st.markdown("### 🧾 Patient Details")

col1, col2, col3 = st.columns(3)

with col1:
    age = st.slider("Age", 20, 100, 30)
    sex = st.radio("Gender", ["Male", "Female"])
    sex = 1 if sex == "Male" else 0

    cp = st.selectbox("Chest Pain Type", [
        "Typical Angina", "Atypical Angina", "Non-anginal Pain", "Asymptomatic"
    ])

with col2:
    trestbps = st.slider("Blood Pressure", 80, 200, 120)
    chol = st.slider("Cholesterol", 100, 400, 200)
    fbs = st.radio("Fasting Blood Sugar > 120", ["No", "Yes"])
    fbs = 1 if fbs == "Yes" else 0

with col3:
    thalach = st.slider("Max Heart Rate", 60, 220, 150)
    exang = st.radio("Exercise Angina", ["No", "Yes"])
    exang = 1 if exang == "Yes" else 0

    oldpeak = st.slider("ST Depression", 0.0, 6.0, 1.0)

# Extra inputs
col4, col5, col6 = st.columns(3)

with col4:
    restecg = st.selectbox("ECG Result", ["Normal", "ST-T abnormality", "Hypertrophy"])

with col5:
    slope = st.selectbox("Slope", ["Upsloping", "Flat", "Downsloping"])

with col6:
    ca = st.selectbox("Major Vessels", [0,1,2,3])
    thal = st.selectbox("Thalassemia", ["Normal", "Fixed Defect", "Reversible Defect"])

# Convert categorical to numeric
cp_map = {"Typical Angina":0,"Atypical Angina":1,"Non-anginal Pain":2,"Asymptomatic":3}
restecg_map = {"Normal":0,"ST-T abnormality":1,"Hypertrophy":2}
slope_map = {"Upsloping":0,"Flat":1,"Downsloping":2}
thal_map = {"Normal":1,"Fixed Defect":2,"Reversible Defect":3}

cp = cp_map[cp]
restecg = restecg_map[restecg]
slope = slope_map[slope]
thal = thal_map[thal]

# ----------- PREDICT -----------
st.markdown("###")

if st.button("🔍 Predict Risk", use_container_width=True):
    features = np.array([[age, sex, cp, trestbps, chol, fbs,
                          restecg, thalach, exang, oldpeak,
                          slope, ca, thal]])

    prediction = model.predict(features)

    st.markdown("---")

    if prediction[0] == 1:
        st.error("🚨 High Risk of Heart Disease")
        st.metric("Risk Level", "HIGH", delta="Critical")
    else:
        st.success("✅ Low Risk of Heart Disease")
        st.metric("Risk Level", "LOW", delta="Stable")

# ----------- FOOTER -----------
st.markdown("---")
st.markdown("💡 Developed by You | Powered by Machine Learning 🚀")