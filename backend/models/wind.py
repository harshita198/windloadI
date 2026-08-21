from pydantic import BaseModel


class WindInput(BaseModel):

    client_name: str

    location: str

    floors: int

    basic_wind_speed: float

    k1: float

    k2: float

    k3: float

    cpe: float

    cpi: float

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