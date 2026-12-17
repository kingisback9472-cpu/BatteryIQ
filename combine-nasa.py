from pathlib import Path
import numpy as np
import pandas as pd
from scipy.io import loadmat

print("====================================")
print("     BATTERYIQ MULTI-BATTERY DATA")
print("====================================")

DATA_FOLDER = Path("data/raw/nasa_battery")
OUTPUT_FOLDER = Path("data/processed")

battery_files = ["B0005.mat", "B0006.mat", "B0007.mat"]

all_batteries = []


def get_values(record, field):
    if field not in record._fieldnames:
        return np.array([])

    try:
        return np.asarray(
            getattr(record, field), dtype=float
        ).flatten()
    except (ValueError, TypeError):
        return np.array([])


def safe_mean(values):
    values = values[np.isfinite(values)]
    return float(np.mean(values)) if values.size else np.nan


def safe_min(values):
    values = values[np.isfinite(values)]
    return float(np.min(values)) if values.size else np.nan


def safe_max(values):
    values = values[np.isfinite(values)]
    return float(np.max(values)) if values.size else np.nan


for filename in battery_files:

    file_path = DATA_FOLDER / filename
    battery_id = file_path.stem

    print(f"\nProcessing {battery_id}...")

    if not file_path.exists():
        raise FileNotFoundError(
            f"Missing file: {file_path.resolve()}"
        )

    mat_data = loadmat(
        file_path,
        squeeze_me=True,
        struct_as_record=False
    )

    if battery_id not in mat_data:
        raise KeyError(
            f"Battery variable {battery_id} not found in {filename}"
        )

    battery = mat_data[battery_id]
    cycles = np.atleast_1d(battery.cycle)

    battery_rows = []

    for cycle_number, cycle in enumerate(cycles, start=1):

        if str(cycle.type).strip().lower() != "discharge":
            continue

        measurements = cycle.data

        voltage = get_values(
            measurements, "Voltage_measured"
        )
        current = get_values(
            measurements, "Current_measured"
        )
        temperature = get_values(
            measurements, "Temperature_measured"
        )
        time = get_values(measurements, "Time")
        capacity = get_values(measurements, "Capacity")

        capacity_ah = (
            float(capacity[0])
            if capacity.size and np.isfinite(capacity[0])
            else np.nan
        )

        valid_time = time[np.isfinite(time)]

        duration = (
            float(valid_time.max() - valid_time.min())
            if valid_time.size
            else np.nan
        )

        battery_rows.append({
            "battery_id": battery_id,
            "cycle_number": cycle_number,
            "ambient_temperature": float(
                cycle.ambient_temperature
            ),
            "capacity_ah": capacity_ah,
            "voltage_mean": safe_mean(voltage),
            "voltage_min": safe_min(voltage),
            "voltage_max": safe_max(voltage),
            "current_mean": safe_mean(current),
            "current_min": safe_min(current),
            "current_max": safe_max(current),
            "temperature_mean": safe_mean(temperature),
            "temperature_max": safe_max(temperature),
            "duration_seconds": duration,
            "measurement_count": int(time.size)
        })

    if not battery_rows:
        raise ValueError(
            f"No discharge cycles found in {battery_id}"
        )

    battery_df = pd.DataFrame(battery_rows)

    # Calculate SOH relative to this battery's first
    # recorded discharge capacity.
    valid_capacity = battery_df["capacity_ah"].dropna()

    if valid_capacity.empty or valid_capacity.iloc[0] <= 0:
        raise ValueError(
            f"Invalid reference capacity for {battery_id}"
        )

    reference_capacity = valid_capacity.iloc[0]

    battery_df["reference_capacity_ah"] = reference_capacity

    battery_df["soh_percent"] = (
        battery_df["capacity_ah"] /
        reference_capacity
    ) * 100

    all_batteries.append(battery_df)

    print("Discharge cycles:", len(battery_df))
    print("Reference capacity:", reference_capacity, "Ah")

# Combine the three battery datasets
combined_df = pd.concat(
    all_batteries,
    ignore_index=True
)

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

output_file = OUTPUT_FOLDER / "NASA_combined.csv"

combined_df.to_csv(output_file, index=False)

print("\n====================================")
print("       COMBINATION COMPLETE")
print("====================================")

print("Total rows:", len(combined_df))
print("Total columns:", len(combined_df.columns))

print("\nBattery records:")
print(combined_df["battery_id"].value_counts())

print("\nCombined CSV saved at:", output_file)

print("\nFirst five rows:")
print(combined_df.head().to_string(index=False))