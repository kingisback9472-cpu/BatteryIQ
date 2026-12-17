import joblib
import os

from config import NASA_MODEL_PATH, EV_MODEL_PATH

# Load NASA battery health model
def load_nasa_model():
    if not os.path.exists(NASA_MODEL_PATH):
        raise FileNotFoundError(
            f"NASA model not found: {NASA_MODEL_PATH}"
        )

    return joblib.load(NASA_MODEL_PATH)


# Load EV range prediction model
def load_ev_model():
    if not os.path.exists(EV_MODEL_PATH):
        raise FileNotFoundError(
            f"EV model not found: {EV_MODEL_PATH}"
        )

    return joblib.load(EV_MODEL_PATH)


print("BATTERYIQ model loader initialized.")