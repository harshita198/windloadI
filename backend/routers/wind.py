from fastapi import APIRouter
from backend.models.wind import WindInput, WindOutput   
from backend.services.wind_services import calculate_wind_load

router = APIRouter(
    prefix="/wind",
    tags=["Wind Load"]
)

@router.post(
    "/calculate",
    response_model=WindOutput
)

def calculate_wind(data: WindInput):

    result = calculate_wind_load(data)

    return result

@router.post(
    "/pressure",
    response_model=WindOutput
)

def calculate_wind(data: WindInput):

    result = calculate_wind_load(data)

    return result

