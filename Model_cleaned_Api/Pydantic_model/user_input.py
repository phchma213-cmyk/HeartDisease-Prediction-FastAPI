# 3. Pydantic model for validating incoming user data

from pydantic import BaseModel,field_validator


class UserInput(BaseModel):
    Age: int
    Sex: str
    ChestPainType: str
    RestingBP: int
    Cholesterol: int
    FastingBS: int
    RestingECG: str
    MaxHR: int
    ExerciseAngina: str
    Oldpeak: float
    ST_Slope: str
#Improvising api1:-putting api in seperate folder.
# Improvising api2:- like if a user type required NAP->nap than it will automatically converted to NAP.
    @field_validator('Sex','ChestPainType','RestingECG','ExerciseAngina','ST_Slope')
    @classmethod
    def normalize_values(cls,v:str)->str:
        return v.strip().title()