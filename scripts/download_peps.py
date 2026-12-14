from __future__ import annotations

import json
from pathlib import Path

from app.config import CORPUS_DIR, DATA_DIR, MANIFEST_PATH
from app.corpus import write_corpus


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    manifest = write_corpus(CORPUS_DIR)
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"Wrote {len(manifest)} PEPs to {CORPUS_DIR}")


if __name__ == "__main__":
    main()
