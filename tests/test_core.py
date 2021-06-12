import pytest

from micro_scraper.core import ScrapeResult


def test_scrape_result_dataclass():
    r = ScrapeResult(url="u", selectors=["body"], texts=["x"])
    assert r.url == "u"
    assert r.selectors == ["body"]
    assert r.texts == ["x"]

