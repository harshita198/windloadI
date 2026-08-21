from pydantic import BaseModel

class WindOutput(BaseModel):

    client_name: str
    location: str
    floors: int
    basic_wind_speed: float
    k1: float
    k2: float
    k3: float
    cpe: float
    cpi: float
    design_wind_speed: float
    wind_pressure: float
    external_pressure: float
    internal_pressure: float
    pressure_coefficient: float
    design_wind_pressure: float