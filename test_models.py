from app.model_loader import load_nasa_model, load_ev_model

print("===== BATTERYIQ MODEL LOADING TEST =====")

# Load NASA model
nasa_model = load_nasa_model()
print("NASA SOH model loaded successfully!")

# Load EV model
ev_model = load_ev_model()
print("EV Range model loaded successfully!")

print("Both BATTERYIQ models are ready!")