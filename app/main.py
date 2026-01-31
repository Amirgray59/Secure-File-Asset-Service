from fastapi import FastAPI
from pydantic import BaseModel

from app.assets.router import router as asset_router
from app.core.errors import register_exception_handlers

from fastapi.staticfiles import StaticFiles 

app = FastAPI()

app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static"
)

register_exception_handlers(app)

app.include_router(asset_router)

    