import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load NASA dataset
df = pd.read_csv(
    "data/processed/ml_ready/NASA_ML_ready.csv"
)

# Create graph folder
Path("data/processed/eda").mkdir(
    parents=True, exist_ok=True
)

# Sort battery cycles
df = df.sort_values(
    ["battery_id", "cycle_number"]
)

# Display battery health statistics
print("===== NASA BATTERY HEALTH ANALYSIS =====")

print("\nSOH Statistics:")
print(df["soh_percent"].describe())

print("\nBattery-wise SOH:")
print(
    df.groupby("battery_id")["soh_percent"]
    .agg(["min", "max", "mean", "count"])
)

# Plot SOH against cycle number
plt.figure(figsize=(10, 6))

for battery in df["battery_id"].unique():

    battery_data = df[
        df["battery_id"] == battery
    ]

    plt.plot(
        battery_data["cycle_number"],
        battery_data["soh_percent"],
        marker="o",
        markersize=3,
        label=battery
    )

plt.title("Battery Health Degradation Across Cycles")
plt.xlabel("Cycle Number")
plt.ylabel("State of Health (SOH %)")
plt.legend(title="Battery ID")
plt.grid(alpha=0.3)

plt.tight_layout()

plt.savefig(
    "data/processed/eda/nasa_soh_analysis.png"
)

plt.close()

print("\nGraph saved successfully!")
print("NASA analysis completed!")