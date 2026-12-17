import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load full cleaned EV dataset
ev = pd.read_csv(
    "data/processed/india_ev_range_cleaned.csv"
)

# Load NASA dataset
nasa = pd.read_csv(
    "data/processed/NASA_combined.csv"
)

Path("data/processed/eda").mkdir(
    parents=True, exist_ok=True
)

# EV correlation
ev_columns = [
    "battery_capacity_kWh",
    "motor_power_kW",
    "vehicle_weight_kg",
    "motor_efficiency_pct",
    "avg_driving_speed_kmh",
    "ambient_temperature_C",
    "battery_age_years",
    "energy_consumption_kWh_per_km",
    "real_world_range_km"
]

ev_corr = ev[ev_columns].corr()

print("===== EV CORRELATION WITH RANGE =====")
print(
    ev_corr["real_world_range_km"]
    .sort_values(ascending=False)
)

plt.figure(figsize=(11, 8))
plt.imshow(ev_corr, cmap="coolwarm", vmin=-1, vmax=1)
plt.colorbar(label="Correlation")
plt.xticks(
    range(len(ev_columns)),
    ev_columns,
    rotation=90
)
plt.yticks(range(len(ev_columns)), ev_columns)
plt.title("India EV Feature Correlation")
plt.tight_layout()
plt.savefig("data/processed/eda/ev_correlation.png")
plt.close()

# NASA correlation
nasa_columns = [
    "cycle_number",
    "ambient_temperature",
    "voltage_mean",
    "current_mean",
    "temperature_mean",
    "duration_seconds",
    "soh_percent"
]

nasa_corr = nasa[nasa_columns].corr()

print("\n===== NASA CORRELATION WITH SOH =====")
print(
    nasa_corr["soh_percent"]
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 7))
plt.imshow(nasa_corr, cmap="coolwarm", vmin=-1, vmax=1)
plt.colorbar(label="Correlation")
plt.xticks(
    range(len(nasa_columns)),
    nasa_columns,
    rotation=90
)
plt.yticks(range(len(nasa_columns)), nasa_columns)
plt.title("NASA Battery Feature Correlation")
plt.tight_layout()
plt.savefig("data/processed/eda/nasa_correlation.png")
plt.close()

print("\nBoth correlation graphs saved successfully!")