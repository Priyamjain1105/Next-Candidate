"""Flask application entry point for Next Candidate."""
from __future__ import annotations

import sys
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask

from routes import register_routes

_BASE_DIR = Path(__file__).resolve().parent
if str(_BASE_DIR) not in sys.path:
    sys.path.insert(0, str(_BASE_DIR))

_ENV_PATH = _BASE_DIR / ".env"
if _ENV_PATH.exists():
    load_dotenv(dotenv_path=_ENV_PATH, override=True)

app = Flask(__name__, template_folder=str(_BASE_DIR / "templates"))
register_routes(app)

