---
title: "Iteration and ScrapeResult — TNAFlix API"
summary: "Documents Iteration and ScrapeResult behavior, signatures, fields, constraints, and examples for the TNAFlix API."
public_url: "https://docs.echteralsfake.me/tnaflix/"
aliases:
  - "TNAFlix Iteration and ScrapeResult"
keywords:
  - "TNAFlix"
  - "Iteration and ScrapeResult"
  - "succeeded"
  - "unwrap"
  - "item"
  - "error"
  - "stage"
---

# Iteration and ScrapeResult — TNAFlix API

Documents Iteration and ScrapeResult behavior, signatures, fields, constraints, and examples for the TNAFlix API.

Iterators yield `ScrapeResult` containers encapsulating item success or typed error details:

```python
async for result in client.search("college", pages=2):
    if result.succeeded:
        video = result.unwrap()
        print(f"Found: {video.title}")
    else:
        print(f"Stage {result.stage} error: {result.error}")
```

## Pagination

Paginated listings start at page one and fetch one source page by default. Use `pages="all"` for the remaining listing or `pages=2, start_page=3` to request pages three and four. Page counts and offsets must be positive integers. The only string accepted for `pages` is `"all"`.

A paginated stream raises or yields a failed page or item according to `IteratorConfig`. On these streams, `ErrorMode.SKIP` yields the error so callers can see that the scan is incomplete. Call `result.unwrap()` to get the item or raise the stored error.

[PaginatedStream and its summary](../../eaf-base-api/reference/scrape-stream-and-result.md#paginatedstream)

## ScrapeResult Attributes

## succeeded

Type: bool; Description: Whether the scraping task succeeded

## unwrap

Type: Video; Description: Returns the parsed item or raises the underlying exception

## item

Type: Video | None; Description: Parsed video object on success

## error

Type: ScrapeOperationError | None; Description: Typed failure when unsuccessful

## stage

Type: ScrapeStage; Description: Stage where execution occurred: PAGE or ITEM

## Related MCP documents

- [TNAFlix API getting started](../getting-started.md)
- [IteratorConfig — eaf_base_api](../../eaf-base-api/configuration/iterator-config.md)
- [ScrapeStream and ScrapeResult — eaf_base_api](../../eaf-base-api/reference/scrape-stream-and-result.md)
- [RetryPolicy and custom error handling — eaf_base_api](../../eaf-base-api/guides/retry-and-error-handling.md)
- [Errors and troubleshooting — TNAFlix API](../troubleshooting/errors.md)
- [Overview — eaf_base_api](../../eaf-base-api/overview.md)
- [Legal disclaimer for EAF API wrappers](../../legal/disclaimer.md)

## Original public page

- [https://docs.echteralsfake.me/tnaflix/](https://docs.echteralsfake.me/tnaflix/)
