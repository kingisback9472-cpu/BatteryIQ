import pandas as pd

file_path = "data/processed/final_ml/EV_Final_ML.csv"

df = pd.read_csv(file_path)

print("===== BATTERYIQ EV FEATURE INSPECTION =====")

print("\nDataset shape:")
print(df.shape)

print("\nColumn names and data types:")
print(df.dtypes)

print("\nNumeric feature statistics:")
print(df.describe().round(2).to_string())

categorical_columns = [
    "terrain_type",
    "traffic_condition",
    "driving_style",
    "city_road_type"
]

print("\nCategorical feature values:")

for column in categorical_columns:
    print(f"\n{column}:")
    print(df[column].unique())

print("\nEV FEATURE INSPECTION COMPLETED.")