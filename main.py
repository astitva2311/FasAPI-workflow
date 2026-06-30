import pandas as pd
from fastapi import FastAPI
import pickle
from fastapi.responses import JSONResponse
from pydantic import BaseModel,computed_field,Field,field_validator
from typing import Literal,Annotated
from schema.user_input import UserInput
from model.predict import predict_output,model
from schema.prediction_response import PredictionResponse

app=FastAPI()

# human readable
@app.get('/')
def home():
    return {'message':'Insurance Policy Prediction'}

#machine readable
@app.get('/health')
def health_check():
    return {
        'status':'OK',
        'model_loaded': model is not None
    }

@app.post('/predict',response_model=PredictionResponse)
def predict(data:UserInput):
    user_input={
            'bmi':data.bmi,
            'age_group':data.age_group,
            'lifestyle_risk':data.lifestyle_risk,
            'city_tier':data.city_tier,
            'income_lpa':data.income_lpa,
            'occupation':data.occupation

        }
    try:    
        prediction=predict_output(user_input)
        return JSONResponse(status_code=200,content={'response':prediction})
    
    except Exception as e:
        return JSONResponse(status_code=500,content=str(e))