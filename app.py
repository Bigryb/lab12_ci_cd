import os
import socket

from flask import Flask, jsonify

app = Flask(__name__)

COLOR = os.getenv("APP_COLOR", "blue")
VERSION = os.getenv("APP_VERSION", "1.0")
HOSTNAME = socket.gethostname()


@app.route("/")
def index():
    background = "#1565c0" if COLOR == "blue" else "#2e7d32"

    return f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <title>Blue-Green Deployment</title>
        <meta charset="UTF-8">
    </head>
    <body style="
        background: {background};
        color: white;
        font-family: Arial;
        text-align: center;
        padding-top: 100px;
    ">
        <h1>Blue-Green Deployment</h1>
        <h2>Environment: {COLOR.upper()}</h2>
        <h2>Version: {VERSION}</h2>
        <p>Container: {HOSTNAME}</p>
        <p>Laboratory work 12 - Variant 11</p>
    </body>
    </html>
    """


@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "environment": COLOR,
        "version": VERSION,
        "container": HOSTNAME
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
