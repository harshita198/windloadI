from backend.models.wind_input import WindInput
from backend.models.wind_output import WindOutput

from backend.utils.formula import (
    calculate_design_wind_speed,
    calculate_wind_pressure,
    calculate_external_pressure,
    calculate_internal_pressure,
    calculate_pressure_coefficient,
    calculate_design_wind_pressure
)


# =========================================================
# WIND LOAD CALCULATION
# =========================================================

def calculate_wind_load(data: WindInput):

    # 1. Design Wind Speed
    vz = calculate_design_wind_speed(
        data.basic_wind_speed,
        data.k1,
        data.k2,
        data.k3
    )

    # 2. Wind Pressure
    pz = calculate_wind_pressure(vz)

    # 3. External Pressure
    external_pressure = calculate_external_pressure(
        pz,
        data.cpe
    )

    # 4. Internal Pressure
    internal_pressure = calculate_internal_pressure(
        pz,
        data.cpi
    )

    # 5. Pressure Coefficient
    cp = calculate_pressure_coefficient(
        data.cpe,
        data.cpi
    )

    # 6. Design Wind Pressure
    design_pressure = calculate_design_wind_pressure(
        pz,
        cp
    )

    # Return complete result
    return WindOutput(

        client_name=data.client_name,

        location=data.location,

        floors=data.floors,

        basic_wind_speed=data.basic_wind_speed,

        k1=data.k1,

        k2=data.k2,

        k3=data.k3,

        cpe=data.cpe,

        cpi=data.cpi,

        design_wind_speed=round(vz, 2),

        wind_pressure=round(pz, 2),

        external_pressure=round(
            external_pressure,
            2
        ),

        internal_pressure=round(
            internal_pressure,
            2
        ),

        pressure_coefficient=round(
            cp,
            2
        ),

        design_wind_pressure=round(
            design_pressure,
            2
        )
    )


# =========================================================
# WINDOW + GLASS RECOMMENDATION
# =========================================================

def get_window_recommendation(wind_pressure: float):

    # -----------------------------------------------------
    # BELOW 1000 Pa
    # -----------------------------------------------------

    if wind_pressure < 1000:

        return {
            "wind_pressure": wind_pressure,
            "unit": "Pa",
            "pressure_category": "Low",

            "recommended_window_type": "Sliding",

            "recommended_glass_type": "Toughened",

            "reason": (
                "Lower design wind pressure. Sliding window with "
                "toughened glass can be considered, subject to "
                "window size, glass thickness and system verification."
            )
        }

    # -----------------------------------------------------
    # 1000 TO BELOW 1500 Pa
    # -----------------------------------------------------

    elif wind_pressure < 1500:

        return {
            "wind_pressure": wind_pressure,
            "unit": "Pa",
            "pressure_category": "Medium",

            "recommended_window_type": "Casement",

            "recommended_glass_type": "Toughened",

            "reason": (
                "Medium design wind pressure. Casement window with "
                "toughened glass can be considered, subject to "
                "profile, reinforcement, hardware and glass verification."
            )
        }

    # -----------------------------------------------------
    # 1500 TO BELOW 2000 Pa
    # -----------------------------------------------------

    elif wind_pressure < 2000:

        return {
            "wind_pressure": wind_pressure,
            "unit": "Pa",
            "pressure_category": "High",

            "recommended_window_type": "Tilt & Turn",

            "recommended_glass_type": "Laminated",

            "reason": (
                "Higher design wind pressure. Tilt & Turn with "
                "laminated glass can be considered, subject to "
                "complete system and structural verification."
            )
        }

    # -----------------------------------------------------
    # 2000 TO 2500 Pa
    # -----------------------------------------------------

    elif wind_pressure <= 2500:

        return {
            "wind_pressure": wind_pressure,
            "unit": "Pa",
            "pressure_category": "Very High",

            "recommended_window_type": "Fixed",

            "recommended_glass_type": "Toughened Laminated",

            "reason": (
                "Very high design wind pressure. Fixed glazing with "
                "toughened laminated glass is recommended as a candidate. "
                "Final glass thickness and framing system require "
                "engineering verification."
            )
        }

    # -----------------------------------------------------
    # ABOVE 2500 Pa
    # -----------------------------------------------------

    else:

        return {
            "wind_pressure": wind_pressure,
            "unit": "Pa",
            "pressure_category": "Extreme",

            "recommended_window_type": "Fixed",

            "recommended_glass_type": "Toughened Laminated",

            "reason": (
                "Design wind pressure exceeds 2500 Pa. Fixed glazing "
                "with toughened laminated glass may be considered as "
                "a candidate, but project-specific glass thickness, "
                "pane dimensions, support conditions and framing system "
                "must be verified."
            )
        }