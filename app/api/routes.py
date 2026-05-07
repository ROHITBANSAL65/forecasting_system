from fastapi import APIRouter
from pydantic import BaseModel
from app.services.forecast_service import generate_forecast

router = APIRouter()

class ForecastRequest(BaseModel):
    state: str
    weeks: int = 8

@router.post("/forecast")
def forecast(req: ForecastRequest):
    result = generate_forecast(req.state, req.weeks)
    return result

@router.get("/health")
def health():
    return {"status": "healthy"}