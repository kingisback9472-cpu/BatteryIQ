from run import app

client = app.test_client()

print("\n===== BATTERYIQ SUCCESSFUL API TEST =====")

# NASA Battery SOH input
nasa_data = {
    "cycle_number": 2,
    "voltage_mean": 3.57,
    "duration_seconds": 3690.23,
    "current_mean": -1.52,
    "temperature_mean": 30.76,
    "temperature_max": 36.98,
    "measurement_count": 179,
    "current_max": 0.01,
    "voltage_max": 4.23,
    "current_min": -1.99,
    "voltage_min": 2.70,
    "temperature_difference": 6.03,
    "voltage_difference": 1.49
}

response = client.post(
    "/api/predict/soh",
    json=nasa_data
)

print("\nNASA SOH API:")
print("Status Code:", response.status_code)
print("Response:", response.get_json())

assert response.status_code == 200
assert response.get_json()["success"] is True
assert "predicted_soh" in response.get_json()
assert "health_status" in response.get_json()


# EV Range input
ev_data = {
    "battery_capacity_kWh": 40,
    "motor_power_kW": 100,
    "vehicle_weight_kg": 1500,
    "drag_coefficient_Cd": 0.29,
    "frontal_area_m2": 2.2,
    "rolling_resistance_Cr": 0.01,
    "motor_efficiency_pct": 92,
    "avg_driving_speed_kmh": 45,
    "ambient_temperature_C": 25,
    "ac_usage": 1,
    "terrain_type": 1,
    "traffic_condition": 1,
    "driving_style": 1,
    "passengers": 2,
    "battery_age_years": 1,
    "tyre_pressure_deviation_psi": 0,
    "city_road_type": "Kolkata"
}

response = client.post(
    "/api/predict/range",
    json=ev_data
)

print("\nEV Range API:")
print("Status Code:", response.status_code)
print("Response:", response.get_json())

assert response.status_code == 200
assert response.get_json()["success"] is True
assert "predicted_range_km" in response.get_json()
assert "range_category" in response.get_json()

print("\nSUCCESSFUL API TESTS PASSED!")