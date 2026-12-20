import streamlit as st
import requests
import pandas as pd
import warnings
warnings.filterwarnings('ignore')

API_URL="http://127.0.0.1:8000/predict"

st.title('Heart stroke prediction by Shivam Kumar❤️❤️❤️')
st.markdown('Provide the following details.')

# Input fields
age=st.slider('Age',18,100,40) # 18-100 tak slide kar sakte hai, and set 40 par hoga.
sex=st.selectbox('Sex',['M','F'])

# 3. Chest Pain Type
chest_pain = st.selectbox(
    "Chest Pain Type",
    ["ATA", "NAP", "TA", "ASY"]
)

# 4. Resting Blood Pressure
resting_bp = st.number_input("Resting Blood Pressure (mm Hg)",80,200,120
)

# 5. Cholesterol
cholesterol = st.number_input(
    "Cholesterol (mg/dL)",
    min_value=100,
    max_value=600,
    value=200
)

# 6. Fasting Blood Sugar
fasting_bs = st.selectbox(
    "Fasting Blood Sugar > 120 mg/dL",
    [0, 1]
)

# 7. Resting ECG
resting_ecg = st.selectbox(
    "Resting ECG",
    ["Normal", "ST", "LVH"]
)

# 8. Maximum Heart Rate
max_hr = st.slider(
    "Max Heart Rate",
    60,
    220,
    150
)

# 9. Exercise-Induced Angina
exercise_angina = st.selectbox(
    "Exercise-Induced Angina",
    ["Y", "N"]
)

# 10. Oldpeak
oldpeak = st.slider(
    "Oldpeak (ST Depression)",
    min_value=0.0,
    max_value=6.0,
    value=1.0
)

# 11. ST Slope
st_slope = st.selectbox(
    "ST Slope",
    ["Up", "Flat", "Down"]
)

if st.button("Predict"):

    raw_input = {
        'Age': age,
        'RestingBP': resting_bp,
        'Cholesterol': cholesterol,
        'FastingBS': fasting_bs,
        'MaxHR': max_hr,
        'Oldpeak': oldpeak,
        'Sex' :sex,
        'ChestPainType' :chest_pain,
        'RestingECG' :resting_ecg,
        'ExerciseAngina' :exercise_angina,
        'ST_Slope' :st_slope
    }

    
    try:
        response=requests.post(API_URL,json=raw_input)
        if response.status_code == 200:

            result = response.json()

            st.subheader("Prediction Result")

            st.write(
                "Prediction:",
                result["prediction"]
            )

            if result["prediction"] == 1:
                st.error(result["result"])
            else:
                st.success(result["result"])

        else:
            st.error(
                f"API Error: {response.status_code}"
            )
            st.write(response.text)

    except requests.exceptions.RequestException as e:
        st.error(f"Unable to connect to API: {e}")
        





