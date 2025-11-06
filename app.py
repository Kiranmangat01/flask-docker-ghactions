from flask import Flask, render_template, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    message = os.getenv("APP_MESSAGE", "Hello — APP_MESSAGE not set")
    if os.path.exists("templates/index.html"):
        return render_template("index.html", message=message)
    return message

@app.route("/health")
def health():
    health_msg = os.getenv("APP_HEALTH", "OK")
    return jsonify({"health": health_msg})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
