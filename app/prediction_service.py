import math
import pandas as pd

from app.model_loader import load_nasa_model, load_ev_model


# Load trained models
nasa_model = load_nasa_model()
ev_model = load_ev_model()


# NASA Battery SOH features
NASA_FEATURES = [
    "cycle_number",
    "voltage_mean",
    "duration_seconds",
    "current_mean",
    "temperature_mean",
    "temperature_max",
    "measurement_count",
    "current_max",
    "voltage_max",
    "current_min",
    "voltage_min",
    "temperature_difference",
    "voltage_difference"
]


# EV Range features
EV_FEATURES = [
    "battery_capacity_kWh",
    "motor_power_kW",
    "vehicle_weight_kg",
    "drag_coefficient_Cd",
    "frontal_area_m2",
    "rolling_resistance_Cr",
    "motor_efficiency_pct",
    "avg_driving_speed_kmh",
    "ambient_temperature_C",
    "ac_usage",
    "terrain_type",
    "traffic_condition",
    "driving_style",
    "passengers",
    "battery_age_years",
    "tyre_pressure_deviation_psi",
    "city_road_type"
]


# Categorical EV features
EV_CATEGORICAL_FEATURES = [
    "city_road_type"
]

EV_CODED_CATEGORICAL_FEATURES = [
    "terrain_type",
    "traffic_condition",
    "driving_style"
]

def predict_battery_soh(input_data):
    """
    Predict battery State of Health using NASA model.
    """

    if not isinstance(input_data, dict):
        raise ValueError("NASA input must be a dictionary.")

    missing = [
        feature for feature in NASA_FEATURES
        if feature not in input_data
    ]

    if missing:
        raise ValueError(f"Missing NASA features: {missing}")

    try:
        values = {
            feature: float(input_data[feature])
            for feature in NASA_FEATURES
        }
    except (TypeError, ValueError):
        raise ValueError("All NASA features must be numeric.")

    if not all(math.isfinite(value) for value in values.values()):
        raise ValueError(
            "NASA features must contain finite numbers."
        )

    input_df = pd.DataFrame(
        [values],
        columns=NASA_FEATURES
    )

    prediction = float(nasa_model.predict(input_df)[0])

    if not math.isfinite(prediction) or not 0 <= prediction <= 100:
        raise ValueError(
            "Model returned an invalid SOH prediction."
        )

    return round(prediction, 2)


def predict_ev_range(input_data):
    values = {}    

    for feature in EV_FEATURES:
        value = input_data[feature]

        if feature in EV_CATEGORICAL_FEATURES:

            if not isinstance(value, str) or not value.strip():
                raise ValueError(
                    f"EV feature '{feature}' must be a non-empty string."
                )

            values[feature] = value.strip()

        else:

            try:
                number = float(value)

            except (TypeError, ValueError):
                raise ValueError(
                    f"EV feature '{feature}' must be numeric."
                )

            if not math.isfinite(number):
                raise ValueError(
                    f"EV feature '{feature}' must be finite."
                )

            if (
                feature in EV_CODED_CATEGORICAL_FEATURES
                and number not in (0, 1, 2)
            ):
                raise ValueError(
                    f"EV feature '{feature}' must be 0, 1, or 2."
                )

            values[feature] = number

    input_df = pd.DataFrame(
        [values],
        columns=EV_FEATURES
    )

    prediction = float(ev_model.predict(input_df)[0])

    if not math.isfinite(prediction) or prediction < 0:
        raise ValueError(
            "Model returned an invalid EV range prediction."
        )

    return round(prediction, 2)


def get_battery_health_status(soh):
    """
    Convert SOH percentage into a battery health status.
    """

    if not isinstance(soh, (int, float)):
        raise ValueError("SOH must be numeric.")

    if not math.isfinite(soh) or not 0 <= soh <= 100:
        raise ValueError("SOH must be between 0 and 100.")

    if soh >= 90:
        return "Excellent"
    elif soh >= 80:
        return "Good"
    elif soh >= 70:
        return "Fair"
    elif soh >= 60:
        return "Poor"
    else:
        return "Critical"


def get_ev_range_category(range_km):
    """
    Categorize predicted EV driving range.
    """

    if not isinstance(range_km, (int, float)):
        raise ValueError("EV range must be numeric.")

    if not math.isfinite(range_km) or range_km < 0:
        raise ValueError(
            "EV range must be a non-negative finite number."
        )

    if range_km >= 400:
        return "Excellent"
    elif range_km >= 300:
        return "Very Good"
    elif range_km >= 200:
        return "Good"
    elif range_km >= 100:
        return "Moderate"
    else:
        return "Limited"