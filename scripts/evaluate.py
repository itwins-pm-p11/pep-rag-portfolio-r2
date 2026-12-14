from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

from app.config import CORPUS_DIR, EVAL_PATH, STRICT_EVAL_PATH
from app.index import Retriever


def normalize(text: str) -> list[str]:
    text = " ".join(text.lower().split())
    text = text.replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')
    return [token for token in text.split() if token]


def exact_match(prediction: str, gold: str) -> float:
    return float(" ".join(normalize(prediction)) == " ".join(normalize(gold)))


def f1_score(prediction: str, gold: str) -> float:
    pred_tokens = normalize(prediction)
    gold_tokens = normalize(gold)
    if not pred_tokens or not gold_tokens:
        return float(pred_tokens == gold_tokens)
    pred_counts = Counter(pred_tokens)
    gold_counts = Counter(gold_tokens)
    overlap = sum((pred_counts & gold_counts).values())
    if overlap == 0:
        return 0.0
    precision = overlap / len(pred_tokens)
    recall = overlap / len(gold_tokens)
    return 2 * precision * recall / (precision + recall)


def best_span(text: str, answer: str) -> str:
    answer_tokens = normalize(answer)
    if not answer_tokens:
        return ""
    text_tokens = normalize(text)
    if not text_tokens:
        return ""
    best = ""
    best_f1 = 0.0
    max_len = min(len(text_tokens), len(answer_tokens) + 12)
    for start in range(len(text_tokens)):
        for end in range(start + 1, min(len(text_tokens), start + max_len) + 1):
            span = " ".join(text_tokens[start:end])
            score = f1_score(span, answer)
            if score > best_f1:
                best_f1 = score
                best = span
                if score == 1.0:
                    return best
    return best


def load_items(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def evaluate_set(name: str, path: Path, retriever: Retriever) -> None:
    items = load_items(path)
    hit1 = 0
    hit5 = 0
    em = 0.0
    f1 = 0.0
    for item in items:
        chunks = retriever.retrieve(item["question"], top_k=5)
        top_peps = [c.pep for c in chunks]
        if top_peps[:1] and top_peps[0] == item["pep"]:
            hit1 += 1
        if item["pep"] in top_peps:
            hit5 += 1
        answer_chunk = chunks[0].text if chunks else ""
        predicted = best_span(answer_chunk, item["answer"])
        em += exact_match(predicted, item["answer"])
        f1 += f1_score(predicted, item["answer"])
    n = len(items)
    print(f"[{name}]")
    print(f"questions: {n}")
    print(f"retrieval_hit@1: {hit1 / n:.3f}")
    print(f"retrieval_hit@5: {hit5 / n:.3f}")
    print(f"extractive_span_em: {em / n:.3f}")
    print(f"extractive_span_f1: {f1 / n:.3f}")


def main() -> None:
    retriever = Retriever.from_disk(CORPUS_DIR)
    evaluate_set("headline", EVAL_PATH, retriever)
    evaluate_set("strict", STRICT_EVAL_PATH, retriever)


if __name__ == "__main__":
    main()
