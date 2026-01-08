from fastapi import FastAPI
from pydantic import BaseModel

from app.assets.router import router as asset_router
from app.core.errors import register_exception_handlers

class UserSchema(BaseModel) : 
    username:str 
    password:str 

app = FastAPI()

register_exception_handlers(app)

app.include_router(asset_router)

    