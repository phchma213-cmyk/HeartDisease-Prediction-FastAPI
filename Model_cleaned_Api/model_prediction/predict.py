import joblib
import pandas as pd

# improvising 5:-seprate the model .
# 1. Load trained ML model and preprocessing objects
model = joblib.load("heart_disease_model.pkl")
scaler = joblib.load("scaler.pkl")
expected_column = joblib.load("columns.pkl")

MODEL_VERSION='1.0.0'

def predict_output(user_input:dict):
    # Convert dictionary into DataFrame
    input_df = pd.DataFrame([user_input])
    
    
    # 6. Align columns with training dataset
    for col in expected_column:
        if col not in input_df.columns:
            input_df[col] = 0
    
    input_df = input_df[expected_column]

    # 7. Apply previously fitted scaler
    input_scaled = scaler.transform(input_df)

    # 8. Generate prediction
    output = model.predict(input_scaled)[0]

    # Convert NumPy data type into native Python type
    output = output.item() if hasattr(output, "item") else output

    if output == 1:
        result="Heart disease detected."
    else:
        result="No heart disease detected."
    

    return result,output
