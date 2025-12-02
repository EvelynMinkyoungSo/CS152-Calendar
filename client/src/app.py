from flask import Flask, render_template
import os

app = Flask(__name__, template_folder="templates", static_folder="static")

backend = os.getenv("BACKEND_URL", "http://server:8000")

@app.context_processor
def inject_backend():
    return dict(BACKEND_URL=backend)

@app.route("/")
def calendar():
    return render_template("calendar.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)

