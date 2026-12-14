from __future__ import annotations

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
CORPUS_DIR = DATA_DIR / "corpus"
MANIFEST_PATH = DATA_DIR / "manifest.json"
INDEX_PATH = DATA_DIR / "index.json"
EVAL_PATH = DATA_DIR / "eval_set.jsonl"
STRICT_EVAL_PATH = DATA_DIR / "eval_strict.jsonl"
