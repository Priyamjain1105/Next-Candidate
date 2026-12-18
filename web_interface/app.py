"""Simple Flask web server for the LangChain agentic chatbot."""
from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import List

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel, Field

_BASE_DIR = Path(__file__).resolve().parent
if str(_BASE_DIR) not in sys.path:
    sys.path.insert(0, str(_BASE_DIR))

# Env Handling
_ENV_PATH = _BASE_DIR / ".env"
if _ENV_PATH.exists():
    load_dotenv(dotenv_path=_ENV_PATH, override=True)

# Define the exact JSON structure for the frontend
class RoleBrief(BaseModel):
    layman_summary: str = Field(
        description="Simple, jargon-free explanation of the role using a relatable analogy and bullet points."
    )
    target_companies_and_designations: List[str] = Field(
        description="List of ideal companies and equivalent job titles/designations to target."
    )
    naukri_search_query: List[str] = Field(
        description="Suggested Boolean search strings and keywords for Naukri.com."
    )
    candidate_pitch_60s: str = Field(
        description="A concise 60-second pitch a recruiter can use when calling a candidate."
    )

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
structured_model = model.with_structured_output(RoleBrief)

app = Flask(__name__, template_folder=str(_BASE_DIR / "templates"))


@app.get("/")
def index():
    """Serve the simple chat interface."""
    return render_template("index.html")


@app.route("/api/analyze-role", methods=["POST"])
def analyze_role():
    data = request.get_json(silent=True) or {}
    role = (data.get("role") or "").strip()

    if not role:
        return jsonify({"error": "Job role is required."}), 400

    messages = [
        SystemMessage(
            content=(
                "You are an expert technical and non-technical recruiter coach. "
                "Brief the recruiter on the given job role in simple layman language, "
                "suggest target companies and designations, provide Naukri search "
                "keywords/Boolean queries, and write a 60-second candidate outreach pitch."
            )
        ),
        HumanMessage(content=f"Job Role: {role}"),
    ]

    try:
        result: RoleBrief = structured_model.invoke(messages)
        return jsonify({
            "role": role,
            "layman_summary": result.layman_summary,
            "target_companies_and_designations": result.target_companies_and_designations,
            "naukri_search_query": result.naukri_search_query,
            "candidate_pitch_60s": result.candidate_pitch_60s,
        })
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500


if __name__ == "__main__":
    app.run(debug=True)
