import pandas as pd
import numpy as np

# Load engineered datasets
ev_df = pd.read_csv(
    "data/processed/feature_engineered/EV_feature_engineered_initial.csv"
)

nasa_df = pd.read_csv(
    "data/processed/feature_engineered/NASA_feature_engineered_initial.csv"
)


def validate_dataset(df, name):
    print("\n" + "=" * 50)
    print(f"VALIDATING: {name}")
    print("=" * 50)

    print("Rows and columns:", df.shape)

    # Missing values
    print("\nMissing values:", df.isnull().sum().sum())

    # Duplicate rows
    print("Duplicate rows:", df.duplicated().sum())

    # Infinite values
    numeric_df = df.select_dtypes(include=np.number)
    infinite_count = np.isinf(numeric_df).sum().sum()

    print("Infinite values:", infinite_count)

    # Check engineered features
    print("\nEngineered feature statistics:")

    if name == "EV DATASET":
        features = [
            "battery_capacity_per_100kg",
            "motor_power_to_weight"
        ]
    else:
        features = [
            "temperature_difference",
            "voltage_difference"
        ]

    print(numeric_df[features].describe())

    # Check target availability
    if name == "EV DATASET":
        target = "real_world_range_km"
    else:
        target = "soh_percent"

    print("\nTarget column exists:", target in df.columns)


# Validate both datasets
validate_dataset(ev_df, "EV DATASET")
validate_dataset(nasa_df, "NASA DATASET")

print("\n===== FEATURE VALIDATION FINISHED =====")
