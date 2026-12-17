from pathlib import Path
import numpy as np
import pandas as pd
from scipy.io import loadmat

print("====================================")
print("       BATTERYIQ DATA PREPARATION")
print("====================================")

# Input NASA dataset
file_path = Path("data/raw/nasa_battery/B0005.mat")

if not file_path.exists():
    raise FileNotFoundError(
        f"NASA file not found: {file_path.resolve()}"
    )

# Load MATLAB file
mat_data = loadmat(
    file_path,
    squeeze_me=True,
    struct_as_record=False
)

battery = mat_data["B0005"]
cycles = np.atleast_1d(battery.cycle)

rows = []

def get_values(record, field):
    """Safely extract numeric values from a MATLAB field."""
    if field not in record._fieldnames:
        return np.array([])

    values = np.asarray(getattr(record, field))

    try:
        return values.astype(float).flatten()
    except (ValueError, TypeError):
        return np.array([])


def get_mean(values):
    values = values[np.isfinite(values)]
    return float(np.mean(values)) if values.size else np.nan


def get_min(values):
    values = values[np.isfinite(values)]
    return float(np.min(values)) if values.size else np.nan


def get_max(values):
    values = values[np.isfinite(values)]
    return float(np.max(values)) if values.size else np.nan


# Process discharge cycles
for cycle_number, cycle in enumerate(cycles, start=1):

    operation = str(cycle.type).strip().lower()

    if operation != "discharge":
        continue

    measurements = cycle.data

    voltage = get_values(measurements, "Voltage_measured")
    current = get_values(measurements, "Current_measured")
    temperature = get_values(measurements, "Temperature_measured")
    time = get_values(measurements, "Time")
    capacity = get_values(measurements, "Capacity")

    capacity_ah = (
        float(capacity[0])
        if capacity.size and np.isfinite(capacity[0])
        else np.nan
    )

    duration = (
        float(np.max(time) - np.min(time))
        if time.size and np.isfinite(time).all()
        else np.nan
    )

    rows.append({
        "cycle_number": cycle_number,
        "ambient_temperature": float(cycle.ambient_temperature),
        "capacity_ah": capacity_ah,
        "voltage_mean": get_mean(voltage),
        "voltage_min": get_min(voltage),
        "voltage_max": get_max(voltage),
        "current_mean": get_mean(current),
        "current_min": get_min(current),
        "current_max": get_max(current),
        "temperature_mean": get_mean(temperature),
        "temperature_max": get_max(temperature),
        "duration_seconds": duration,
        "measurement_count": int(time.size)
    })

# Check whether any discharge cycles were extracted
if not rows:
    raise ValueError("No discharge cycles were extracted.")

# Create a table
df = pd.DataFrame(rows)

# Calculate dataset-relative SOH
reference_capacity = df["capacity_ah"].dropna().iloc[0]

df["soh_percent"] = (
    df["capacity_ah"] / reference_capacity
) * 100

# Save processed data
output_folder = Path("data/processed")
output_folder.mkdir(parents=True, exist_ok=True)

output_file = output_folder / "B0005_processed.csv"

df.to_csv(output_file, index=False)

print("\nNASA B0005 processing successful!")
print("Discharge cycles extracted:", len(df))
print("Reference capacity:", reference_capacity, "Ah")
print("CSV saved to:", output_file)

print("\nFirst five rows:")
print(df.head().to_string(index=False))

print("\n====================================")
print("       DATA PREPARATION COMPLETE")
print("====================================")