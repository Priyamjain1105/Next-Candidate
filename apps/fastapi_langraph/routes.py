"""HTTP routes for Next Candidate (FastAPI)."""
from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field

from agent import analyze_job_role

_BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(_BASE_DIR / "templates"))


class RoleRequest(BaseModel):
    role: str = Field(..., min_length=1, description="Job role to analyze")


def register_routes(app: FastAPI) -> None:
    """Attach all HTTP routes to the FastAPI app."""

    @app.get("/", response_class=HTMLResponse)
    async def index(request: Request):
        """Serve the Next Candidate UI."""
        return templates.TemplateResponse(request=request, name="index.html")

    @app.post("/api/analyze-role")
    def analyze_role(payload: RoleRequest):
        """Analyze a job role using the LangGraph workflow."""
        role = payload.role.strip()
        if not role:
            raise HTTPException(status_code=400, detail="Job role is required.")

        try:
            brief = analyze_job_role(role)
            return brief
        except Exception as exc:
            raise HTTPException(status_code=500, detail=str(exc))
