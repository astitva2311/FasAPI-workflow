from pydantic import Field, BaseModel
from typing import Dict

class PredictionResponse(BaseModel):
    predicted_category:str= Field(
        ...,
        description='The predicted insurance priorty category',
        examples=['High']
    )

    confidence:float=Field(
        ...,
        description='Confidence of the model predection of the class predicted'

    )

    class_probabilities:Dict[str,float]=Field(
        ...,
        description='Probability per class',
        examples=[{'Low':0.8,'Medium':0.15,'High':'0.05'}]
    )