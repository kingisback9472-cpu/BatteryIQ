from pathlib import Path
import pandas as pd
import numpy as np

print("====================================")
print("       BATTERYIQ DATA VALIDATOR")
print("====================================")

file_path = Path("data/processed/B0005_processed.csv")

if not file_path.exists():
    raise FileNotFoundError(
        f"CSV not found: {file_path.resolve()}"
    )

# Read the processed dataset
df = pd.read_csv(file_path)

print("\n1. DATASET INFORMATION")
print("Rows:", len(df))
print("Columns:", len(df.columns))
print("Column names:", list(df.columns))

# Check missing values
print("\n2. MISSING VALUES")
print(df.isnull().sum())

# Check duplicate rows
print("\n3. DUPLICATE ROWS")
print("Duplicate rows:", df.duplicated().sum())

# Check capacity
print("\n4. CAPACITY CHECK")
print("Minimum capacity:", df["capacity_ah"].min())
print("Maximum capacity:", df["capacity_ah"].max())
print("All capacities positive:",
      (df["capacity_ah"].dropna() > 0).all())

# Check SOH
print("\n5. SOH CHECK")
print("Minimum SOH:", df["soh_percent"].min())
print("Maximum SOH:", df["soh_percent"].max())
print("SOH values finite:",
      np.isfinite(df["soh_percent"].dropna()).all())

# Check measurement columns
measurement_columns = [
    "voltage_mean",
    "current_mean",
    "temperature_mean",
    "duration_seconds"
]

print("\n6. MEASUREMENT CHECK")

for column in measurement_columns:
    print(
        column,
        "->",
        "Available" if column in df.columns else "MISSING"
    )

# Display a summary
print("\n7. DATASET SUMMARY")
print(df.describe().round(3).to_string())

print("\n====================================")
print("       VALIDATION FINISHED")
print("====================================")