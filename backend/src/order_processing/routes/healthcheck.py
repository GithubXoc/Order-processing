from fastapi import APIRouter, Request, Response, Depends
from typing import Annotated
from ..config import get_settings, Settings

router = APIRouter()

@router.get("/healthcheck")
async def healthcheck(request: Request, response: Response, settings: Annotated[Settings, Depends(get_settings)]):
    return {"status": "ok"}