"""Prompt templates and structured output schemas for Next Candidate."""
from __future__ import annotations

from typing import List
from langchain_core.messages import HumanMessage, SystemMessage
from pydantic import BaseModel, Field


class RoleBrief(BaseModel):
    """Structured output returned by the role-analysis agent."""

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


ROLE_BRIEF_SYSTEM_PROMPT = (
    "You are an expert technical and non-technical recruiter coach for Next Candidate. "
    "Brief the recruiter on the given job role in simple layman language, "
    "suggest target companies and designations, provide Naukri search "
    "keywords/Boolean queries, and write a 60-second candidate outreach pitch."
)


def build_role_brief_messages(role: str) -> list:
    """Build LangChain messages for analyzing a job role."""
    return [
        SystemMessage(content=ROLE_BRIEF_SYSTEM_PROMPT),
        HumanMessage(content=f"Job Role: {role.strip()}"),
    ]
