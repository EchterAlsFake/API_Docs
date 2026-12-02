---
title: "Changelog — Bellesa API"
summary: "Current 1.0.0 source capabilities and verification scope for the Bellesa provider."
public_url: "https://docs.echteralsfake.me/bellesa/"
aliases: ["Changelog — Bellesa API", "Bellesa changelog"]
keywords: ["Bellesa", "bellesa_api", "1.0.0", "changelog", "version"]
---

# Changelog — Bellesa API

## 1.1.0 — 2026-11-15

- Use the shared paginator for video, profile, search, and related-video listings. Follow the page totals returned in Bellesa's HTTP headers.

[PyPI 1.1.0](https://pypi.org/project/unofficial-api-for-bellesa/1.1.0/)

## 1.0.1 — 2026-11-14

- Preserve structured credits and roles for metadata export.

## 1.0.0 — current source

The current checkout declares version 1.0.0. This entry describes its public interface.

- Typed Client, Video, Performer, Channel and Category objects using `eaf-base-api`.
- Independent API/HTML video and performer metadata with deferred source/field loading.
- Lazy live-master media inspection and actual-quality direct-source mappings.
- Public video, performer and channel search; category, performer and filtered video listings.
- Header-bounded pagination, explicit iterator configuration and complete profile reconciliation.
- HLS/MP4 downloads, CLI, refreshed media objects, shared reports/callbacks and resource cleanup.
- Measured quality handling for labels that differ from actual dimensions, including 4:3 encodes.
- Documentation for both public HTML and the MCP Markdown catalog.

See [live validation](guides/live-validation.md) for the recorded test history and limits.
