---
title: "Iteration and ScrapeResult — Thumbzilla API"
summary: "Documents Iteration and ScrapeResult behavior, signatures, fields, constraints, and examples for the Thumbzilla API."
public_url: "https://docs.echteralsfake.me/thumbzilla/"
aliases:
  - "Thumbzilla Iteration and ScrapeResult"
keywords:
  - "Thumbzilla"
  - "Iteration and ScrapeResult"
  - "stage"
  - "url"
  - "page_index"
  - "item_index"
  - "attempts"
  - "item"
  - "error"
  - "succeeded"
  - "unwrap"
---

# Iteration and ScrapeResult — Thumbzilla API

Documents Iteration and ScrapeResult behavior, signatures, fields, constraints, and examples for the Thumbzilla API.

A missing main video container raises `ValueError` instead of returning an empty successful extraction. During iteration, `Helper` logs the page URL and traceback, then applies the page retry/error policy; a terminal failure is a `PageFetchError` when raised or yielded. An existing container with no matching videos can still produce an empty result.

All concurrently iterated methods accept one `IteratorConfig` policy and yield immutable `ScrapeResult[Video]` values. The package default loads `html`. A supplied configuration replaces that default, so include `load_specific_sources=("html",)` and `page_error_mode=ErrorMode.YIELD` when preserving both behaviors; the example in this document deliberately opts into yielding page failures.

```python
from base_api import ErrorAction, ErrorMode, ResultOrder, RetryPolicy, ScrapeErrorContext
from base_api.modules.config import IteratorConfig

async def handle_error(context: ScrapeErrorContext) -> ErrorAction:
    if context.attempt < context.max_attempts:
        return ErrorAction.RETRY
    return ErrorAction.YIELD

iterator_config = IteratorConfig(
    max_page_concurrency=2,
    max_item_concurrency=8,
    order=ResultOrder.ORIGINAL,
    load_specific_sources=("html",),
    page_retry=RetryPolicy(max_attempts=4, base_delay=0.5, jitter=0.25),
    item_retry=RetryPolicy(max_attempts=4, base_delay=0.5, jitter=0.25),
    page_error_mode=ErrorMode.YIELD,
    item_error_mode=ErrorMode.YIELD,
    page_error_handler=handle_error,
    item_error_handler=handle_error,
)

async for result in pornstar.get_videos(
    pages=3, iterator_config=iterator_config
):
    if result.succeeded:
        video = result.unwrap()
        print(video.title)
    else:
        print(result.stage, result.url, result.attempts, result.error)
```

## Pagination

Paginated listings start at page one and fetch one source page by default. Use `pages="all"` for the remaining listing or `pages=2, start_page=3` to request pages three and four. Page counts and offsets must be positive integers. The only string accepted for `pages` is `"all"`.

A paginated stream raises or yields a failed page or item according to `IteratorConfig`. On these streams, `ErrorMode.SKIP` yields the error so callers can see that the scan is incomplete. Call `result.unwrap()` to get the item or raise the stored error.

[PaginatedStream and its summary](../../eaf-base-api/reference/scrape-stream-and-result.md#paginatedstream)

## ScrapeResult Attributes

## stage

Type: ScrapeStage; Description: PAGE or ITEM

## url

Type: str; Description: The page or item target URL

## page_index

Type: int; Description: Zero-based source-page index

## item_index

Type: int | None; Description: Zero-based item index; None for page failures

## attempts

Type: int; Description: Number of attempts consumed

## item

Type: Video | None; Description: The loaded item on success

## error

Type: ScrapeOperationError | None; Description: The typed terminal error on failure

## succeeded

Type: bool; Description: True when the result contains an item

## unwrap

Type: Video; Description: Returns the item or raises its terminal error

## Site limits

A channel can advertise page 101 after page 100 and return HTTP 404 for it. The stream reports the failure. A full scan requires the site to serve every advertised page.

## Related MCP documents

- [Thumbzilla API getting started](../getting-started.md)
- [IteratorConfig — eaf_base_api](../../eaf-base-api/configuration/iterator-config.md)
- [ScrapeStream and ScrapeResult — eaf_base_api](../../eaf-base-api/reference/scrape-stream-and-result.md)
- [RetryPolicy and custom error handling — eaf_base_api](../../eaf-base-api/guides/retry-and-error-handling.md)
- [Errors and troubleshooting — Thumbzilla API](../troubleshooting/errors.md)
- [Overview — eaf_base_api](../../eaf-base-api/overview.md)
- [Legal disclaimer for EAF API wrappers](../../legal/disclaimer.md)

## Original public page

- [https://docs.echteralsfake.me/thumbzilla/](https://docs.echteralsfake.me/thumbzilla/)
