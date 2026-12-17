from app.prediction_service import get_ev_range_category

print("===== EV RANGE CATEGORY TEST =====")

test_cases = {
    450: "Excellent",
    350: "Very Good",
    250: "Good",
    150: "Moderate",
    75: "Limited"
}

for range_km, expected in test_cases.items():
    result = get_ev_range_category(range_km)

    if result == expected:
        print(f"{range_km} km: {result} - PASSED")
    else:
        print(
            f"{range_km} km: FAILED "
            f"(Expected {expected}, Got {result})"
        )

print("\nEV RANGE CATEGORY TEST COMPLETED.")