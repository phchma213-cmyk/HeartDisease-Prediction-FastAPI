from fastapi import FastAPI
from fastapi.responses import JSONResponse
from Pydantic_model.user_input import UserInput
from model_prediction.predict import predict_output,MODEL_VERSION


#see here is Multiple folder in the one folder so there comes a directory issue telling like that ASGI is not Imported, app implementation is not imported like issues so To solve this issue you have to change the directory and set the directory to exactly that Folder where app_implementation.py Where link_frontend.py exist .

# 2. Create FastAPI application
app = FastAPI()



        
#Improvising api3:-> human Readable->home url should tell something -> http:\\127.0.0.1:8000
@app.get('/')
def home():
    return{'message':'heart Disease prediction API'}

#Improvising api4:-HealthCheck API->machine readable-> tells the AWS that the api is live and working properly-> then they allow to post the api there.
@app.get('/health')
def health_check():
    return{
        'status':'OK',
        'version':MODEL_VERSION
    }

# 4. Create prediction API endpoint
@app.post("/predict")
def predict_heart_disease(data: UserInput):

    # Convert incoming data into a dictionary
    user_input = {
    "Age": data.Age,
    "RestingBP": data.RestingBP,
    "Cholesterol": data.Cholesterol,
    "FastingBS": data.FastingBS,
    "MaxHR": data.MaxHR,
    "Oldpeak": data.Oldpeak,

    "Sex_" + data.Sex: 1,
    "ChestPainType_" + data.ChestPainType: 1,
    "RestingECG_" + data.RestingECG: 1,
    "ExerciseAngina_" + data.ExerciseAngina: 1,
    "ST_Slope_" + data.ST_Slope: 1
}

    # improvising5:-use try
    try:
        result,output=predict_output(user_input)
        
        # 9. Return prediction
        return JSONResponse(
            status_code=200,
            content={"prediction": output,
                    "result":result
                    }
        )
    except Exception as e:
        return JSONResponse(status_code=500,content=str(e))