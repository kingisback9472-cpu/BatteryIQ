import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load the EV dataset
file_path = Path("data/raw/india_ev_range.csv")
df = pd.read_csv(file_path)

print("BATTERYIQ - EV DATA VISUALIZATION")
print("Dataset shape:", df.shape)

# Create output folder
output_folder = Path("data/processed/eda")
output_folder.mkdir(parents=True, exist_ok=True)

# 1. Real-world range distribution
plt.figure(figsize=(10, 5))
df["real_world_range_km"].hist(bins=30)
plt.title("Distribution of Real-World EV Range")
plt.xlabel("Range (km)")
plt.ylabel("Number of vehicles")
plt.tight_layout()
plt.savefig(output_folder / "range_distribution.png")
plt.close()

# 2. Energy consumption distribution
# Energy Consumption Distribution

plt.figure(figsize=(10, 6))

plt.hist(
    df["energy_consumption_kWh_per_km"],
    bins=30,
    edgecolor="black"
)

plt.title("EV Energy Consumption Distribution")
plt.xlabel("Energy Consumption (kWh/km)")
plt.ylabel("Number of Vehicles")
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    "data/processed/eda/energy_consumption.png"
)

plt.close()

print("Energy consumption graph created successfully!")

# 3. Range by vehicle make
range_by_make = (
    df.groupby("make")["real_world_range_km"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(12, 6))
range_by_make.plot(kind="bar")
plt.title("Average Real-World Range by EV Manufacturer")
plt.xlabel("Manufacturer")
plt.ylabel("Average range (km)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(output_folder / "range_by_make.png")
plt.close()

# 4. Identify unusually high range records
print("\nTOP 10 HIGHEST RANGE RECORDS")
print(
    df.nlargest(10, "real_world_range_km")[
        ["make", "model", "real_world_range_km"]
    ].to_string(index=False)
)

print("\nVISUALIZATION COMPLETE")
print("Graphs saved inside:", output_folder)