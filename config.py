import os

# BATTERYIQ project configuration

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_DIR = os.path.join(BASE_DIR, "models")

DATA_DIR = os.path.join(BASE_DIR, "data")

NASA_MODEL_PATH = os.path.join(
    MODEL_DIR,
    "BATTERYIQ_NASA_SOH_Model.pkl"
)

EV_MODEL_PATH = os.path.join(
    MODEL_DIR,
    "BATTERYIQ_EV_Range_Model.pkl"
)
EV_MODEL_URL = "https://github.com/kingisback9472-cpu/BatteryIQ/releases/download/v1.0.0/BATTERYIQ_EV_Range_Model.pkl"

SECRET_KEY = os.environ.get(
    "BATTERYIQ_SECRET_KEY",
    "batteryIQ-local-development-key"
)

DEBUG = False