from pathlib import Path
from scipy.io import loadmat
import numpy as np

print("====================================")
print("       BATTERYIQ DEEP INSPECTOR")
print("====================================")

file_path = Path("data/raw/nasa_battery/B0005.mat")

if not file_path.exists():
    raise FileNotFoundError(f"File not found: {file_path.resolve()}")

# Load the NASA MATLAB file
data = loadmat(
    file_path,
    squeeze_me=True,
    struct_as_record=False
)

battery = data["B0005"]

# Get the battery cycle records
cycles = np.atleast_1d(battery.cycle)

print("\nTotal battery cycles:", len(cycles))

# Display information about the first five cycles
print("\nFIRST FIVE CYCLES")

for index, cycle in enumerate(cycles[:5]):
    print(f"\nCycle {index + 1}")
    print("Operation:", cycle.type)
    print("Ambient temperature:", cycle.ambient_temperature)

# Find the first discharge cycle
discharge_cycle = None

for cycle in cycles:
    if str(cycle.type).lower() == "discharge":
        discharge_cycle = cycle
        break

if discharge_cycle is None:
    print("\nNo discharge cycle found.")
    raise SystemExit(1)

print("\nFIRST DISCHARGE CYCLE FOUND")

# Access measurements from this cycle
measurements = discharge_cycle.data

print("\nAvailable measurement fields:")

for field in measurements._fieldnames:
    print("-", field)

# Display measurement sizes and sample values
print("\nMEASUREMENT DETAILS")

for field in measurements._fieldnames:
    values = np.asarray(getattr(measurements, field))

    print(f"\n{field}")
    print("Number of values:", values.size)
    print("First five values:", values.flatten()[:5])

print("\n====================================")
print("       DEEP INSPECTION COMPLETE")
print("====================================")