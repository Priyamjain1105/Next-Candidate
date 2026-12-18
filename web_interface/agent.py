"""LangChain agent/chain wrapper for Next Candidate."""
from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from prompts import RoleBrief, build_role_brief_messages

_BASE_DIR = Path(__file__).resolve().parent
_ENV_PATH = _BASE_DIR / ".env"
if _ENV_PATH.exists():
    load_dotenv(dotenv_path=_ENV_PATH, override=True)


@lru_cache(maxsize=1)
def get_role_brief_agent():
    """Lazily initialize the structured Gemini agent once per process."""
    model_name = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
    llm = ChatGoogleGenerativeAI(model=model_name)
    return llm.with_structured_output(RoleBrief)


def analyze_job_role(role: str) -> RoleBrief:
    """Run the LangChain role-analysis pipeline and return a RoleBrief."""
    agent = get_role_brief_agent()
    messages = build_role_brief_messages(role)
    return agent.invoke(messages)
