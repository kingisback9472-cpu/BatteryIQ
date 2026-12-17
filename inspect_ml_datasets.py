import pandas as pd

files = {
    "NASA Battery Dataset": "data/processed/NASA_combined.csv",
    "India EV Dataset": "data/processed/india_ev_range_cleaned.csv"
}

for name, path in files.items():
    print("\n==============================")
    print(name)
    print("==============================")

    df = pd.read_csv(path)

    print("Shape:", df.shape)
    print("\nColumns:")
    for column in df.columns:
        print("-", column)

    print("\nMissing values:", df.isnull().sum().sum())
    print("Duplicate rows:", df.duplicated().sum())