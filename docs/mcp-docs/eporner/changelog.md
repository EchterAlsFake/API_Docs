---
title: "Changelog — Eporner API"
summary: "Records the versions and documented changes for the Eporner API."
public_url: "https://docs.echteralsfake.me/eporner/"
aliases:
  - "Eporner Changelog"
keywords:
  - "Eporner"
  - "Changelog"
---

# Changelog — Eporner API

Records the versions and documented changes for the Eporner API.

## 3.0.1 — 2026-11-30

- Follow the canonical URL when a profile alias redirects, including when starting on a later page.
- Read channel videos from the channel listing and follow its numbered pages.
- Reject sign-in pages and other HTML responses before writing an MP4.
- Require eaf-base-api 4.3.1 for offsets on aliased profiles.

[PyPI 3.0.1](https://pypi.org/project/unofficial-api-for-eporner/3.0.1/)

## 3.0.0 — 2026-11-15

- Use "all" for a full scan. Profile listings follow numbered navigation as the link window moves, and API search uses the page metadata in its JSON response.

[PyPI 3.0.0](https://pypi.org/project/unofficial-api-for-eporner/3.0.0/)

## 2.5.4 — 2026-11-14

- Keep performer names and URLs together for metadata export.

## 2.5.3 — 2026-10-27
- Fix search pagination so later pages no longer repeat page one. Search queries now preserve reserved characters and Unicode.
- Correct IDs, embed links, keywords, thumbnails and duration types returned by listing parsers.
- Choose a download quality from the requested codec, and handle absolute download URLs correctly.
- Accept more JSON-LD shapes and optional metadata without crashing.
- Recognize German and French profile statistics, localized video paths and missing channels that return HTTP 200.
- Close CLI sessions reliably and report unsuccessful downloads as errors.

[GitHub release and distribution files](https://github.com/EchterAlsFake/unofficial-api-for-eporner/releases/tag/2.5.3) · [PyPI 2.5.3](https://pypi.org/project/unofficial-api-for-eporner/2.5.3/)

Uses the published `eaf-base-api>=4.2.5` dependency.

## 2.4.1
- 2026-09-15 · `3ee78ee` / `6b80518` / `f9fd944` / `01429e8` — Updated dependency to `eaf-base-api>=4.2.0` and adopted centralized request/download error handling. Failed downloads now raise `DownloadFailed` with complete context. Added `BaseProfile`, `Pornstar`, and `Channel` classes with profile video scraping via `videos()`. Added `Client.get_channel()`. Expanded `Video` metadata (dual API/HTML source loading for title, views, embed URL, and thumbnails; `length_seconds` integer type; clean `ResourceGone` exception when videos are deleted or removed).
- 2026-08-14 · `7f1bbac` — Added HTML-backed `tags`, `categories`, and `uploader` fields; renamed `get_available_qualities()` to `video_qualities()`; and made optional pornstar biography fields tolerant of missing page elements.
- 2026-08-11 · `c8f2974` — Added typed `ScrapeResult[Video]` annotations and `py.typed`; fixed the Eporner v2 API URL/list response handling and treated package `NotFound` as a terminal resource error. Default iterator error handling now uses the structured `ScrapeErrorContext`/`ErrorAction` handler.
- 2026-08-08 · `f862f1c` — Replaced all per-method concurrency, loading, ordering, retry, and callback arguments with `IteratorConfig` while preserving eager `("api", "html")` loading.
- 2026-08-07 · `e3c682a` — Migrated to `eaf-base-api>=4.0.0`: explicit request methods, source-aware media loaders, bounded scheduling, deterministic stream cleanup, structured scrape results, and validated extractors.

## Related MCP documents

- [Eporner API getting started](getting-started.md)
- [Errors and troubleshooting — Eporner API](troubleshooting/errors.md)
- [Overview — eaf_base_api](../eaf-base-api/overview.md)
- [Legal disclaimer for EAF API wrappers](../legal/disclaimer.md)

## Original public page

- [https://docs.echteralsfake.me/eporner/](https://docs.echteralsfake.me/eporner/)
