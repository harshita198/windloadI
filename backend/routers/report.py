from fastapi import APIRouter
from pydantic import BaseModel

from backend.services.wind_services import (
    get_window_recommendation
)


router = APIRouter(
    prefix="/report",
    tags=["Reports"]
)


# =========================================================
# INPUT MODEL
# =========================================================

class WindowInput(BaseModel):

    wind_pressure: float


# =========================================================
# REPORT HOME
# =========================================================

@router.get("/")
def report_home():

    return {
        "message": "Report API is working",
        "status": "success"
    }


# =========================================================
# GENERATE REPORT
# =========================================================

@router.get("/generate")
def generate_report():

    return {
        "message": "Report generation API is ready",
        "status": "success"
    }


# =========================================================
# WINDOW SUGGESTION
# =========================================================

@router.post("/window-suggestions")
def window_suggestions(data: WindowInput):

    result = get_window_recommendation(
        data.wind_pressure
    )

    return result