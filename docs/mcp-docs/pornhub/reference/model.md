---
title: "Model — PornHub API"
summary: "Documents Model behavior, signatures, fields, constraints, and examples for the PornHub API."
public_url: "https://docs.echteralsfake.me/pornhub/"
aliases:
  - "PornHub Model"
keywords:
  - "PornHub"
  - "Model"
  - "get_videos"
---

# Model — PornHub API

Documents Model behavior, signatures, fields, constraints, and examples for the PornHub API.

dataclass Inherits from `UserHelper` → `BaseMedia`. Represents a model profile and inherits `get_videos()` from `UserHelper`.

## Attributes

Same as [Pornstar](pornstar.md): `url`, `name`, `bio`, `about`, `info`.

## Methods

## get_videos

Iterates over videos on the model's profile. Inherited from `UserHelper`.

```python
async for result in model.get_videos(
    pages: int | Literal["all"] = 1,
    iterator_config: IteratorConfig | None = None,
    *,
    start_page: int = 1
) -> AsyncGenerator[ScrapeResult[Video], None]
```

### Parameters
- `pages` — A positive page count or `"all"` (default `1`).
- `start_page` — One-based starting page (default `1`).
- iterator_config IteratorConfig | None — Optional v4 iterator policy; the default constructs results without eager source loading.

### Returns

→ AsyncGenerator[ScrapeResult[Video], None]

## Uploads and GIFs

Models also inherit `get_uploads()` and `get_gifs()`. Use `get_uploads(pages="all")` for the upload tab. The SDK follows the main video tab when the site confirms it belongs to the same profile and uses it for uploads. [Shared profile methods](pornstar.md)

## Related MCP documents

- [PornHub API getting started](../getting-started.md)
- [Errors and troubleshooting — PornHub API](../troubleshooting/errors.md)
- [Overview — eaf_base_api](../../eaf-base-api/overview.md)
- [Legal disclaimer for EAF API wrappers](../../legal/disclaimer.md)

## Original public page

- [https://docs.echteralsfake.me/pornhub/](https://docs.echteralsfake.me/pornhub/)
