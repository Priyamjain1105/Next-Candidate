"""FastAPI application entry point for Next Candidate."""
from __future__ import annotations

import sys
from pathlib import Path
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI

from routes import register_routes

_BASE_DIR = Path(__file__).resolve().parent
if str(_BASE_DIR) not in sys.path:
    sys.path.insert(0, str(_BASE_DIR))

app = FastAPI(
    title="Next Candidate",
    description="Help's You Prepare with your Next Candidate Hire",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        # Add your deployed React/Vercel URL here in production
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)




register_routes(app)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)


#uvicorn app:app --reload
#python app.py