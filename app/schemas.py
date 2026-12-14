from __future__ import annotations

from pydantic import BaseModel, Field

class AskRequest(BaseModel):
    question: str = Field(min_length=1)
    mode: str = Field(default="llm")
    top_k: int = Field(default=5, ge=1, le=10)

class Citation(BaseModel):
    pep: str
    section: str
    source_url: str

class AskResponse(BaseModel):
    question: str
    mode: str
    answer: str
    retrieved: list[dict]
    citations: list[Citation]
