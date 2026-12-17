import pandas as pd

df = pd.read_csv("data/raw/india_ev_range.csv")

print("\n========== ACTUAL COLUMN NAMES ==========")

for col in df.columns:
    print(repr(col))

print("\n========== RANGE DISTRIBUTION ==========")

print(df["real_world_range_km"].describe())

print("\n========== HIGHEST 10 RANGE VALUES ==========")

print(
    df.nlargest(10, "real_world_range_km")[
        ["make", "model", "real_world_range_km"]
    ].to_string(index=False)
)

print("\n========== TYRE PRESSURE DEVIATION ==========")

print(df["tyre_pressure_deviation_psi"].describe())

print("\n========== INVESTIGATION COMPLETE ==========")