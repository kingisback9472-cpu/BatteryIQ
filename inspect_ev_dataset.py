import pandas as pd
from pathlib import Path

print("=" * 55)
print("       BATTERYIQ EV RANGE DATASET INSPECTOR")
print("=" * 55)

# Dataset location
file_path = Path("data/raw/india_ev_range.csv")

# Check whether the file exists
if not file_path.exists():
    raise FileNotFoundError(
        f"CSV file not found at: {file_path.resolve()}"
    )

# Load dataset
df = pd.read_csv(file_path)

# 1. Dataset dimensions
print("\n1. DATASET SIZE")
print("Total rows:", df.shape[0])
print("Total columns:", df.shape[1])

# 2. Column names
print("\n2. COLUMN NAMES")
for column in df.columns:
    print("-", column)

# 3. First five records
print("\n3. FIRST FIVE RECORDS")
print(df.head().to_string())

# 4. Data types
print("\n4. DATA TYPES")
print(df.dtypes.to_string())

# 5. Missing values
print("\n5. MISSING VALUES")
print(df.isnull().sum().to_string())

# 6. Duplicate records
print("\n6. DUPLICATE RECORDS")
print("Duplicates:", df.duplicated().sum())

# 7. Numerical statistics
print("\n7. NUMERICAL SUMMARY")
print(df.describe().round(2).to_string())

print("\n" + "=" * 55)
print("       DATASET INSPECTION COMPLETE")
print("=" * 55)