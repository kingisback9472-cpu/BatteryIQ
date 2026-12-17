import joblib
import os
import urllib.request

from config import NASA_MODEL_PATH, EV_MODEL_PATH, EV_MODEL_URL


# Load NASA battery health model
def load_nasa_model():
    if not os.path.exists(NASA_MODEL_PATH):
        raise FileNotFoundError(
            f"NASA model not found: {NASA_MODEL_PATH}"
        )

    return joblib.load(NASA_MODEL_PATH)


# Download EV model if missing
def download_ev_model():
    os.makedirs(os.path.dirname(EV_MODEL_PATH), exist_ok=True)

    temp_path = EV_MODEL_PATH + ".download"

    print("EV model not found. Downloading from GitHub...")

    try:
        urllib.request.urlretrieve(EV_MODEL_URL, temp_path)
        os.replace(temp_path, EV_MODEL_PATH)
        print("EV model downloaded successfully.")

    except Exception:
        if os.path.exists(temp_path):
            os.remove(temp_path)
        raise


# Load EV range prediction model
def load_ev_model():
    if not os.path.exists(EV_MODEL_PATH):
        download_ev_model()

    return joblib.load(EV_MODEL_PATH)


print("BATTERYIQ model loader initialized.")