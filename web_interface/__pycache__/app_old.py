"""Simple Flask web server for the LangChain agentic chatbot."""
import os
from __future__ import annotations
from pathlib import Path
import sys
from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI

from web_interface.agent_chat import ask_agent

_BASE_DIR = Path(__file__).resolve().parent
if str(_BASE_DIR) not in sys.path:
    sys.path.insert(0, str(_BASE_DIR))

# Env Handling
_ENV_PATH = Path(__file__).resolve().parent / ".env"
if _ENV_PATH.exists():
    load_dotenv(dotenv_path=_ENV_PATH, override=True)

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

app = Flask(__name__, template_folder=str(_BASE_DIR / "templates"))


@app.get("/")
def index():
    """Serve the simple chat interface."""
    return render_template("index.html")

@app.route("/api/analyze-role", methods=["POST"])
def analyze_role():
    role = request.json.get("role", "")
    # Call your LangChain chain/agent here
    return jsonify({"role": role, "html_summary": "...", "screening": [], "good": []})

if __name__ == "__main__":
    app.run(debug=True)


@app.get("/")
def agent_chat():
    """Serve the simple chat interface."""
    return render_template("agent_chat.html")

@app.get("/health")
def health():
    """Basic health check endpoint."""
    return jsonify({"status": "ok"})





@app.post("/chat")
def chat():
    """Accept a user message and return the agent's response."""
    payload = request.get_json(silent=True) or {}
    user_message = payload.get("message", "")
    if not isinstance(user_message, str) or not user_message.strip():
        return jsonify({"error": "Please provide a non-empty 'message'."}), 400

    try:
        reply = ask_agent(user_message)
        return jsonify({"reply": reply})
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500