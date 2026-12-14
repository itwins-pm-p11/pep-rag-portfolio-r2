from __future__ import annotations

import json

from app.config import CORPUS_DIR, INDEX_PATH
from app.index import build_index


def main() -> None:
    payload = build_index(CORPUS_DIR, INDEX_PATH)
    print(json.dumps({"num_sections": payload["num_sections"]}, indent=2))


if __name__ == "__main__":
    main()
