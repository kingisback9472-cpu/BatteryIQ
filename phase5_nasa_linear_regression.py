import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# Load NASA final dataset
df = pd.read_csv(
    "data/processed/final_ml/NASA_Final_ML.csv"
)

# Separate features and target
X = df.drop(columns=["soh_percent"])
y = df["soh_percent"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Create and train model
model = LinearRegression()

model.fit(X_train, y_train)

# Make predictions
predictions = model.predict(X_test)

# Evaluate model
mae = mean_absolute_error(y_test, predictions)
mse = mean_squared_error(y_test, predictions)
rmse = mse ** 0.5
r2 = r2_score(y_test, predictions)

# Display results
print("===== NASA LINEAR REGRESSION RESULTS =====")

print("Mean Absolute Error (MAE):", round(mae, 4))
print("Mean Squared Error (MSE):", round(mse, 4))
print("Root Mean Squared Error (RMSE):", round(rmse, 4))
print("R2 Score:", round(r2, 4))

print("\n===== SAMPLE PREDICTIONS =====")

results = pd.DataFrame({
    "Actual SOH": y_test.values[:10],
    "Predicted SOH": predictions[:10]
})

print(results)

print("\nNASA Linear Regression training completed!")