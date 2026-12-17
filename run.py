from flask import Flask, jsonify

# Initialize the BATTERYIQ Flask application
app = Flask(
    __name__,
    template_folder="app/templates",
    static_folder="app/static"
)

# Home route
@app.route("/")
def home():
    return """
    <h1>BATTERYIQ</h1>
    <p>EV Battery Intelligence Platform</p>
    <p>Backend is running successfully.</p>
    """

# Health check route
@app.route("/health")
def health():
    return jsonify({
        "project": "BATTERYIQ",
        "status": "running",
        "message": "Backend is healthy"
    })

# Start the application
if __name__ == "__main__":
    app.run(debug=True)