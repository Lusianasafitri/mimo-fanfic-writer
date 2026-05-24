"""
MIMO Fanfic Writer — Flask Web Application
"""

import os
import asyncio
import logging
from flask import Flask, request, jsonify, render_template
from src.core.engine import FanficWriterEngine

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
engine = FanficWriterEngine()


@app.route("/")
def index():
    return render_template("index.html", title="MIMO Fanfic Writer", tagline="AI Fanfiction Generator")


@app.route("/api/process", methods=["POST"])
def api_process():
    data = request.get_json()
    if not data or "input" not in data:
        return jsonify({"error": "Missing 'input' field"}), 400
    result = asyncio.run(engine.process(data))
    return jsonify(result)

    @app.route("/api/write", methods=["POST"])
    def api_write():
        """Write fanfic chapter"""
        data = request.get_json() or {}
        result = asyncio.run(engine.process(data))
        return jsonify(result)

    @app.route("/api/characters", methods=["POST"])
    def api_characters():
        """Character profiles"""
        data = request.get_json() or {}
        result = asyncio.run(engine.process(data))
        return jsonify(result)

    @app.route("/api/fandoms", methods=["GET"])
    def api_fandoms():
        """Supported fandoms"""
        return jsonify({"status": "ok", "history": engine.get_history()})


@app.route("/api/health")
def api_health():
    return jsonify({"status": "healthy", "model": "MiMo-V2.5", "name": "MIMO Fanfic Writer"})


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("DEBUG", "false").lower() == "true"
    logger.info(f"Starting MIMO Fanfic Writer on port {port}")
    app.run(host="0.0.0.0", port=port, debug=debug)
