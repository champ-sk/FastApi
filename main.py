from fastapi import FastAPI, Path ,  HTTPException , Query 
from fastapi.responses import JSONResponse
from pydantic import BaseModel , Field ,computed_field
from typing import Annotated , Literal
import json

app = FastAPI()

# Define the Patient model using Pydantic
class Patient(BaseModel):
    id : Annotated[str , Field(..., description="The ID of the patient", examples=["P001"])]
    name: Annotated[str , Field(...,description="The name of the patient", examples=["Ananya Verma"])]
    city: Annotated[str , Field(..., description="The city of the patient", examples=["Guwahati"])]
    age: Annotated[int , Field(..., gt =0 , lt=100, description="The age of the patient", examples=[28])]
    gender: Annotated[Literal['Male', 'Female','Others'], Field(..., description="The gender of the patient", examples=["female"])]
    height: Annotated[float , Field(...,gt=0, description="The height of the patient in meters", examples=[1.65])]
    weight: Annotated[float , Field(...,gt=0, description="The weight of the patient in kilograms", examples=[90.0])]   

    @computed_field
    @property
    def bmi(self)->float:
        return round(self.weight / (self.height **2) , 2)

    @computed_field
    @property
    def verdict(self)->str:
        bmi = self.bmi
        if bmi < 18.5:
            return "Underweight"
        elif 18.5 <= bmi < 24.9:
            return "Normal weight"
        elif 25 <= bmi < 29.9:
            return "Overweight"
        else:
            return "Obesity" 

def load_data():
    with open('patients.json','r') as f:
        data = json.load(f)
    return data

def save_data(data):
    with open('patients.json','w') as f:
        json.dump(data,f)

@app.get('/')
def read_root():
    return {"message": "Hello Shubahm!"}

@app.get('/about')
def about():
    return {"message": "He is a fullstack AI engineer."}


@app.get('/patients')
def patients():
    data = load_data()
    return data

@app.get('/patients/{patient_id}')
def get_patient(patient_id : str = Path(..., description="The Id of the Patients" , example="P001")):
    data =load_data()
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404, detail="Patient not found")

@app.get('/sort')
def sort_patients(sort_by:str=Query(..., description="Field to sort by", example="age") , order:str=Query('asc', description="Order of sorting", example="asc")):
    valid_filed = ['age', 'height' , 'weight']
    if sort_by not in valid_filed:
        raise HTTPException(status_code=400, detail=f"Invalid sort_by field. Must be one of {valid_filed}") 
    if order not in ['asc' , 'desc']:
        raise HTTPException(status_code=400, detail="Invalid order. Must be 'asc' or 'desc'")
    data = load_data()
    sorted_data = sorted(data.values() , key=lambda x: x[sort_by])
    if order == 'desc':
        sorted_data.reverse()
    return sorted_data


# now creating the endpoint which whill take data from the request body and add the patient to the json file

@app.post('/create')
def create_patient(patient: Patient):
    data =load_data()
    if patient.id in data:
        raise HTTPException(status_code=400, detail="Patient with this ID already exists")
    data[patient.id] = patient.model_dump(exclude=['id'])
    save_data(data)

    return JSONResponse(status_code=201, content={"message": "Patient created successfully"})

