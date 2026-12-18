import numpy
from fastapi import FastAPI 
import os puis DATABASE_URL = os.environ["DATABASE_URL"]

app = FastAPI()


@app.get("/")
def home():
    return {"message": "DeployAI test OK"}
    
