"""Serve the Forma Molecular Studio single-page HTML app locally."""

import os
from pathlib import Path

from flask import Flask, abort, jsonify, send_file


APP_DIR = Path(__file__).resolve().parent
HTML_FILE = APP_DIR / "Forma-Molecular-Studio.html"

app = Flask(__name__)


@app.get("/")
def home():
    if not HTML_FILE.is_file():
        abort(404, description="Forma-Molecular-Studio.html is missing.")
    return send_file(HTML_FILE, mimetype="text/html")


@app.get("/health")
def health():
    return jsonify(status="ok", app="Forma Molecular Studio")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="127.0.0.1", port=port, debug=False)
