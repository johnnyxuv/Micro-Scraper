from dataclasses import dataclass
from typing import List, Optional

import sys

try:
    import requests
    from bs4 import BeautifulSoup  # type: ignore
except Exception:
    requests = None  # type: ignore
    BeautifulSoup = None  # type: ignore


@dataclass
class ScrapeResult:
    url: str
    selectors: List[str]
    texts: List[str]


def _ensure_deps():
    if requests is None or BeautifulSoup is None:
        raise RuntimeError(
            "Dependencies missing. Install with: pip install requests beautifulsoup4"
        )


def scrape_text(url: str, selectors: Optional[List[str]] = None, timeout: float = 10.0) -> ScrapeResult:
    _ensure_deps()
    sel = selectors or ["body"]
    resp = requests.get(
        url,
        timeout=timeout,
        headers={"User-Agent": "micro-scraper/0.0.1"},
    )
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")
    found: List[str] = []
    for s in sel:
        for el in soup.select(s):
            txt = el.get_text(" ", strip=True)
            if txt:
                found.append(txt)
    return ScrapeResult(url=url, selectors=sel, texts=found)
