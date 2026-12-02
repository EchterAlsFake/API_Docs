---
title: "Changelog — eaf_base_api"
summary: "Records the versions and documented changes for the eaf_base_api API."
public_url: "https://docs.echteralsfake.me/eaf_base_api/"
aliases:
  - "base API Changelog"
  - "eaf base Changelog"
keywords:
  - "eaf_base_api"
  - "base_api"
  - "Changelog"
---

# Changelog — eaf_base_api

Records the versions and documented changes for the eaf_base_api API.

## 4.3.1 — 2026-11-30

- Build the starting page URL after first-page validation so providers can use the canonical listing URL.

[PyPI 4.3.1](https://pypi.org/project/eaf-base-api/4.3.1/)

## 4.3.0 — 2026-11-15

- Add lazy listing pagination with one-based offsets, explicit page limits, and a stream summary.
- Keep page and item failures visible on paginated streams. Reuse each listing response for navigation and extraction.

[PyPI 4.3.0](https://pypi.org/project/eaf-base-api/4.3.0/)

## 4.2.6 — 2026-11-05

- Run FFmpeg without an inherited console input handle during Windows GUI downloads and metadata writes.

## 4.2.5 — 2026-10-27
- Keep URLs containing percent escapes from breaking contextual log formatting.
- Sanitize automatic download filenames and use a safe fallback when a title is missing.
- Include the resumable RAW downloader updates previously present only in the source checkout.

[GitHub release and distribution files](https://github.com/EchterAlsFake/eaf_base_api/releases/tag/v4.2.5) · [PyPI 4.2.5](https://pypi.org/project/eaf-base-api/4.2.5/)

Date / Version| Changes since 3.3.3
---|---
**2026-10-16 — 4.2.0**|  Replaced PyAV (`av`) remuxing with direct FFmpeg execution in `base_api.modules.ffmpeg` (`find_ffmpeg`, `has_ffmpeg`, `remux_ts_to_mp4`, `write_metadata_tags`) and added single-pass HLS remuxing with MP4 metadata & cover-art embedding via `DownloadConfigHLS(metadata=..., thumbnail=...)` and `DownloadReport.metadata_written`. Added `RuntimeConfig.ffmpeg_path` and `MetadataWriteError`. Centralized provider request and download helpers in `base_api.modules.provider` (`fetch_content`, `download_errors`, `prepare_download_config`, `download_hls`), contextual logging via `ContextLogger`/`log_context`/`get_logger`, structured exception reporting (`error.url`, `error.class_name`, `error.api`), and `extract_video_grid()`.
**2026-09-07 — 4.1.2**|  Added `scrape_stream()` async generator helper, optional dual-stack/IPv4/IPv6 address resolution via `RuntimeConfig.ip_resolve` and `CURL_IPRESOLVE` environment variable, standardized scraper utilities (`get_text_safe`, `get_attr_safe`, `parse_duration`, `parse_count`, `build_m3u8_master`, `str_to_bool`), and PyAV remuxing dependencies.
**2026-08-19 — 4.1.1**|  Synchronized download/remux progress callbacks across worker threads, normalized discontinuous HLS packet timestamps during remuxing, and added regressions for stage-specific error handlers and per-core runtime settings. Commit `a062695`.
**2026-08-16 — 4.1.0**|  Made HLS cancellation stop pending segment work promptly and corrected JSON resume-state serialization, including configured `Path` values. Commit `acdb967`.
**2026-08-14 — 4.0.1**|  Reworked HLS quality discovery/selection for canonical landscape and portrait tiers, inline/callable playlists, and bandwidth fallbacks; fixed independent item error handlers, idempotent session initialization, configured session cookies and retry multipliers, and removed hard-coded transport headers. Commits `2fd3a55`–`1eb9105`.
**2026-08-11 — 4.0.0**|  Added the `py.typed` marker; finalized runtime-resolved `IteratorConfig` values; expanded typed exports; improved page/item exception logging and terminal error context. Commits `13b4105`–`184df57`.
**2026-08-08 — 4.0.0**|  Centralized page/item concurrency, ordering, loading, retry policies, and handlers in `IteratorConfig`; resolved omitted policies from `RuntimeConfig`; expanded inline API documentation. Commits `2705faa`–`baccdfd`.
**2026-08-07 — 4.0.0**|  Breaking v4 redesign: explicit request methods and cache policies; byte-bounded TTL caches and single-flight text fetches; source-aware atomic media loading; bounded dynamic Helper scheduling; immutable `ScrapeResult`; owned `ScrapeStream`; structured retry/error policies. Commits `37176cb`, `7294115`.
**2026-08-07 — 3.3.6**|  Improved legacy iterator ordering and ensured worker cancellation/cleanup when iteration finishes or the consumer exits early. Commits `34286d0`, `76b3023`.
**2026-08-04 — 3.3.5**|  Added local interface binding and corrected proxy initialization to use a single proxy URL. Commit `a3ca95e`.
**2026-07-27 — 3.3.4**|  Hardened output filename sanitization against path traversal and invalid filename components. Commit `eec47e3`.
**2026-07-26 — 3.3.3**|  Baseline requested for this documentation update; licensing changed to AGPL-3.0-or-later. Commit `3ee47f7`.

## Related MCP documents

- [Overview — eaf_base_api](overview.md)
- [Error reference — eaf_base_api](troubleshooting/errors.md)
- [EAF Python API documentation overview](../overview.md)

## Original public page

- [https://docs.echteralsfake.me/eaf_base_api/](https://docs.echteralsfake.me/eaf_base_api/)
