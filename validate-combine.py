from pathlib import Path
import pandas as pd
import numpy as np

print("======================================")
print("   BATTERYIQ COMBINED DATA VALIDATOR")
print("======================================")

file_path = Path("data/processed/NASA_combined.csv")

if not file_path.exists():
    raise FileNotFoundError(
        f"Dataset not found: {file_path.resolve()}"
    )

df = pd.read_csv(file_path)

# 1. Dataset overview
print("\n1. DATASET OVERVIEW")
print("Total rows:", len(df))
print("Total columns:", len(df.columns))
print("Columns:", list(df.columns))

# 2. Battery distribution
print("\n2. BATTERY DISTRIBUTION")
print(df["battery_id"].value_counts().to_string())

# 3. Missing values
print("\n3. MISSING VALUES")
print(df.isnull().sum().to_string())

# 4. Duplicate cycles
print("\n4. DUPLICATE CYCLE CHECK")
duplicates = df.duplicated(
    subset=["battery_id", "cycle_number"]
).sum()

print("Duplicate battery cycles:", duplicates)

# 5. Capacity check
print("\n5. CAPACITY CHECK")
print("Minimum capacity:", df["capacity_ah"].min())
print("Maximum capacity:", df["capacity_ah"].max())

print(
    "All available capacities positive:",
    (df["capacity_ah"].dropna() > 0).all()
)

# 6. SOH check
print("\n6. SOH CHECK")
print("Minimum SOH:", df["soh_percent"].min())
print("Maximum SOH:", df["soh_percent"].max())

print(
    "All available SOH values finite:",
    np.isfinite(df["soh_percent"].dropna()).all()
)

# 7. SOH summary by battery
print("\n7. SOH BY BATTERY")
print(
    df.groupby("battery_id")["soh_percent"]
    .agg(["count", "min", "max", "mean"])
    .round(2)
    .to_string()
)

# 8. Final dataset summary
print("\n8. NUMERICAL SUMMARY")
print(df.describe().round(3).to_string())

print("\n======================================")
print("       VALIDATION FINISHED")
print("======================================")