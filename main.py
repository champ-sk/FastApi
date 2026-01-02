from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def read_root():
    return {"message": "Hello Shubahm!"}

@app.get('/about')
def about():
    return {"message": "He is a fullstack AI engineer."}
