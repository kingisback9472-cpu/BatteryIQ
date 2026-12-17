import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load NASA dataset
df = pd.read_csv(
    "data/processed/NASA_combined.csv"
)

Path("data/processed/eda").mkdir(
    parents=True, exist_ok=True
)

# Calculate correlation with SOH
correlations = df.corr(numeric_only=True)["soh_percent"]

correlations = correlations.drop(
    labels=["soh_percent"],
    errors="ignore"
).dropna()

correlations = correlations.sort_values(
    key=abs,
    ascending=False
)

print("===== IMPORTANT BATTERY HEALTH FACTORS =====")
print(correlations)

# Plot correlation ranking
plt.figure(figsize=(10, 6))

correlations.plot(
    kind="barh",
    edgecolor="black"
)

plt.title("Factors Associated with Battery SOH")
plt.xlabel("Correlation with SOH")
plt.ylabel("Battery Features")
plt.axvline(0, linewidth=1)
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()

plt.savefig(
    "data/processed/eda/nasa_important_factors.png"
)

plt.close()

print("\nBattery factor graph saved!")
print("Step 5 analysis completed!")