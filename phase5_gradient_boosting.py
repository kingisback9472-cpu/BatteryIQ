import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)


def evaluate_model(name, model, X_test, y_test):
    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)
    mse = mean_squared_error(y_test, predictions)
    rmse = mse ** 0.5
    r2 = r2_score(y_test, predictions)

    print(f"\n===== {name} RESULTS =====")
    print("MAE:", round(mae, 4))
    print("MSE:", round(mse, 4))
    print("RMSE:", round(rmse, 4))
    print("R2 Score:", round(r2, 4))

    results = pd.DataFrame({
        "Actual": y_test.values[:10],
        "Predicted": predictions[:10]
    })

    print("\nSample Predictions:")
    print(results)


# ==================================
# NASA GRADIENT BOOSTING
# ==================================

nasa_df = pd.read_csv(
    "data/processed/final_ml/NASA_Final_ML.csv"
)

X_nasa = nasa_df.drop(columns=["soh_percent"])
y_nasa = nasa_df["soh_percent"]

X_train_nasa, X_test_nasa, y_train_nasa, y_test_nasa = (
    train_test_split(
        X_nasa,
        y_nasa,
        test_size=0.2,
        random_state=42
    )
)

nasa_model = GradientBoostingRegressor(
    n_estimators=200,
    learning_rate=0.05,
    max_depth=3,
    random_state=42
)

nasa_model.fit(X_train_nasa, y_train_nasa)

evaluate_model(
    "NASA GRADIENT BOOSTING",
    nasa_model,
    X_test_nasa,
    y_test_nasa
)


# ==================================
# EV GRADIENT BOOSTING
# ==================================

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

X_train_ev, X_test_ev, y_train_ev, y_test_ev = (
    train_test_split(
        X_ev,
        y_ev,
        test_size=0.2,
        random_state=42
    )
)

ev_model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        (
            "regressor",
            GradientBoostingRegressor(
                n_estimators=200,
                learning_rate=0.05,
                max_depth=3,
                random_state=42
            )
        )
    ]
)

ev_model.fit(X_train_ev, y_train_ev)

evaluate_model(
    "EV GRADIENT BOOSTING",
    ev_model,
    X_test_ev,
    y_test_ev
)

print("\nBoth Gradient Boosting models trained successfully!")