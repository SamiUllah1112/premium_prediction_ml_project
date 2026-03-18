# create a new file for predition
# import pandas and import joblib to load your models and scaler data
import pandas as pd
import joblib

# Load models and scalers
model_young = joblib.load("artifacts/model_young.joblib")
model_rest = joblib.load("artifacts/model_rest.joblib")
scaler_young = joblib.load("artifacts/scaler_young.joblib")
scaler_rest = joblib.load("artifacts/scaler_rest.joblib")


def calculate_normalized_risk(medical_history):
    risk_scores = {
        "diabetes": 6,
        "heart disease": 8,
        "high blood pressure": 6,
        "thyroid": 5,
        "no disease": 0,
        "none": 0
    }
    # Split the medical history into potential two parts and convert to lowercase
    diseases = medical_history.lower().split(" & ")

    # Calculate the total risk score by summing the risk scores for each part
    total_risk_score = sum(risk_scores.get(disease, 0) for disease in diseases)  # Default to 0 if disease not found

    max_score = 14 # risk score for heart disease (8) + second max risk score (6) for diabetes or high blood pressure
    min_score = 0  # Since the minimum score is always 0

    # Normalize the total risk score
    normalize_risk_score = (total_risk_score - min_score) / (max_score - min_score)

    return normalize_risk_score


def preprocess_input(input_dict):
    expected_columns = ['age', 'number_of_dependants', 'income_lakhs', 'insurance_plan',
       'genetical_risk', 'normalize_risk_score', 'gender_Male',
       'region_Northwest', 'region_Southeast', 'region_Southwest',
       'marital_status_Unmarried', 'bmi_category_Obesity',
       'bmi_category_Overweight', 'bmi_category_Underweight',
       'smoking_status_Occasional', 'smoking_status_Regular',
       'employment_status_Salaried', 'employment_status_Self-Employed',
       'income_level']

    insurance_plan_encoding = {'Bronze': 1, 'Silver': 2, 'Gold': 3}

    df = pd.DataFrame(0, columns=expected_columns, index=[0])

    for key, value in input_dict.items():
        if key == 'age':
            df['age'] = value
        elif key == 'number_of_dependants':
            df['number_of_dependants'] = value
        elif key == 'income_lakhs':
            df['income_lakhs'] = value
        elif key == 'genetical_risk':
            df['genetical_risk'] = value
        elif key == 'insurance_plan':
            df['insurance_plan'] = insurance_plan_encoding.get(value, 1)
        else:
            col_name = f"{key}_{value}"
            if col_name in expected_columns:
                df[col_name] = 1

    df['normalize_risk_score'] = calculate_normalized_risk(input_dict['medical_history'])
    df = handle_scaling(input_dict['age'], df)

    return df

    
def handle_scaling(age, df):
    # scale age and income_lakhs column
    if age <= 25:
        scaler_object = scaler_young
    else:
        scaler_object = scaler_rest

    col_to_scale = scaler_object['col_to_scale']
    scaler = scaler_object['scaler']

    df['income_level'] = None # since scaler object expects income_level supply it. This will have no impact on anything
    df[col_to_scale] = scaler.transform(df[col_to_scale])

    df.drop('income_level', axis='columns', inplace=True)

    return df


def predict(input_dict):
    input_df = preprocess_input(input_dict)
# Choose model & scaler based on age
    if input_dict['age'] <= 25:
        prediction= model_young.predict(input_df)
    else:
        prediction = model_rest.predict(input_df)
    # Predict
    return int(prediction[0])

# when these files loads it will load both model and scaler object

# first we will create a predict fuction which will return the prediction

# 3rd when you call the predict fuction we need to pass input_dict
#to pass the input_dict you need to import the predict fuction 
#on your main.py
