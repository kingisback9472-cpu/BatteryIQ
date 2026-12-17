import pandas as pd

df = pd.read_csv("data/raw/india_ev_range.csv")

print("\nALL DATASET COLUMNS:\n")

for i, column in enumerate(df.columns, start=1):
    print(i, repr(column))

print("\nCOLUMNS CONTAINING ENERGY OR CONSUMPTION:\n")

for column in df.columns:
    if "energy" in column.lower() or "consumption" in column.lower():
        print(repr(column))