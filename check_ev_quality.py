import pandas as pd
from pathlib import Path

# 1. Locate the EV dataset
file_path = Path("data/raw/india_ev_range.csv")

print("\n========== BATTERYIQ EV DATA QUALITY CHECK ==========\n")

# 2. Load dataset
if not file_path.exists():
    print("ERROR: Dataset file not found!")
    print("Expected location:", file_path.resolve())
    raise SystemExit

df = pd.read_csv(file_path)

# 3. Basic information
print("1. DATASET OVERVIEW")
print("Total rows:", len(df))
print("Total columns:", len(df.columns))

print("\n2. COLUMN NAMES")
for column in df.columns:
    print("-", column)

# 4. Missing values
print("\n3. MISSING VALUES")
missing = df.isnull().sum()
print(missing[missing > 0] if missing.sum() > 0 else "No missing values!")

# 5. Duplicate records
print("\n4. DUPLICATE RECORDS")
print("Duplicates:", df.duplicated().sum())

# 6. Numeric summary
print("\n5. NUMERIC DATA SUMMARY")
print(df.describe().round(2).to_string())

# 7. Check important columns
important_columns = [
    "battery_capacity_kwh",
    "battery_capacity_kwh_new",
    "battery_age_years",
    "energy_consumption_kwh_per_km",
    "real_world_range_km"
]

print("\n6. IMPORTANT COLUMN CHECK")

for column in important_columns:
    if column in df.columns:
        print(f"\n{column}")
        print("Minimum:", df[column].min())
        print("Maximum:", df[column].max())
        print("Missing:", df[column].isnull().sum())
    else:
        print(f"\nWARNING: {column} not found!")

# 8. Check invalid negative values
print("\n7. NEGATIVE VALUE CHECK")

numeric_df = df.select_dtypes(include="number")
negative_counts = (numeric_df < 0).sum()
negative_counts = negative_counts[negative_counts > 0]

print(negative_counts if not negative_counts.empty else "No negative numeric values!")

# 9. Target column check
print("\n8. RANGE TARGET CHECK")

if "real_world_range_km" in df.columns:
    target = df["real_world_range_km"]
    print("Valid range records:", target.notna().sum())
    print("Zero or negative range values:", (target <= 0).sum())
else:
    print("Range target column missing!")

print("\n========== QUALITY CHECK COMPLETE ==========\n")