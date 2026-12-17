import pandas as pd
import joblib

from pathlib import Path
from sklearn.ensemble import (
    GradientBoostingRegressor,
    RandomForestRegressor
)
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline

# Create models directory
models_dir = Path("models")
models_dir.mkdir(exist_ok=True)

# ==================================
# NASA SOH MODEL
# ==================================

print("Training NASA Gradient Boosting model...")

nasa_df = pd.read_csv(
    "data/processed/final_ml/NASA_Final_ML.csv"
)

X_nasa = nasa_df.drop(columns=["soh_percent"])
y_nasa = nasa_df["soh_percent"]

nasa_model = GradientBoostingRegressor(
    n_estimators=200,
    learning_rate=0.05,
    max_depth=3,
    random_state=42
)

# Train using the complete NASA dataset
nasa_model.fit(X_nasa, y_nasa)

# Save NASA model
joblib.dump(
    nasa_model,
    models_dir / "nasa_soh_gradient_boosting.pkl"
)

print("NASA model saved successfully!")


# ==================================
# EV RANGE MODEL
# ==================================

print("\nTraining EV Random Forest model...")

ev_df = pd.read_csv(
    "data/processed/final_ml/EV_Final_ML.csv"
)

X_ev = ev_df.drop(columns=["real_world_range_km"])
y_ev = ev_df["real_world_range_km"]

categorical_features = [
    "terrain_type",
    "traffic_condition",
    "driving_style",
    "city_road_type"
]

preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        )
    ],
    remainder="passthrough"
)

ev_model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        (
            "regressor",
            RandomForestRegressor(
                n_estimators=300,
                random_state=42,
                n_jobs=-1
            )
        )
    ]
)

# Train using the complete EV dataset
ev_model.fit(X_ev, y_ev)

# Save EV model
joblib.dump(
    ev_model,
    models_dir / "ev_range_random_forest.pkl"
)

print("EV model saved successfully!")


# ==================================
# VERIFY SAVED MODELS
# ==================================

print("\n===== SAVED MODEL FILES =====")

for file in models_dir.glob("*.pkl"):
    print(file)

print("\nBATTERYIQ models saved successfully!")