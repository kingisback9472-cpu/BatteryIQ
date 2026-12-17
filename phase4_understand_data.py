import pandas as pd

# Load NASA dataset
nasa = pd.read_csv(
    "data/processed/ml_ready/NASA_ML_ready.csv"
)

# Load India EV dataset
ev = pd.read_csv(
    "data/processed/ml_ready/India_EV_ML_ready.csv"
)

print("\n========== NASA BATTERY DATA ==========")

print("\nFirst 5 records:")
print(nasa.head())

print("\nStatistical summary:")
print(nasa.describe())

print("\n========== INDIA EV DATA ==========")

print("\nFirst 5 records:")
print(ev.head())

print("\nStatistical summary:")
print(ev.describe())

print("\n========== DATA TYPES ==========")

print("\nNASA:")
print(nasa.dtypes)

print("\nIndia EV:")
print(ev.dtypes)

print("\nPHASE 4 STEP 1 INSPECTION COMPLETED!")