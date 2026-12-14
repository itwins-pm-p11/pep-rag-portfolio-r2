from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from app.corpus import Section, load_sections

@dataclass
class RetrievedChunk:
    pep: str
    section: str
    title: str
    text: str
    score: float
    source_url: str


class Retriever:
    def __init__(self, sections: list[Section]):
        self.sections = sections
        self.documents = [f"PEP {s.pep} {s.title} {s.section} {s.text}" for s in sections]
        self.vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), max_features=7000)
        self.matrix = self.vectorizer.fit_transform(self.documents) if sections else None

    @classmethod
    def from_disk(cls, corpus_dir: Path) -> "Retriever":
        return cls(load_sections(corpus_dir))

    def retrieve(self, query: str, top_k: int = 5) -> list[RetrievedChunk]:
        if not self.sections or self.matrix is None:
            return []
        q = self.vectorizer.transform([query])
        scores = cosine_similarity(q, self.matrix).ravel()
        pep_mentions = {token for token in query.lower().replace("/", " ").split() if token.isdigit()}
        if pep_mentions:
            for i, section in enumerate(self.sections):
                if section.pep in pep_mentions:
                    scores[i] += 1.5
        ranked = scores.argsort()[::-1][:top_k]
        chunks: list[RetrievedChunk] = []
        for i in ranked:
            if scores[i] <= 0:
                continue
            section = self.sections[i]
            chunks.append(
                RetrievedChunk(
                    pep=section.pep,
                    section=section.section,
                    title=section.title,
                    text=section.text,
                    score=float(scores[i]),
                    source_url=section.source_url,
                )
            )
        return chunks


def build_index(corpus_dir: Path, index_path: Path) -> dict:
    retriever = Retriever.from_disk(corpus_dir)
    payload = {
        "num_sections": len(retriever.sections),
        "sections": [asdict(s) for s in retriever.sections],
    }
    index_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return payload
