---
title: "User — XNXX API"
summary: "Documents User behavior, signatures, fields, constraints, and examples for the XNXX API."
public_url: "https://docs.echteralsfake.me/xnxx/"
aliases:
  - "XNXX User"
keywords:
  - "XNXX"
  - "User"
  - "videos"
  - "url"
  - "total_videos_count"
  - "total_pages_count"
  - "total_videos_views"
---

# User — XNXX API

Documents User behavior, signatures, fields, constraints, and examples for the XNXX API.

dataclass Inherits from `BaseMedia`. Represents an XNXX user profile containing upload statistics and video iterations.

## Attributes

## url

Type: str; Description: The user profile URL

## total_videos_count

Type: int | None; Description: Total uploaded videos

## total_pages_count

Type: int | None; Description: Total number of paginated video list pages

## total_videos_views

Type: str | None; Description: Total views across all uploads

## Methods

## videos

Asynchronously iterates over videos uploaded by the user, navigating page-by-page.

```python
async for result in user.videos(
    pages: int | Literal["all"] = 1,
    iterator_config: IteratorConfig | None = None,
    *,
    start_page: int = 1
) -> AsyncGenerator[ScrapeResult[Video], None]
```

### Parameters
- `pages` — A positive page count or `"all"` (default `1`).
- `start_page` — One-based starting page (default `1`).
- iterator_config IteratorConfig | None — Optional v4 iterator policy. The default eagerly loads each video's `html` source.

### Returns

→ AsyncGenerator[ScrapeResult[Video], None]

## Behavior and edge cases

Empty profiles with zero or missing per-page counts are handled without division by zero. Closing a profile generator closes its inner scraper immediately.

## Related MCP documents

- [XNXX API getting started](../getting-started.md)
- [Errors and troubleshooting — XNXX API](../troubleshooting/errors.md)
- [Overview — eaf_base_api](../../eaf-base-api/overview.md)
- [Legal disclaimer for EAF API wrappers](../../legal/disclaimer.md)

## Original public page

- [https://docs.echteralsfake.me/xnxx/](https://docs.echteralsfake.me/xnxx/)
