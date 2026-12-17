from app.prediction_service import get_battery_health_status

print("===== BATTERY HEALTH STATUS TEST =====")

test_cases = {
    95: "Excellent",
    85: "Good",
    75: "Fair",
    65: "Poor",
    55: "Critical"
}

for soh, expected in test_cases.items():
    result = get_battery_health_status(soh)

    if result == expected:
        print(f"{soh}%: {result} - PASSED")
    else:
        print(f"{soh}%: FAILED (Expected {expected})")

print("\nBATTERY HEALTH STATUS TEST COMPLETED.")