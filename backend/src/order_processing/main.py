from fastapi import FastAPI

app = FastAPI()

from .config import get_settings
from .routes import healthcheck

settings = get_settings()

app.include_router(healthcheck.router)

@app.get("/")
async def root():
    return {"message": "Hello World"}
