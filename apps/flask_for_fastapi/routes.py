"""HTTP routes for the Flask client of Next Candidate."""
from __future__ import annotations

import os
from flask import Flask, jsonify, render_template, request
import requests


def register_routes(app: Flask) -> None:
    """Attach all HTTP routes to the Flask app."""

    @app.get("/")
    def index():
        """Serve the Next Candidate UI."""
        return render_template("index.html")

    @app.post("/api/analyze-role")
    def analyze_role():
        """Proxy role analysis requests to the FastAPI + LangGraph service."""
        payload = request.get_json(silent=True) or {}
        role = (payload.get("role") or "").strip()

        if not role:
            return jsonify({"error": "Job role is required."}), 400

        fastapi_url = os.getenv("FASTAPI_URL", "http://127.0.0.1:8000").rstrip("/")
        endpoint = f"{fastapi_url}/api/analyze-role"

        try:
            resp = requests.post(
                endpoint,
                json={"role": role},
                timeout=90,
            )
            data = resp.json() if resp.content else {}
            return jsonify(data), resp.status_code
        except requests.Timeout:
            return jsonify({"error": "FastAPI analysis service timed out."}), 504
        except requests.RequestException as exc:
            return jsonify({"error": f"Failed to reach FastAPI service: {exc}"}), 502

    @app.get("/favicon.ico")
    def favicon():
        return "", 204
