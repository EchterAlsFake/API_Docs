---
title: "Client — Porntrex API"
summary: "Documents Client behavior, signatures, fields, constraints, and examples for the Porntrex API."
public_url: "https://docs.echteralsfake.me/porntrex/"
aliases:
  - "Porntrex Client"
keywords:
  - "Porntrex"
  - "Client"
  - "get_video"
  - "get_model"
  - "get_channel"
  - "search"
---

# Client — Porntrex API

Documents Client behavior, signatures, fields, constraints, and examples for the Porntrex API.

## URL handling

This version requires `eaf-base-api>=4.3.0`. Model pagination starts at page `01` and continues with `02`, avoiding the duplicate page `00`. Existing sorting and filter parameters are retained, and AJAX requests no longer contain a fixed timestamp.

The main class to interact with the Porntrex scraper ecosystem.

```python
from porntrex_api import Client
from base_api import BaseCore

client = Client()
client_custom = Client(core=BaseCore())
```

## Constructor Parameters
- core BaseCore — Networking core instance (default: `BaseCore()`)

## Methods

## get_video

Fetches metadata for a video URL and returns a populated `Video` object.

```python
await client.get_video(
    url: str,
    load_html: bool = True
) -> Video
```

### Parameters
- url str — The Porntrex video page URL
- load_html bool — If `True` (default), fetches and extracts metadata immediately

### Returns

→ Video

## get_model

Fetches a model profile profile page and returns a populated `Model` object.

```python
await client.get_model(
    url: str,
    load_html: bool = True
) -> Model
```

### Parameters
- url str — The Porntrex model profile page URL
- load_html bool — If `True` (default), fetches and extracts metadata immediately

### Returns

→ Model

## get_channel

Fetches a publisher channel page and returns a populated `Channel` object.

```python
await client.get_channel(
    url: str,
    load_html: bool = True
) -> Channel
```

### Parameters
- url str — The Porntrex channel page URL
- load_html bool — If `True` (default), fetches and extracts metadata immediately

### Returns

→ Channel

## search

Queries Porntrex search and streams video results via an asynchronous generator.

```python
async for result in client.search(
    query: str,
    pages: int | Literal["all"] = 1,
    iterator_config: IteratorConfig | None = None,
    *,
    start_page: int = 1
) -> AsyncGenerator[ScrapeResult[Video], None]
```

### Parameters
- query str — Search query string
- `pages` — A positive page count or `"all"` (default `1`).
- `start_page` — One-based starting page (default `1`).
- iterator_config IteratorConfig | None — Per-iterator concurrency, source loading, ordering, retry, error-mode, and custom-handler settings. The package default loads the `html` source.

### Returns

→ AsyncGenerator[ScrapeResult[Video], None]

## Behavior and edge cases

Search terms are encoded in both the URL path and query string. Search pagination starts at `from=01`. The obsolete fixed cache-buster is no longer sent.

## Related MCP documents

- [Porntrex API getting started](../getting-started.md)
- [Errors and troubleshooting — Porntrex API](../troubleshooting/errors.md)
- [Overview — eaf_base_api](../../eaf-base-api/overview.md)
- [Legal disclaimer for EAF API wrappers](../../legal/disclaimer.md)

## Original public page

- [https://docs.echteralsfake.me/porntrex/](https://docs.echteralsfake.me/porntrex/)
