import pandas as pd

from app.prediction_service import predict_battery_soh

# Load one genuine NASA dataset record
data = pd.read_csv(
    "data/processed/final_ml/NASA_Final_ML.csv"
)

features = [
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

valid_input = data[features].iloc[0].to_dict()

print("===== NASA SOH VALIDATION TEST =====")

# Test 1: Valid input
try:
    result = predict_battery_soh(valid_input)
    print("VALID INPUT: PASSED")
    print("Predicted SOH:", result, "%")
except Exception as error:
    print("VALID INPUT: FAILED:", error)

# Test 2: Missing feature
try:
    invalid_input = valid_input.copy()
    invalid_input.pop("voltage_mean")
    predict_battery_soh(invalid_input)
    print("MISSING FEATURE TEST: FAILED")
except ValueError as error:
    print("MISSING FEATURE TEST: PASSED")
    print("Message:", error)

# Test 3: Non-numeric feature
try:
    invalid_input = valid_input.copy()
    invalid_input["cycle_number"] = "invalid"
    predict_battery_soh(invalid_input)
    print("NON-NUMERIC TEST: FAILED")
except ValueError as error:
    print("NON-NUMERIC TEST: PASSED")
    print("Message:", error)

# Test 4: Infinite value
try:
    invalid_input = valid_input.copy()
    invalid_input["cycle_number"] = float("inf")
    predict_battery_soh(invalid_input)
    print("INFINITE VALUE TEST: FAILED")
except ValueError as error:
    print("INFINITE VALUE TEST: PASSED")
    print("Message:", error)

print("\nNASA SOH VALIDATION TEST COMPLETED")