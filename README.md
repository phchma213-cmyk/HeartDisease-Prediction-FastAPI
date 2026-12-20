# Heart Disease Prediction — ML Model Served with FastAPI

An end-to-end machine learning project: five classifiers are trained and compared on a heart-disease dataset, the best one is saved, served as a REST API with **FastAPI** and **Pydantic** validation, and used from a **Streamlit** front end.

## What it does

1. **Model training** (`Model/`): Logistic Regression, KNN, SVM, Naive Bayes and Decision Tree are trained and compared on accuracy and F1-score. Logistic Regression is chosen (about 86% test accuracy) and saved with its scaler and column list using `joblib`.
2. **API** (`Model_cleaned_Api/`): a FastAPI app loads the saved model and exposes three endpoints:

   | Method | Endpoint   | Purpose |
   |--------|------------|---------|
   | GET    | `/`        | human-readable welcome message |
   | GET    | `/health`  | machine-readable health check with model version |
   | POST   | `/predict` | takes patient details, returns `prediction` (0/1) and a readable `result` |

   Input is validated by a Pydantic model; text fields are normalised (for example `nap` → `Nap`), categorical values are one-hot encoded and aligned to the training columns, and the saved scaler is applied before prediction. Errors return a 500 response instead of crashing.
3. **Front end** (`FrontEnd/`): a Streamlit form with sliders and drop-downs that calls the API and shows the result.

## Project structure

```
Model/
  project_HeartDisease_PredictionModel.ipynb   EDA, training and model comparison
Model_cleaned_Api/
  api_implementation.py      FastAPI app and endpoints
  Pydantic_model/user_input.py   request schema and validation
  model_prediction/predict.py    loads model, preprocesses input, predicts
  heart_disease_model.pkl, scaler.pkl, columns.pkl   saved model artefacts
FrontEnd/
  Link_frontend.py           Streamlit UI that calls the API
requirements.txt
```

## Run it locally

```bash
pip install -r requirements.txt

# 1. start the API (run from inside Model_cleaned_Api so the .pkl files are found)
cd Model_cleaned_Api
uvicorn api_implementation:app --reload

# 2. in a second terminal, start the front end
streamlit run FrontEnd/Link_frontend.py
```

Interactive API docs are available at `http://127.0.0.1:8000/docs` once the API is running.

### Example request

```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"Age": 54, "Sex": "M", "ChestPainType": "ASY", "RestingBP": 140, "Cholesterol": 239,
       "FastingBS": 0, "RestingECG": "Normal", "MaxHR": 160, "ExerciseAngina": "N",
       "Oldpeak": 1.2, "ST_Slope": "Flat"}'
```

> The training data file (`heart.csv`) is not included in this repository. This project is for learning purposes and is not a medical tool.

## Tech stack

Python · scikit-learn · pandas · FastAPI · Pydantic · Uvicorn · Streamlit · joblib

## Author

**Shivam Kumar** — B.Tech Chemical Engineering, NIT Agartala
