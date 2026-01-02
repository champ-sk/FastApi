from fastapi import FastAPI, Path ,  HTTPException , Query
import json

app = FastAPI()

def load_data():
    with open('patients.json','r') as f:
        data = json.load(f)
    return data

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