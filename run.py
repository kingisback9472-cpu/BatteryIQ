import os
from flask import Flask, render_template
from app.routes import api

app = Flask(
    __name__,
    template_folder="app/templates",
    static_folder="app/static"
)

app.register_blueprint(api)


@app.route("/")
def dashboard():
    return render_template("index.html")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )