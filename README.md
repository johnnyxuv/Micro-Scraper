# Micro-Scraper

Tiny, pragmatic web page scraper for quick one-off tasks.

It focuses on:
- Simple CLI that fetches a URL
- CSS selector based extraction
- JSON and plain text outputs

This is a solo, hobby project — expect small, iterative improvements.

## Quick glance

```
micro-scraper https://example.com --select "h1, p" --json out.json
```

## Roadmap (loose)
- v0: Minimal fetch + selector + text output
- v0.1: JSON output and file save
- v0.2: Basic retries and timeouts
- v0.3: Simple tests + fixtures
- v0.4: CLI polish and helpful errors

## Install (editable)

```
pip install -e .
```

## License
MIT
