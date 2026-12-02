---
title: "Playlist — Thumbzilla API"
summary: "Documents Playlist behavior, signatures, fields, constraints, and examples for the Thumbzilla API."
public_url: "https://docs.echteralsfake.me/thumbzilla/"
aliases:
  - "Thumbzilla Playlist"
keywords:
  - "Thumbzilla"
  - "Playlist"
  - "get_videos"
  - "url"
  - "title"
  - "author_name"
  - "rating_percent"
  - "rating_count"
  - "views"
  - "videos_count"
---

# Playlist — Thumbzilla API

Documents Playlist behavior, signatures, fields, constraints, and examples for the Thumbzilla API.

dataclass Inherits from `BaseMedia`. Represents a user-curated playlist.

## Attributes

## url

Type: str; Description: The playlist URL

## title

Type: str | None; Description: Playlist title

## author_name

Type: str | None; Description: Name of the author

## rating_percent

Type: str | None; Description: User rating percentage

## rating_count

Type: str | None; Description: Total rating count

## views

Type: str | None; Description: Number of playlist views

## videos_count

Type: str | None; Description: Total videos count

## Methods

## get_videos

Yields video scrape results nested inside this playlist.

```python
async for result in playlist.get_videos(
    pages: int | Literal["all"] = 1,
    iterator_config: IteratorConfig | None = None,
    *,
    start_page: int = 1
) -> AsyncGenerator[ScrapeResult[Video], None]
```

### Parameters
- `pages` — A positive page count or `"all"` (default `1`).
- `start_page` — One-based starting page (default `1`).
- iterator_config IteratorConfig | None — Complete iterator policy. The package default loads the `html` source.

### Returns

→ AsyncGenerator[ScrapeResult[Video], None]

## Behavior and edge cases

Optional playlist fields can be `None`, including on partial or empty pages. Parser and filtered-pagination regressions are covered offline. Current live playlist support remains unverified without a public fixture.

## Related MCP documents

- [Thumbzilla API getting started](../getting-started.md)
- [Errors and troubleshooting — Thumbzilla API](../troubleshooting/errors.md)
- [Overview — eaf_base_api](../../eaf-base-api/overview.md)
- [Legal disclaimer for EAF API wrappers](../../legal/disclaimer.md)

## Original public page

- [https://docs.echteralsfake.me/thumbzilla/](https://docs.echteralsfake.me/thumbzilla/)
