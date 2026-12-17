import pandas as pd

from app.prediction_service import predict_ev_range

df = pd.read_csv("data/processed/final_ml/EV_Final_ML.csv")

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

valid_input = df.iloc[0][EV_FEATURES].to_dict()

print("===== EV RANGE VALIDATION TEST =====")

# Test 1: Valid input
try:
    result = predict_ev_range(valid_input)
    print("VALID INPUT: PASSED")
    print(f"Predicted range: {result} km")
except Exception as error:
    print("VALID INPUT: FAILED")
    print(error)

# Test 2: Missing feature
missing_input = valid_input.copy()
del missing_input["battery_capacity_kWh"]

try:
    predict_ev_range(missing_input)
    print("MISSING FEATURE TEST: FAILED")
except ValueError as error:
    print("MISSING FEATURE TEST: PASSED")
    print("Message:", error)

# Test 3: Non-numeric feature
invalid_input = valid_input.copy()
invalid_input["motor_power_kW"] = "invalid"

try:
    predict_ev_range(invalid_input)
    print("NON-NUMERIC TEST: FAILED")
except ValueError as error:
    print("NON-NUMERIC TEST: PASSED")
    print("Message:", error)

# Test 4: Infinite value
infinite_input = valid_input.copy()
infinite_input["battery_capacity_kWh"] = float("inf")

try:
    predict_ev_range(infinite_input)
    print("INFINITE VALUE TEST: FAILED")
except ValueError as error:
    print("INFINITE VALUE TEST: PASSED")
    print("Message:", error)

print("\nEV RANGE VALIDATION TEST COMPLETED.")