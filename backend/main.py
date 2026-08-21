from fastapi import FastAPI

from backend.routers.wind import router as wind_router
from backend.routers.report import router as report_router


app = FastAPI(
    title="WindLoadAI API",
    description="Wind Load Calculation and Window Recommendation API",
    version="1.0.0"
)


app.include_router(wind_router)

app.include_router(report_router)


@app.get("/")
def home():

    return {
        "message": "WindLoadAI API is running",
        "status": "success"
    }