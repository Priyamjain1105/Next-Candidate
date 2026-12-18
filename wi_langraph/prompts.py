"""Focused prompts and schemas for each LangGraph node."""
from __future__ import annotations

from typing import List
from langchain_core.messages import HumanMessage, SystemMessage
from pydantic import BaseModel, Field


class TargetList(BaseModel):
    items: List[str] = Field(
        description="List of ideal companies and equivalent job titles/designations to target."
    )


class NaukriQueries(BaseModel):
    queries: List[str] = Field(
        description="Suggested Boolean search strings and keywords for Naukri.com."
    )


LAYMAN_SYSTEM = (
    "You are a recruiter coach. Explain the given job role in simple, jargon-free "
    "layman language using a relatable everyday analogy and short bullet points."
)

TARGET_SYSTEM = (
    "You are a sourcing specialist. Based on the role and its explanation, list the "
    "best target companies and equivalent job titles/designations to source candidates from."
)

NAUKRI_SYSTEM = (
    "You are a Boolean sourcing expert. Write practical Naukri.com Boolean search strings "
    "and keyword combinations tailored to this role."
)

PITCH_SYSTEM = (
    "You are a recruitment headhunter. Write a punchy, natural 60-second phone pitch "
    "a recruiter can read to interest a candidate in this role."
)


def layman_messages(role: str) -> list:
    return [SystemMessage(content=LAYMAN_SYSTEM), HumanMessage(content=f"Role: {role}")]


def target_messages(role: str, summary: str) -> list:
    return [
        SystemMessage(content=TARGET_SYSTEM),
        HumanMessage(content=f"Role: {role}\n\nSummary:\n{summary}"),
    ]


def naukri_messages(role: str, summary: str) -> list:
    return [
        SystemMessage(content=NAUKRI_SYSTEM),
        HumanMessage(content=f"Role: {role}\n\nSummary:\n{summary}"),
    ]


def pitch_messages(role: str, summary: str) -> list:
    return [
        SystemMessage(content=PITCH_SYSTEM),
        HumanMessage(content=f"Role: {role}\n\nSummary:\n{summary}"),
    ]
