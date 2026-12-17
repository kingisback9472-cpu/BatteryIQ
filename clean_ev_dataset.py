import pandas as pd
from pathlib import Path

# Load original dataset
df = pd.read_csv("data/raw/india_ev_range.csv")

print("Starting cleaning process...")

# Remove duplicate rows
df = df.drop_duplicates()

# Remove rows with missing values
df = df.dropna()

# Keep only valid range and energy values
df = df[
    (df["real_world_range_km"] > 0) &
    (df["energy_consumption_kWh_per_km"] > 0)
]

# Create output folder
Path("data/processed").mkdir(
    parents=True, exist_ok=True
)

# Save cleaned dataset
df.to_csv(
    "data/processed/india_ev_range_cleaned.csv",
    index=False
)

print("\nCLEANING COMPLETED!")
print("Final shape:", df.shape)
print("Missing values:", df.isnull().sum().sum())
print("Duplicates:", df.duplicated().sum())
print("Saved: data/processed/india_ev_range_cleaned.csv")