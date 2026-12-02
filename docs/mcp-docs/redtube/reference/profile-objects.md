---
title: "Profile objects — Redtube API"
summary: "Documents Profile objects behavior, signatures, fields, constraints, and examples for the Redtube API."
public_url: "https://docs.echteralsfake.me/redtube/"
aliases:
  - "Redtube Profile objects"
keywords:
  - "Redtube"
  - "Profile objects"
  - "get_videos"
  - "get_playlists"
  - "User"
  - "Pornstar"
  - "Amateur"
  - "url"
  - "name"
  - "pornstar_information"
---

# Profile objects — Redtube API

Documents Profile objects behavior, signatures, fields, constraints, and examples for the Redtube API.

## User

`User` uses the shared behavior documented in this reference.

## Pornstar

`Pornstar` uses the shared behavior documented in this reference.

## Amateur

`Amateur` uses the shared behavior documented in this reference.

Scraper objects representing creators, actors, and registered users share metadata hierarchies (`UserHelper`).

## Attributes

## url

Type: str; Description: Profile page URL

## name

Type: str | None; Description: Username / profile display name

## pornstar_information

Type: dict | None; Description: Sidebar stat parameters (only populated for Pornstar objects)

## Methods

## get_videos

Yields videos uploaded by or featuring this profile.

```python
async for result in user.get_videos(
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

## get_playlists

Yields playlists created by the user. **Available for User objects only.**

```python
async for result in user.get_playlists(
    pages: int | Literal["all"] = 1,
    iterator_config: IteratorConfig | None = None,
    *,
    start_page: int = 1
) -> AsyncGenerator[ScrapeResult[Playlist], None]
```

### Parameters
- `pages` — A positive page count or `"all"` (default `1`).
- `start_page` — One-based starting page (default `1`).
- iterator_config IteratorConfig | None — Optional v4 iterator policy. The default eagerly loads each playlist's `html` source.

### Returns

→ AsyncGenerator[ScrapeResult[Playlist], None]

## Public user feeds

`User.get_videos()` reads the video tab’s JSON feed. RedTube can require an authorized session for this feed. A successful feed with zero entries is empty. HTTP 401 is reported as an access failure.

## Related MCP documents

- [Redtube API getting started](../getting-started.md)
- [Errors and troubleshooting — Redtube API](../troubleshooting/errors.md)
- [Overview — eaf_base_api](../../eaf-base-api/overview.md)
- [Legal disclaimer for EAF API wrappers](../../legal/disclaimer.md)

## Original public page

- [https://docs.echteralsfake.me/redtube/](https://docs.echteralsfake.me/redtube/)
