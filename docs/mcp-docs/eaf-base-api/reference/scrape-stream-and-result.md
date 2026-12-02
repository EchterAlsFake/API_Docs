---
title: "ScrapeStream and ScrapeResult — eaf_base_api"
summary: "Documents ScrapeStream and ScrapeResult behavior, signatures, fields, constraints, and examples for the eaf_base_api API."
public_url: "https://docs.echteralsfake.me/eaf_base_api/"
aliases:
  - "base API ScrapeStream and ScrapeResult"
  - "eaf base ScrapeStream and ScrapeResult"
keywords:
  - "eaf_base_api"
  - "base_api"
  - "ScrapeStream and ScrapeResult"
  - "ScrapeResult"
  - "stage"
  - "url"
  - "attempts"
  - "item"
  - "error"
  - "succeeded"
  - "unwrap"
  - "PaginatedStream"
  - "PaginationSummary"
  - "start_page"
---

# ScrapeStream and ScrapeResult — eaf_base_api

Documents ScrapeStream and ScrapeResult behavior, signatures, fields, constraints, and examples for the eaf_base_api API.

## ScrapeResult

`ScrapeResult` uses the shared behavior documented in this reference.

`Helper.iterator()` returns a lazily started `ScrapeStream` async context manager. For convenient direct iteration without manually managing context lifecycles, `scrape_stream()` provides an `AsyncGenerator[ScrapeResult[T], None]` that handles internal stream lifecycle automatically.

```python
# Direct iteration via scrape_stream() async generator
from base_api import scrape_stream

async for result in scrape_stream(
    target_page_urls=page_urls,
    item_extractor=extractor,
    iterator_config=iterator_config,
    core=core,
):
    if not result.succeeded:
        print(result.stage, result.url, result.error)
        continue
    media = result.unwrap()  # Returns T or raises result.error

# Alternatively, using Helper.iterator() with an async context manager
stream = helper.iterator(
    target_page_urls=page_urls,
    item_extractor=extractor,
    iterator_config=iterator_config,
)

async with stream:
    async for result in stream:
        if not result.succeeded:
            print(result.stage, result.url, result.error)
            continue
        media = result.unwrap()
```

**Generator vs Context Manager**
`scrape_stream()` is an async generator: use `async for result in scrape_stream(...):` directly without an `async with` block. In contrast, `Helper.iterator()` returns a `ScrapeStream` context manager which supports `async with stream:` to guarantee background worker cancellation if the loop exits early.

## stage

Description: ScrapeStage.PAGE or ScrapeStage.ITEM

## url

Description: Page or item URL associated with this outcome

## attempts

Description: Number of attempts consumed

## item

Description: Loaded media on success, otherwise None

## error

Description: Typed PageFetchError / ItemFetchError on yielded failure

## succeeded

Description: True exactly when the result contains an item

## unwrap

Description: Return the item or raise the stored typed scrape error

## PaginatedStream

Since 4.3.0, provider listings can use `paginated_stream()` to discover pages
from the actual responses. The provider supplies a page URL builder, an item
extractor, and a navigation callback that returns `PageInfo`. Requests advance
one source page at a time and item processing respects `IteratorConfig`.

`pages=1` and `start_page=1` request the first source page. A positive
`pages` limits the number of pages from the one-based `start_page`.
`pages="all"` follows the exposed listing until it ends. Page and item failures
configured as `ErrorMode.SKIP` are yielded on paginated streams. An advertised
next page that fails is a scan error. A provider may treat a failure on a
speculative boundary request as the end of the listing.

Use `async with` or call `aclose()` when you stop early. When a method directly
returns a `PaginatedStream`, inspect `stream.summary` after iteration.
Some providers wrap the stream in their own iterator and expose only the results.

| `summary.status` | Meaning |
| --- | --- |
| `exhausted` | The exposed listing ended and the scan recorded no errors. |
| `limit_reached` | The requested page count ended the scan. |
| `incomplete` | A page or item failure left a gap in the results. |
| `failed` | An error stopped iteration. |
| `cancelled` | The stream closed before completion. |

`summary.pages` counts processed source pages. `summary.last_page` is the
last processed one-based page number. `ScrapeResult.page_index` is zero-based
relative to the requested start.

## Related MCP documents

- [Overview — eaf_base_api](../overview.md)
- [Error reference — eaf_base_api](../troubleshooting/errors.md)
- [EAF Python API documentation overview](../../overview.md)

## Original public page

- [https://docs.echteralsfake.me/eaf_base_api/](https://docs.echteralsfake.me/eaf_base_api/)
