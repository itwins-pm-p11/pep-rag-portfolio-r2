from __future__ import annotations

import json
from pathlib import Path

from fastapi.testclient import TestClient

from app.config import CORPUS_DIR, EVAL_PATH
from app.corpus import load_sections
from app.index import Retriever
from app.main import app

client = TestClient(app)


def test_corpus_loaded():
    sections = load_sections(CORPUS_DIR)
    assert sections, "expected corpus sections to be present"
    assert all(section.source_url.startswith("https://peps.python.org/") for section in sections)


def test_retrieval_finds_known_pep():
    retriever = Retriever.from_disk(CORPUS_DIR)
    chunks = retriever.retrieve("What does PEP 572 introduce?", top_k=5)
    assert chunks
    assert chunks[0].pep == "572"


def test_ask_endpoint_extractive():
    response = client.post("/ask", json={"question": "What is PEP 20 about?", "mode": "extractive", "top_k": 5})
    assert response.status_code == 200
    data = response.json()
    assert data["mode"] == "extractive"
    assert data["citations"]


def test_eval_set_size():
    items = [json.loads(line) for line in EVAL_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]
    assert len(items) >= 50
