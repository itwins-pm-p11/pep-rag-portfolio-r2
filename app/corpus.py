from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup

PEP_SLUGS = ["pep-0008", "pep-0020", "pep-0257", "pep-0484", "pep-0572"]
BASE_URL = "https://peps.python.org/"

@dataclass(frozen=True)
class Section:
    pep: str
    title: str
    section: str
    text: str
    source_url: str


def pep_number(slug: str) -> str:
    return str(int(slug.split("-")[-1]))


def download_pep_html(slug: str) -> tuple[str, str]:
    url = urljoin(BASE_URL, f"{slug}/")
    resp = requests.get(url, timeout=30)
    resp.raise_for_status()
    return resp.text, url


def _clean_text(text: str) -> str:
    text = re.sub(r"\r", "", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def parse_pep_html(slug: str, html: str, source_url: str) -> list[Section]:
    soup = BeautifulSoup(html, "html.parser")
    article = soup.find("section", class_="body") or soup.find("body")
    if article is None:
        return []

    headings = article.find_all(["h2", "h3"])
    sections: list[Section] = []
    for idx, heading in enumerate(headings):
        title = _clean_text(heading.get_text(" ", strip=True))
        if not title:
            continue
        parts = []
        for sib in heading.next_siblings:
            if getattr(sib, "name", None) in {"h2", "h3"}:
                break
            if getattr(sib, "name", None) in {"p", "ul", "ol", "pre", "blockquote"}:
                parts.append(sib.get_text(" ", strip=True))
        text = _clean_text("\n\n".join(parts))
        if len(text) < 40:
            continue
        sections.append(
            Section(
                pep=pep_number(slug),
                title=title,
                section=title,
                text=text,
                source_url=source_url,
            )
        )

    if sections:
        return sections

    main = article.get_text("\n", strip=True)
    return [Section(pep=pep_number(slug), title="Full text", section="Full text", text=_clean_text(main), source_url=source_url)]


def write_corpus(output_dir: Path) -> list[dict[str, str]]:
    output_dir.mkdir(parents=True, exist_ok=True)
    manifest: list[dict[str, str]] = []
    for slug in PEP_SLUGS:
        html, source_url = download_pep_html(slug)
        sections = parse_pep_html(slug, html, source_url)
        records = [section.__dict__ for section in sections]
        out_path = output_dir / f"{slug}.json"
        out_path.write_text(json.dumps(records, indent=2), encoding="utf-8")
        manifest.append({"pep": pep_number(slug), "slug": slug, "source_url": source_url, "file": str(out_path)})
    return manifest


def load_sections(corpus_dir: Path) -> list[Section]:
    sections: list[Section] = []
    for path in sorted(corpus_dir.glob("pep-*.json")):
        for item in json.loads(path.read_text(encoding="utf-8")):
            sections.append(Section(**item))
    return sections
