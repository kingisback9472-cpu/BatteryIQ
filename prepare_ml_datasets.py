import pandas as pd
from pathlib import Path

# Create output folder
Path("data/processed/ml_ready").mkdir(
    parents=True, exist_ok=True
)

# =================================
# 1. NASA BATTERY DATASET
# =================================

nasa = pd.read_csv(
    "data/processed/NASA_combined.csv"
)

nasa_features = [
    "battery_id",
    "cycle_number",
    "ambient_temperature",
    "voltage_mean",
    "voltage_min",
    "voltage_max",
    "current_mean",
    "current_min",
    "current_max",
    "temperature_mean",
    "temperature_max",
    "duration_seconds",
    "measurement_count"
]

nasa_target = "soh_percent"

nasa_ml = nasa[nasa_features + [nasa_target]].copy()

nasa_ml.to_csv(
    "data/processed/ml_ready/NASA_ML_ready.csv",
    index=False
)

# =================================
# 2. INDIA EV RANGE DATASET
# =================================

ev = pd.read_csv(
    "data/processed/india_ev_range_cleaned.csv"
)

ev_features = [
    "make",
    "model",
    "variant",
    "battery_capacity_kWh",
    "motor_power_kW",
    "vehicle_weight_kg",
    "drag_coefficient_Cd",
    "frontal_area_m2",
    "rolling_resistance_Cr",
    "motor_efficiency_pct",
    "ARAI_certified_range_km",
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

ev_target = "real_world_range_km"

ev_ml = ev[ev_features + [ev_target]].copy()

ev_ml.to_csv(
    "data/processed/ml_ready/India_EV_ML_ready.csv",
    index=False
)

print("ML-READY DATASETS CREATED SUCCESSFULLY!")

print("\nNASA dataset:", nasa_ml.shape)
print("EV dataset:", ev_ml.shape)