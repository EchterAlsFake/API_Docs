---
title: "Changelog — XNXX API"
summary: "Records the versions and documented changes for the XNXX API."
public_url: "https://docs.echteralsfake.me/xnxx/"
aliases:
  - "XNXX Changelog"
keywords:
  - "XNXX"
  - "Changelog"
---

# Changelog — XNXX API

Records the versions and documented changes for the XNXX API.

## 3.0.0 — 2026-11-15

- Use one-based offsets for search and profile videos. Use the profile feed's page size and count to find the last page.

[PyPI 3.0.0](https://pypi.org/project/unofficial-api-for-xnxx/3.0.0/)

## 2.4.5 — 2026-11-14

- Use structured upload dates when present and leave the date empty when the page only supplies a comment timestamp.

## 2.4.4 — 2026-10-27
- Encode search terms as one path segment, including literal slashes and hashes.
- Read video metadata from JSON-LD arrays and graph objects.
- Handle empty profiles without dividing by zero and close profile scrapers when iteration stops early.
- Close CLI sessions and report unsuccessful downloads as errors.

[GitHub release and distribution files](https://github.com/EchterAlsFake/unofficial-api-for-xnxx/releases/tag/2.4.4) · [PyPI 2.4.4](https://pypi.org/project/unofficial-api-for-xnxx/2.4.4/)

Uses the published `eaf-base-api>=4.2.5` dependency.

## 2.4.1 — 2026-09-15
- `6857235` / `0ee8040` — Adopted shared request and download error handling with `base_api.modules.provider` (requiring `eaf-base-api>=4.2.0`). Failed downloads now raise `DownloadFailed` with complete context. Added layout anchor validations to detect page structure changes. Implemented robust fallback parsing for ld+json and HTML metadata (title, description, thumbnail, publish date, length, views, author, tags). Cleaned up log messages when paginating user videos.

## 2.4.1 — 2026-08-14
- `af53c16` — Added HTML-backed `Video.author` and `Video.tags` fields.

## 2.4 — 2026-08-11
- `1d57554` — Prefixed search-result links with `https://xnxx.com`, added generic `ScrapeResult[Video]` typing and the PEP 561 `py.typed` marker, left iterator retry policies unset so they resolve from `RuntimeConfig`, and released 2.4.

## 2.3 — 2026-08-08
- `45c4e90` — Consolidated `User.videos()` and `Client.search_videos()` pagination, concurrency, source loading, retry, ordering, and error controls into `IteratorConfig`.

## 2.3 migration — 2026-08-07
- `0bf61e5` — Migrated to the eaf_base_api v4 request and scraping model: `fetch_text()`/`request()`, structured exceptions, source-aware media loading, typed scrape streams/results, and bounded retries.

## Related MCP documents

- [XNXX API getting started](getting-started.md)
- [Errors and troubleshooting — XNXX API](troubleshooting/errors.md)
- [Overview — eaf_base_api](../eaf-base-api/overview.md)
- [Legal disclaimer for EAF API wrappers](../legal/disclaimer.md)

## Original public page

- [https://docs.echteralsfake.me/xnxx/](https://docs.echteralsfake.me/xnxx/)
