---
title: "Changelog — SpankBang API"
summary: "Records the versions and documented changes for the SpankBang API."
public_url: "https://docs.echteralsfake.me/spankbang/"
aliases:
  - "SpankBang Changelog"
keywords:
  - "SpankBang"
  - "Changelog"
---

# Changelog — SpankBang API

Records the versions and documented changes for the SpankBang API.

## 3.0.0 — 2026-11-15

- Use positive one-based offsets for search and profile videos. Follow the listing's own navigation for a full scan.

[PyPI 3.0.0](https://pypi.org/project/unofficial-api-for-spankbang/3.0.0/)

## 2.4.4 — 2026-10-27
- Build independent search page URLs and preserve special characters in search terms.
- Use conservative default listing concurrency and standard navigation headers.
- Keep each RAW download URL paired with its resolution and support numeric and named quality choices.
- Select RAW mode when only a RAW configuration is supplied, and add the --raw CLI flag.
- Normalize bare, embed and play links and handle regional profile paths and statistics.
- Improve thumbnail, duration and stream-data parsing across the supported page layouts.

[GitHub release and distribution files](https://github.com/EchterAlsFake/unofficial-api-for-spankbang/releases/tag/2.4.4) · [PyPI 2.4.4](https://pypi.org/project/unofficial-api-for-spankbang/2.4.4/)

Uses the published `eaf-base-api>=4.2.5` dependency.

## 2.4.1 — 2026-09-15
- `35024f6` / `9ab9185` — Adopted shared request and download error handling with `base_api.modules.provider` (requiring `eaf-base-api>=4.2.0`). Failed downloads now raise `DownloadFailed` with complete context. Added 4K resolution support (sorted as 2160p) for video scraping and downloads. Upgraded scraper selectors across video, channel, creator, and pornstar pages with robust fallbacks and `data-testid` attributes. Enhanced `stream_data` regex parsing and added offline extraction unit tests.

## 2.4.1 — 2026-08-14
- `18a8f15` / `5871e80` — Updated request headers and forced HTTP/3 for newly initialized client sessions to restore access after upstream 403 responses.

## 2.3 — 2026-08-11
- `809909a` / `71e71f6` — Added the PEP 561 `py.typed` marker, left iterator retry policies unset so they resolve from `RuntimeConfig`, and removed a temporary local package-source setting from the published configuration.

## 2.3 — 2026-08-08
- `e63c384` — Consolidated profile and search iterator concurrency, ordering, source loading, retry, and error controls into `IteratorConfig`.

## 2.3 migration — 2026-08-07
- `2f1c01d` — Migrated to the eaf_base_api v4 request and scraping model: `fetch_text()`/`request()`, structured exceptions, source-aware media loading, typed scrape streams/results, bounded retries, and field-aware loading before downloads.

## Related MCP documents

- [SpankBang API getting started](getting-started.md)
- [Errors and troubleshooting — SpankBang API](troubleshooting/errors.md)
- [Overview — eaf_base_api](../eaf-base-api/overview.md)
- [Legal disclaimer for EAF API wrappers](../legal/disclaimer.md)

## Original public page

- [https://docs.echteralsfake.me/spankbang/](https://docs.echteralsfake.me/spankbang/)
