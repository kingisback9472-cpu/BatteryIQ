import pandas as pd

from app.prediction_service import (
    predict_battery_soh,
    predict_ev_range
)

print("===== BATTERYIQ PREDICTION TEST =====")

# Load actual NASA test data
nasa_data = pd.read_csv(
    "data/processed/final_ml/NASA_Final_ML.csv"
)

nasa_features = [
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

nasa_input = nasa_data[nasa_features].iloc[0].to_dict()

nasa_prediction = predict_battery_soh(nasa_input)

print("\nNASA SOH Prediction:", nasa_prediction, "%")


# Load actual EV test data
ev_data = pd.read_csv(
    "data/processed/final_ml/EV_Final_ML.csv"
)

ev_features = [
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

ev_input = ev_data[ev_features].iloc[0].to_dict()

ev_prediction = predict_ev_range(ev_input)

print("EV Range Prediction:", ev_prediction, "km")

print("\nBoth prediction tests completed successfully!")