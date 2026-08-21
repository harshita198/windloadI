# ==========================================
# DESIGN WIND SPEED
# ==========================================

def calculate_design_wind_speed(
    basic_wind_speed: float,
    k1: float,
    k2: float,
    k3: float
):

    return (
        basic_wind_speed
        * k1
        * k2
        * k3
    )


# ==========================================
# WIND PRESSURE
# ==========================================

def calculate_wind_pressure(vz: float):

    return 0.6 * (vz ** 2)


# ==========================================
# EXTERNAL PRESSURE
# ==========================================

def calculate_external_pressure(
    pz: float,
    cpe: float
):

    return pz * cpe


# ==========================================
# INTERNAL PRESSURE
# ==========================================

def calculate_internal_pressure(
    pz: float,
    cpi: float
):

    return pz * cpi


# ==========================================
# PRESSURE COEFFICIENT
# ==========================================

def calculate_pressure_coefficient(
    cpe: float,
    cpi: float
):

    return cpe + cpi


# ==========================================
# DESIGN WIND PRESSURE
# ==========================================

def calculate_design_wind_pressure(
    pz: float,
    cp: float
):

    return pz * cp