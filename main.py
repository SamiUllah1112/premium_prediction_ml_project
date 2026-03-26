# first create a folder of app on your machine learning project then copy
# artifacts folder to app folder to add model and scaler files

# now import streamlit as st
import streamlit as st
import pandas as pd
from pridiction_helper import predict

<<<<<<< HEAD
import streamlit as st

# 1️⃣ Page config FIRST
st.set_page_config(
    page_title="Health Premium Predictor",
    page_icon="💊",
    layout="wide"
)

# 2️⃣ THEN your custom CSS
st.markdown("""
    <style>
    .stApp {
        background-color: #0f172a;
        color: white;
    }
    .stButton>button {
        background-color: #22c55e;
        color: white;
        border-radius: 10px;
        height: 3em;
        width: 100%;
    }
    </style>
""", unsafe_allow_html=True)

# 3️⃣ THEN your app UI starts
st.title("💊 Health Insurance Premium Predictor")

=======
st.title("Healthcare Premium Prediction App")
st.header("Enter Customer Details")
>>>>>>> 6898a8f7cb74512e2cae5a58c27c55d050702009
categorical_options = {
    'Gender': ['Male', 'Female'],
    'Marital Status': ['Unmarried', 'Married'],
    'BMI Category': ['Normal', 'Obesity', 'Overweight', 'Underweight'],
    'Smoking Status': ['No Smoking', 'Regular', 'Occasional'],
    'Employment Status': ['Salaried', 'Self-Employed', 'Freelancer', ''],
    'Region': ['Northwest', 'Southeast', 'Northeast', 'Southwest'],
    'Medical History': [
        'No Disease', 'Diabetes', 'High blood pressure', 'Diabetes & High blood pressure',
        'Thyroid', 'Heart disease', 'High blood pressure & Heart disease', 'Diabetes & Thyroid',
        'Diabetes & Heart disease'
    ],
    'Insurance Plan': ['Bronze', 'Silver', 'Gold']
}

# now we will add all the inputs for the healthcare premium cost prediction


# -------- Numerical Inputs --------

# -------- Row 1 --------
col1, col2, col3 = st.columns(3)

with col1:
    age = st.number_input("Age", min_value=18, max_value=100, value=30)

with col2:
    number_of_dependants = st.number_input(
        "Number of Dependants", min_value=0, max_value=20, value=0
    )

with col3:
    income_lakhs = st.number_input(
        "Income (Lakhs)", min_value=0.0, value=10.0, step=1.0
    )

# -------- Row 2 --------
col4, col5, col6 = st.columns(3)

with col4:
    genetical_risk = st.number_input(
        "Genetical Risk", min_value=0, max_value=5, value=0
    )

with col5:
    gender = st.selectbox(
        "Gender",
        ['Male', 'Female']
    )

with col6:
    region = st.selectbox(
        "Region",
        ['Northwest', 'Southeast', 'Northeast', 'Southwest']
    )

# -------- Row 3 --------
col7, col8, col9 = st.columns(3)

with col7:
    marital_status = st.selectbox(
        "Marital Status",
        ['Unmarried', 'Married']
    )

with col8:
    bmi_category = st.selectbox(
        "BMI Category",
        ['Normal', 'Obesity', 'Overweight', 'Underweight']
    )

with col9:
    smoking_status = st.selectbox(
        "Smoking Status",
        ['No Smoking', 'Regular', 'Occasional']
    )

# -------- Row 4 --------
col10, col11, col12 = st.columns(3)

with col10:
    employment_status = st.selectbox(
        "Employment Status",
        ['Salaried', 'Self-Employed', 'Freelancer']
    )

with col11:
    medical_history = st.selectbox(
        "Medical History",
        ['Diabetes',
         'High blood pressure',
         'No Disease',
         'Diabetes & High blood pressure',
         'Thyroid',
         'Heart disease',
         'High blood pressure & Heart disease',
         'Diabetes & Thyroid',
         'Diabetes & Heart disease']
    )

with col12:
    insurance_plan = st.selectbox(
        "Insurance Plan",
        ['Bronze', 'Silver', 'Gold']
    )

# -------- Predict Button --------

if st.button("Predict Premium"):

    input_dict = {
        'age': age,
        'number_of_dependants': number_of_dependants,
        'income_lakhs': income_lakhs,
        'genetical_risk': genetical_risk,
        'gender': gender,
        'region': region,
        'marital_status': marital_status,
        'bmi_category': bmi_category,
        'smoking_status': smoking_status,
        'employment_status': employment_status,
        'medical_history': medical_history,
        'insurance_plan': insurance_plan
    }

    input_df = pd.DataFrame([input_dict])

    st.write("Input Data")
    st.dataframe(input_df)
    # now you will pass input_dict to predict fuction also put input_dict in predict fuction
    prediction = predict(input_dict)
    st.success(f"predicted premium : {prediction}")

# now we will create another file prediction_helper for model and scaler loading 
# for predition