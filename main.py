import numpy
from fastapi import FastAPI 


app = FastAPI()


@app.get("/")
def home():
    return {"message": "DeployAI test OK"}
    
