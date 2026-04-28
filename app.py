import streamlit as st
import joblib
import numpy as np

# تحميل الموديل
model = joblib.load("model.pkl")

st.set_page_config(page_title="Cancer Prediction System", layout="centered")

st.title("🧬 Cancer Prediction System")
st.write("Enter patient details below to predict cancer risk.")

# ======================
# NUMERIC FEATURES
# ======================
st.header("📊 Numerical Features")

age = st.number_input("Age", min_value=0, max_value=120)
weight = st.number_input("Weight (kg)", min_value=0.0)
height = st.number_input("Height (cm)", min_value=0.0)

# ======================
# CATEGORICAL FEATURES
# ======================
st.header("🧾 Categorical Features")

gender = st.selectbox("Gender", ["Male", "Female"])
smoking = st.selectbox("Smoking Status", ["Yes", "No"])
nationality = st.selectbox("Nationality", ["Local", "Non-Local"])
emirate = st.selectbox("Emirate", ["Abu Dhabi", "Dubai", "Sharjah", "Other"])
cancer_type = st.selectbox("Cancer Type", ["Type A", "Type B", "Type C"])
cancer_stage = st.selectbox("Cancer Stage", ["Stage 1", "Stage 2", "Stage 3", "Stage 4"])
treatment = st.selectbox("Treatment Type", ["Surgery", "Chemotherapy", "Radiotherapy"])
hospital = st.selectbox("Hospital", ["Hospital A", "Hospital B", "Hospital C"])
comorbidities = st.selectbox("Comorbidities", ["Yes", "No"])
ethnicity = st.selectbox("Ethnicity", ["Arab", "Asian", "Other"])

# ======================
# ENCODING (بسيط)
# ======================
gender = 1 if gender == "Male" else 0
smoking = 1 if smoking == "Yes" else 0
nationality = 1 if nationality == "Local" else 0
emirate = ["Abu Dhabi","Dubai","Sharjah","Other"].index(emirate)
cancer_type = ["Type A","Type B","Type C"].index(cancer_type)
cancer_stage = ["Stage 1","Stage 2","Stage 3","Stage 4"].index(cancer_stage)
treatment = ["Surgery","Chemotherapy","Radiotherapy"].index(treatment)
hospital = ["Hospital A","Hospital B","Hospital C"].index(hospital)
comorbidities = 1 if comorbidities == "Yes" else 0
ethnicity = ["Arab","Asian","Other"].index(ethnicity)

# ======================
# PREDICTION
# ======================
if st.button("🔍 Predict"):
    input_data = np.array([[
        age, weight, height,
        gender, smoking, nationality,
        emirate, cancer_type, cancer_stage,
        treatment, hospital,
        comorbidities, ethnicity
    ]])

    prediction = model.predict(input_data)

    st.markdown("---")

    if prediction[0] == 1:
        st.error("⚠️ High Risk of Cancer Detected")
    else:
        st.success("✅ Low Risk of Cancer")