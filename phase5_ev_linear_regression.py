import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# Load EV final dataset
df = pd.read_csv(
    "data/processed/final_ml/EV_Final_ML.csv"
)

# Separate features and target
X = df.drop(columns=["real_world_range_km"])
y = df["real_world_range_km"]

# Identify numerical and categorical columns
# Explicitly identify categorical features
categorical_features = [
    "terrain_type",
    "traffic_condition",
    "driving_style",
    "city_road_type"
]

# All remaining columns are numerical
numerical_features = [
    col for col in X.columns
    if col not in categorical_features
]

# Prepare categorical data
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

# Create machine learning pipeline
model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("regressor", LinearRegression())
    ]
)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Make predictions
predictions = model.predict(X_test)

# Evaluate model
mae = mean_absolute_error(y_test, predictions)
mse = mean_squared_error(y_test, predictions)
rmse = mse ** 0.5
r2 = r2_score(y_test, predictions)

# Display results
print("===== EV LINEAR REGRESSION RESULTS =====")

print("MAE:", round(mae, 4))
print("MSE:", round(mse, 4))
print("RMSE:", round(rmse, 4))
print("R2 Score:", round(r2, 4))

print("\nNumerical features:", numerical_features)
print("Categorical features:", categorical_features)

print("\n===== SAMPLE PREDICTIONS =====")

results = pd.DataFrame({
    "Actual Range (km)": y_test.values[:10],
    "Predicted Range (km)": predictions[:10]
})

print(results)

print("\nEV Linear Regression training completed!")