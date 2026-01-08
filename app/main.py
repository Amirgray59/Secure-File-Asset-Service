from fastapi import FastAPI
from pydantic import BaseModel

class UserSchema(BaseModel) : 
    username:str 
    password:str 

app = FastAPI()

@app.get("/") 
def home() : 
    return {"detail": "welcome"}

@app.post("/")
def get(user: UserSchema) : 
    return user

    