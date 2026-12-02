---
title: "Changelog — PornHub API"
summary: "Records the versions and documented changes for the PornHub API."
public_url: "https://docs.echteralsfake.me/pornhub/"
aliases:
  - "PornHub Changelog"
keywords:
  - "PornHub"
  - "Changelog"
---

# Changelog — PornHub API

Records the versions and documented changes for the PornHub API.

## 6.0.3 — 2026-11-27

- Keep the channel's selected sort and language host when following its own video list.
- Preserve the caller's routing and playback restrictions when a download refreshes its sources.

[PyPI 6.0.3](https://pypi.org/project/unofficial-api-for-pornhub/6.0.3/)

## 6.0.2 — 2026-11-25

- New sessions no longer set cookies that assert age or access status.

## 6.0.1 — 2026-11-17

- Follow pagination when an uploads tab resolves to the same profile's main videos tab.

## 6.0.0 — 2026-11-15

- Use "all" for full listings and start_page for one-based offsets across search, profiles, and supported account feeds.

## 5.4.8 — 2026-11-14

- Reject a Short page that omits the requested Short instead of returning another item from the page.

## 5.4.7 — 2026-11-12

- Refresh expired HLS sources when playback requests fail.

## 5.4.6 — 2026-10-27
- Parse HubTraffic search results as JSON instead of treating them as HTML.
- Use the correct upload and GIF routes for regular users, with more resilient profile listing extraction.
- Fix photo extension parsing and album downloads to directory paths.
- Accept bare viewkeys, relative video links and embed URLs.
- Expose author helpers consistently across videos, shorts and GIFs, including channel authors.
- Read localized profile statistics and route more supported media types through the CLI.

[GitHub release and distribution files](https://github.com/EchterAlsFake/unofficial-api-for-pornhub/releases/tag/v5.4.6) · [PyPI 5.4.6](https://pypi.org/project/unofficial-api-for-pornhub/5.4.6/)

Uses the published `eaf-base-api>=4.2.5` dependency.

## 5.4.3 — 2026-09-15
- `d3c8743` / `81e4629` / `d034cf2` — Adopted centralized request and download error handling from `base_api.modules.provider` (requiring `eaf-base-api>=4.2.0`). Failed downloads now raise `DownloadFailed` with full context. Added dedicated `Pornstar` class inheriting from `UserHelper` and `client.get_pornstar()`. Greatly expanded `Short` metadata with 15 new attributes (duration, categories, tags, is_verified, like/dislike counts and info, token, author ID/type, external links, preview URLs). Added comprehensive unit test suites covering `Short`, `User`, `Album`, `Channel`, `Gif`, `Playlist`, and `Video`. Removed redundant code and streamlined scraping logic.

## 5.4.3 — 2026-09-06
- `f8bbe99` — Introduced `PornhubAPIError` base exception class (inheriting from `Exception`) for all library errors; converted `GifPendingReview` and `VideoDisabled` to inherit from `PornhubAPIError` instead of `BaseException`. Removed redundant `SubscriptionHelper` class. Refactored scrape methods (`get_videos`, `get_uploads`, `get_gifs`, search, and account iterators) to return `AsyncGenerator[ScrapeResult, None]` directly. Added default `pages=1` to `Album.get_photos()` and removed `ProcessPoolExecutor` overhead. Fixed `Short.get_video()` by removing invalid `@property` decorator from the async method. Updated `Video.likes` type annotation to `int | str | None`. Consolidated HLS download handling via `_download_hls`. Streamlined HTML parsing extractors with Lexbor CSS selectors and URL deduplication. Refactored CLI URL handler dispatch and argument options. Announced native MCP documentation server support.
- `5553a68` / `56578f3` — Removed the wrapper's hard-coded User-Agent from default headers and replaced constructor-triggered background login with the awaited `Client.create(..., login=True)` factory method, setting default `core=None` to instantiate independent networking cores.
- `50f41e3` / `8cfac95` — Corrected aspect ratio calculation in `estimate_width` for HLS variants providing height without width.

## 5.4.1 — 2026-08-13
- `fe1d38f` — Added the HTML-backed `UserHelper.name` field with selectors for both supported profile layouts.

## 5.4 — 2026-08-11
- `68f6a65` / `b16c2ea` — Sanitized Short, GIF, and Video download titles to prevent path traversal and illegal filenames, then released 5.4.
- `6a5c064` — Added generic `ScrapeStream`/`ScrapeResult` typing and the PEP 561 `py.typed` marker; iterator retry fields remain unset so they resolve from `RuntimeConfig`.

## 5.3.1 fixes — 2026-08-10
- `1acf957` — Made iterator source loading opt-in by default, fixed profile `/videos` URL construction, separated upload/model/playlist extractors for richer structured results and deduplication, tolerated missing playlist descriptions, and corrected count parsing (issues #96, #97, and #98).

## 5.3.1 iterator synchronization — 2026-08-08
- `69bffd6` — Consolidated iterator concurrency, ordering, source loading, retry, and error controls into `IteratorConfig`.

## 5.3.1 v4 migration — 2026-08-07
- `7142475` — Migrated to the eaf_base_api v4 request and scraping model: `fetch_text()`/`request()`, structured exceptions, source-aware media loading, typed scrape streams/results, and bounded retries.

## 5.3.1 — 2026-08-06
- `f93c3eb` — Fixed `Video.author(load_html)`, corrected the CLI entry point, and released the 5.3.1 patch.

## Related MCP documents

- [PornHub API getting started](getting-started.md)
- [Errors and troubleshooting — PornHub API](troubleshooting/errors.md)
- [Overview — eaf_base_api](../eaf-base-api/overview.md)
- [Legal disclaimer for EAF API wrappers](../legal/disclaimer.md)

## Original public page

- [https://docs.echteralsfake.me/pornhub/](https://docs.echteralsfake.me/pornhub/)
