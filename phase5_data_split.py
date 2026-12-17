import pandas as pd
from sklearn.model_selection import train_test_split
from pathlib import Path

# Load final datasets
nasa_df = pd.read_csv(
    "data/processed/final_ml/NASA_Final_ML.csv"
)

ev_df = pd.read_csv(
    "data/processed/final_ml/EV_Final_ML.csv"
)

# NASA: Separate input features and target
X_nasa = nasa_df.drop(columns=["soh_percent"])
y_nasa = nasa_df["soh_percent"]

# EV: Separate input features and target
X_ev = ev_df.drop(columns=["real_world_range_km"])
y_ev = ev_df["real_world_range_km"]

# Split NASA dataset
X_train_nasa, X_test_nasa, y_train_nasa, y_test_nasa = (
    train_test_split(
        X_nasa,
        y_nasa,
        test_size=0.2,
        random_state=42
    )
)

# Split EV dataset
X_train_ev, X_test_ev, y_train_ev, y_test_ev = (
    train_test_split(
        X_ev,
        y_ev,
        test_size=0.2,
        random_state=42
    )
)

# Display results
print("===== NASA DATA SPLIT =====")
print("Training records:", len(X_train_nasa))
print("Testing records:", len(X_test_nasa))

print("\n===== EV DATA SPLIT =====")
print("Training records:", len(X_train_ev))
print("Testing records:", len(X_test_ev))

print("\nData splitting completed successfully!")