import pandas as pd
from pathlib import Path

# =====================================
# 1. CREATE OUTPUT FOLDER
# =====================================

output_folder = Path("data/processed/final_ml")
output_folder.mkdir(parents=True, exist_ok=True)


# =====================================
# 2. LOAD ENGINEERED DATASETS
# =====================================

ev_df = pd.read_csv(
    "data/processed/feature_engineered/EV_feature_engineered_initial.csv"
)

nasa_df = pd.read_csv(
    "data/processed/feature_engineered/NASA_feature_engineered_initial.csv"
)


# =====================================
# 3. SELECT NASA FEATURES
# =====================================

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

nasa_target = "soh_percent"

# Keep only selected features and target
nasa_final = nasa_df[
    nasa_features + [nasa_target]
].copy()


# =====================================
# 4. SELECT EV FEATURES
# =====================================

ev_features = [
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
    "city_road_type",
    "battery_capacity_per_100kg",
    "motor_power_to_weight"
]

ev_target = "real_world_range_km"

# Keep only selected features and target
ev_final = ev_df[
    ev_features + [ev_target]
].copy()


# =====================================
# 5. SAVE FINAL DATASETS
# =====================================

nasa_final.to_csv(
    output_folder / "NASA_Final_ML.csv",
    index=False
)

ev_final.to_csv(
    output_folder / "EV_Final_ML.csv",
    index=False
)


# =====================================
# 6. VALIDATE FINAL DATASETS
# =====================================

def validate_final_data(df, name, target):

    print("\n" + "=" * 45)
    print(name)
    print("=" * 45)

    print("Dataset shape:", df.shape)
    print("Missing values:", df.isnull().sum().sum())
    print("Duplicate rows:", df.duplicated().sum())
    print("Target exists:", target in df.columns)

    print("\nSelected columns:")
    print(df.columns.tolist())


validate_final_data(
    nasa_final,
    "NASA FINAL DATASET",
    nasa_target
)

validate_final_data(
    ev_final,
    "EV FINAL DATASET",
    ev_target
)

print("\n=====================================")
print("PHASE 4 FINAL DATA PREPARATION DONE!")
print("=====================================")