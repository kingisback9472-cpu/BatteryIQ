import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load India EV dataset
df = pd.read_csv(
    "data/processed/india_ev_range_cleaned.csv"
)

# Create graph folder
Path("data/processed/eda").mkdir(
    parents=True, exist_ok=True
)

print("===== INDIA EV RANGE ANALYSIS =====")

# Range statistics
print("\nReal-world range statistics:")
print(df["real_world_range_km"].describe())

# 1. Range distribution
plt.figure(figsize=(9, 5))

plt.hist(
    df["real_world_range_km"],
    bins=30,
    edgecolor="black"
)

plt.title("Distribution of Real-World EV Range")
plt.xlabel("Real-World Range (km)")
plt.ylabel("Number of Vehicles")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig(
    "data/processed/eda/ev_range_distribution.png"
)
plt.close()

# 2. Battery capacity vs range
plt.figure(figsize=(9, 5))

plt.scatter(
    df["battery_capacity_kWh"],
    df["real_world_range_km"],
    alpha=0.4
)

plt.title("Battery Capacity vs Real-World Range")
plt.xlabel("Battery Capacity (kWh)")
plt.ylabel("Real-World Range (km)")
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "data/processed/eda/battery_capacity_vs_range.png"
)
plt.close()

# 3. Driving speed vs range
plt.figure(figsize=(9, 5))

plt.scatter(
    df["avg_driving_speed_kmh"],
    df["real_world_range_km"],
    alpha=0.4
)

plt.title("Driving Speed vs Real-World Range")
plt.xlabel("Average Driving Speed (km/h)")
plt.ylabel("Real-World Range (km)")
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "data/processed/eda/driving_speed_vs_range.png"
)
plt.close()

# 4. Energy consumption vs range
plt.figure(figsize=(9, 5))

plt.scatter(
    df["energy_consumption_kWh_per_km"],
    df["real_world_range_km"],
    alpha=0.4
)

plt.title("Energy Consumption vs Real-World Range")
plt.xlabel("Energy Consumption (kWh/km)")
plt.ylabel("Real-World Range (km)")
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "data/processed/eda/energy_vs_range.png"
)
plt.close()

print("\nAll 4 EV analysis graphs saved!")
print("EV range analysis completed!")