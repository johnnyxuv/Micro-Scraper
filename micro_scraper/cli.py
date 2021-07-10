import argparse
import json
from typing import List

from .core import scrape_text


def parse_args(argv: List[str]) -> argparse.Namespace:
    p = argparse.ArgumentParser(prog="micro-scraper", description="Tiny page scraper")
    p.add_argument("url", help="Target URL")
    p.add_argument("--select", dest="select", default="body", help="CSS selectors, comma separated")
    p.add_argument("--json", dest="json_out", help="Write output JSON to file")
    p.add_argument("--timeout", type=float, default=10.0, help="Request timeout in seconds")
    return p.parse_args(argv)


def main(argv: List[str]) -> int:
    args = parse_args(argv)
    selectors = [s.strip() for s in args.select.split(",") if s.strip()]
    result = scrape_text(args.url, selectors, timeout=args.timeout)
    payload = {"url": result.url, "selectors": result.selectors, "texts": result.texts}
    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)
    else:
        for t in result.texts:
            print(t)
    return 0


if __name__ == "__main__":  # pragma: no cover
    import sys

    raise SystemExit(main(sys.argv[1:]))
