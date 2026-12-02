---
title: "Album — XFreeHD API"
summary: "Documents Album behavior, signatures, fields, constraints, and examples for the XFreeHD API."
public_url: "https://docs.echteralsfake.me/xfreehd/"
aliases:
  - "XFreeHD Album"
keywords:
  - "XFreeHD"
  - "Album"
  - "get_images_by_page"
  - "get_all_images"
  - "url"
  - "title"
  - "total_pages_count"
---

# Album — XFreeHD API

Documents Album behavior, signatures, fields, constraints, and examples for the XFreeHD API.

dataclass Inherits from `BaseMedia`. Represents a picture gallery album with support for paginated photo fetching.

## Attributes

## url

Type: str; Description: Album page URL

## title

Type: str | None; Description: Album title

## total_pages_count

Type: int | None; Description: Calculated total pages in the album

## Methods

## get_images_by_page

Fetches direct photo image URLs for a specific album index page.

`get_images_by_page(page)` returns an empty list when `page` exceeds the
reported album page count.

```python
await album.get_images_by_page(
    page: int = 1
) -> list
```

### Parameters
- page int — Page index (1-based, default: `1`)

### Returns

→ list[str]

## get_all_images

Collects direct image URLs in page order and removes duplicates. The default
fetches the entire album.

```python
await album.get_all_images(pages: int | Literal["all"] = "all", *, start_page: int = 1) -> list[str]
```

### Returns

→ list[str]

## Behavior and edge cases

Empty albums use safe metadata fallbacks. `get_images_by_page()` rejects page numbers below one before making a request.

## Related MCP documents

- [XFreeHD API getting started](../getting-started.md)
- [Errors and troubleshooting — XFreeHD API](../troubleshooting/errors.md)
- [Overview — eaf_base_api](../../eaf-base-api/overview.md)
- [Legal disclaimer for EAF API wrappers](../../legal/disclaimer.md)

## Original public page

- [https://docs.echteralsfake.me/xfreehd/](https://docs.echteralsfake.me/xfreehd/)
