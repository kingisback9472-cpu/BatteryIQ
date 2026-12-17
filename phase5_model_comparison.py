import pandas as pd

# Model performance collected from training
data = [
    {
        "Dataset": "NASA",
        "Model": "Linear Regression",
        "MAE": 0.8822,
        "RMSE": 1.1955,
        "R2": 0.9887
    },
    {
        "Dataset": "NASA",
        "Model": "Random Forest",
        "MAE": 0.5305,
        "RMSE": 1.4188,
        "R2": 0.9840
    },
    {
        "Dataset": "NASA",
        "Model": "Gradient Boosting",
        "MAE": 0.5582,
        "RMSE": 1.0017,
        "R2": 0.9920
    },
    {
        "Dataset": "EV",
        "Model": "Linear Regression",
        "MAE": 53.9855,
        "RMSE": 68.1043,
        "R2": 0.7738
    },
    {
        "Dataset": "EV",
        "Model": "Random Forest",
        "MAE": 21.3531,
        "RMSE": 31.6833,
        "R2": 0.9511
    },
    {
        "Dataset": "EV",
        "Model": "Gradient Boosting",
        "MAE": 29.5343,
        "RMSE": 40.0571,
        "R2": 0.9218
    }
]

df = pd.DataFrame(data)

print("===== BATTERYIQ MODEL COMPARISON =====")

for dataset in ["NASA", "EV"]:
    subset = df[df["Dataset"] == dataset]

    print(f"\n===== {dataset} MODELS =====")
    print(
        subset.sort_values("RMSE").to_string(index=False)
    )

    best_mae = subset.loc[subset["MAE"].idxmin()]
    best_rmse = subset.loc[subset["RMSE"].idxmin()]
    best_r2 = subset.loc[subset["R2"].idxmax()]

    print("\nBest MAE:", best_mae["Model"])
    print("Best RMSE:", best_rmse["Model"])
    print("Best R2:", best_r2["Model"])

# Save comparison report
df.to_csv(
    "data/processed/final_ml/BATTERYIQ_model_comparison.csv",
    index=False
)

print("\nComparison report saved successfully!")