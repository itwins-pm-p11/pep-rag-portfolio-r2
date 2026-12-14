from __future__ import annotations

import os
from typing import Any

import requests

from app.env import load_dotenv
from app.index import RetrievedChunk

load_dotenv()
LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")
LLM_API_KEY = os.getenv("OPENAI_API_KEY", "")
LLM_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")


def format_context(chunks: list[RetrievedChunk]) -> str:
    lines = []
    for idx, chunk in enumerate(chunks, start=1):
        lines.append(f"[{idx}] PEP {chunk.pep} - {chunk.section}\n{chunk.text}")
    return "\n\n".join(lines)


def extractive_answer(chunks: list[RetrievedChunk]) -> dict[str, Any]:
    answer = "\n\n".join(chunk.text for chunk in chunks[:3])
    citations = [{"pep": chunk.pep, "section": chunk.section, "source_url": chunk.source_url} for chunk in chunks[:3]]
    return {"mode": "extractive", "answer": answer, "citations": citations}


def llm_answer(question: str, chunks: list[RetrievedChunk]) -> dict[str, Any]:
    if not LLM_API_KEY:
        return extractive_answer(chunks)
    context = format_context(chunks)
    prompt = (
        "Answer the question using only the provided context. "
        "Return a concise answer and cite the relevant PEP section(s) by number and section.\n\n"
        f"Question: {question}\n\nContext:\n{context}"
    )
    payload = {
        "model": LLM_MODEL,
        "messages": [
            {"role": "system", "content": "You are a precise retrieval-augmented assistant."},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0,
    }
    resp = requests.post(
        f"{LLM_BASE_URL.rstrip('/')}/chat/completions",
        headers={"Authorization": f"Bearer {LLM_API_KEY}", "Content-Type": "application/json"},
        json=payload,
        timeout=60,
    )
    resp.raise_for_status()
    data = resp.json()
    content = data["choices"][0]["message"]["content"]
    citations = [{"pep": chunk.pep, "section": chunk.section, "source_url": chunk.source_url} for chunk in chunks[:3]]
    return {"mode": "llm", "answer": content, "citations": citations}
