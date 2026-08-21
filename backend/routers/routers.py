# ==========================================
# ROUTER
# ==========================================
from fastapi import APIRouter
from backend.models.window import WindowInput
router = APIRouter(
    prefix="/report",
    tags=["Reports"]
)


# ==========================================
# INPUT MODEL
# ==========================================


# ==========================================
# REPORT HOME API
# ==========================================

@router.get("/")
def report_home():

    return {
        "message": "Report API is working",
        "status": "success"
    }


# ==========================================
# REPORT GENERATE API
# ==========================================

@router.get("/generate")
def generate_report():

    return {
        "message": "Report generation API is ready",
        "status": "success"
    }


# ==========================================
# WINDOW SUGGESTION API
# ==========================================

@router.post("/window-suggestions")
def window_suggestions(data: WindowInput):

    wind_pressure = data.wind_pressure
    

    recommendations = [

        {
            "window_type": "Fixed",
            "status": "Preferred Candidate",
            "wind_pressure": wind_pressure,
            "reason": (
                "Fixed glazing has no opening sash and can be considered "
                "for high-pressure applications, subject to system and "
                "glass verification."
            )
        },

        {
            "window_type": "Casement",
            "status": "Candidate - Engineering Verification Required",
            "wind_pressure": wind_pressure,
            "reason": (
                "Casement system can be considered, but profile, "
                "reinforcement, hardware and sash dimensions must be "
                "checked for the design pressure."
            )
        },

        {
            "window_type": "Tilt & Turn",
            "status": "Candidate - Engineering Verification Required",
            "wind_pressure": wind_pressure,
            "reason": (
                "Tilt & turn can be considered where the complete "
                "hardware, profile, reinforcement and sash system is "
                "rated for the design pressure."
            )
        },

        {
            "window_type": "Sliding",
            "status": "Candidate - Engineering Verification Required",
            "wind_pressure": wind_pressure,
            "reason": (
                "Sliding systems require particular attention to sash, "
                "track, interlock, rollers, profile and reinforcement "
                "under high wind pressure."
            )
        }

    ]

    return {

        "design_wind_pressure": wind_pressure,

        "unit": "Pa",

        "pressure_category": "High",

        "recommended_window_types": recommendations
    }