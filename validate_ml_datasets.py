import pandas as pd
from pathlib import Path

files = {
    "NASA": "data/processed/ml_ready/NASA_ML_ready.csv",
    "INDIA EV": "data/processed/ml_ready/India_EV_ML_ready.csv"
}

for name, path in files.items():

    print("\n==========================")
    print(name, "DATASET VALIDATION")
    print("==========================")

    if not Path(path).exists():
        print("ERROR: File not found:", path)
        continue

    df = pd.read_csv(path)

    print("Shape:", df.shape)
    print("Missing values:", df.isnull().sum().sum())
    print("Duplicate rows:", df.duplicated().sum())

    if name == "NASA":
        target = "soh_percent"
    else:
        target = "real_world_range_km"

    print("Target column exists:", target in df.columns)

    if target in df.columns:
        print("Target minimum:", df[target].min())
        print("Target maximum:", df[target].max())

print("\n===== VALIDATION COMPLETED =====")