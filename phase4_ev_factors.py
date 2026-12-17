import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load the cleaned EV dataset
df = pd.read_csv(
    "data/processed/india_ev_range_cleaned.csv"
)

# Create EDA folder if it doesn't exist
Path("data/processed/eda").mkdir(
    parents=True, exist_ok=True
)

# Calculate correlation with EV range
correlations = df.corr(
    numeric_only=True
)["real_world_range_km"]

# Remove target itself and missing values
correlations = correlations.drop(
    labels=["real_world_range_km"],
    errors="ignore"
).dropna()

# Sort by correlation strength
correlations = correlations.sort_values(
    key=abs,
    ascending=False
)

# Display results
print("===== IMPORTANT EV RANGE FACTORS =====")
print(correlations)

# Create correlation graph
plt.figure(figsize=(10, 6))

correlations.plot(
    kind="barh",
    edgecolor="black"
)

plt.title("Factors Associated with EV Range")
plt.xlabel("Correlation with Real-World Range (km)")
plt.ylabel("EV Features")
plt.axvline(0, linewidth=1)
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()

# Save graph
plt.savefig(
    "data/processed/eda/ev_important_factors.png"
)

plt.close()

print("\nEV range factor graph saved!")
print("Step 6 analysis completed!")