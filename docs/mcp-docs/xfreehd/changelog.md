---
title: "Changelog — XFreeHD API"
summary: "Records the versions and documented changes for the XFreeHD API."
public_url: "https://docs.echteralsfake.me/xfreehd/"
aliases:
  - "XFreeHD Changelog"
keywords:
  - "XFreeHD"
  - "Changelog"
  - "d41c536"
  - "bf40a03"
---

# Changelog — XFreeHD API

Records the versions and documented changes for the XFreeHD API.

## 2.0.1 — 2026-11-30

- Scope the fallback rating to the requested video so a private page cannot pick up a recommendation's rating.

[PyPI 2.0.1](https://pypi.org/project/unofficial-api-for-xfreehd/2.0.1/)

## 2.0.0 — 2026-11-15

- Add one-based offsets and full scans to video search. Album image aggregation accepts a page count and offset and still fetches the full album by default.

[PyPI 2.0.0](https://pypi.org/project/unofficial-api-for-xfreehd/2.0.0/)

## 1.7.4 — 2026-10-27
- Normalize bare IDs, relative paths and embed links for videos and albums.
- Return the available video qualities consistently and accept numeric quality aliases.
- Expose private-video status and tolerate optional ratings and duration metadata.
- Handle empty albums safely and reject invalid image page numbers.
- Encode search terms and support sorting and time-frame options.
- Add async client lifecycle support and improve missing-file handling in the CLI.

[GitHub release and distribution files](https://github.com/EchterAlsFake/unofficial-api-for-xfreehd/releases/tag/1.7.4) · [PyPI 1.7.4](https://pypi.org/project/unofficial-api-for-xfreehd/1.7.4/)

Uses the published `eaf-base-api>=4.2.5` dependency.

## 1.7.1 — 2026-09-15
- `a728c0e` / `b18b650` / `fb5e92c` — Adopted shared request and download error handling from `base_api.modules.provider` (requiring `eaf-base-api>=4.2.0`). Failed downloads now raise `DownloadFailed` with complete diagnostic context. Expanded `Video` metadata with `author_thumbnail`, `author_url`, `author_subscribers`, `embed_url`, and `rating`. Cleanly report removed or unavailable videos via `ResourceGone`. Added robust fallback selectors and offline extraction unit tests.

## 1.7.1 — 2026-08-14 `264b618`
- Added `Video.video_qualities()` for consumers that need numeric quality tiers for the current one- or two-CDN layouts.

## d41c536
- Added the `py.typed` marker and changed unset iterator retry policies to resolve from the live `RuntimeConfig`.
- Updated the package version from 1.6 to 1.7.

## IteratorConfig synchronization — 2026-08-08 `5f55f07`
- Replaced the legacy per-call iterator arguments with `IteratorConfig`.
- Preserved the required `html` source loading for search results.

## bf40a03
- Migrated to eaf-base-api 4.x with explicit request methods and source-aware media loading.
- Added bounded retries, structured errors, extractor validation, improved concurrency, and deterministic stream cleanup.
- Removed obsolete compatibility code and adopted the current `ScrapeResult` model.

## Related MCP documents

- [XFreeHD API getting started](getting-started.md)
- [Errors and troubleshooting — XFreeHD API](troubleshooting/errors.md)
- [Overview — eaf_base_api](../eaf-base-api/overview.md)
- [Legal disclaimer for EAF API wrappers](../legal/disclaimer.md)

## Original public page

- [https://docs.echteralsfake.me/xfreehd/](https://docs.echteralsfake.me/xfreehd/)
