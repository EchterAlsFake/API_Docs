---
title: "Video — Eporner API"
summary: "Documents Video behavior, signatures, fields, constraints, and examples for the Eporner API."
public_url: "https://docs.echteralsfake.me/eporner/"
aliases:
  - "Eporner Video"
keywords:
  - "Eporner"
  - "Video"
  - "video_qualities"
  - "get_url_by_quality"
  - "download"
  - "get_authors"
  - "url"
  - "video_id"
  - "keywords"
  - "title"
  - "views"
  - "rate"
  - "publish_date"
  - "length_seconds"
  - "length_minutes"
  - "embed_url"
  - "thumbnail"
  - "rating_value"
  - "rating_count"
  - "parsed_urls"
---

# Video — Eporner API

Documents Video behavior, signatures, fields, constraints, and examples for the Eporner API.

dataclass Inherits from `BaseMedia`. Represents a single video with details extracted from API endpoints and HTML elements. If a video has been deleted or removed by the platform, a `ResourceGone` error is raised cleanly.

## Attributes

## url

Type: str; Description: The video page URL

## video_id

Type: str | None; Description: Unique video key ID

## keywords

Type: list[str] | None; Description: List of tags

## title

Type: str | None; Description: Video title (loadable from both API and HTML)

## views

Type: int | None; Description: Number of views (loadable from both API and HTML)

## rate

Type: str | None; Description: Rating representation

## publish_date

Type: str | None; Description: Publication / upload date string

## length_seconds

Type: int | None; Description: Duration in seconds

## length_minutes

Type: str | None; Description: Duration in minutes (e.g. 12:34 )

## embed_url

Type: str | None; Description: Embed player path (loadable from both API and HTML)

## thumbnail

Type: str | None; Description: Default cover image thumbnail URL (loadable from both API and HTML)

## rating_value

Type: str | None; Description: Rating score value

## rating_count

Type: str | None; Description: Total rating votes

## parsed_urls

Type: dict | None; Description: Resolvable CDN paths mapped by resolution (e.g. {"720p": {"h264": "...", "av1": "..."}} )

## description

Type: str | None; Description: Video summary description

## encoding_format

Type: str | None; Description: Encoding format metadata

## is_family_friendly

Type: str | None; Description: Family friendly flag

## thumbnails

Type: list[str] | None; Description: List of alternative thumbs (loadable from both API and HTML)

## content_url

Type: str | None; Description: Meta content URL

## best_rating

Type: str | None; Description: Upper rating limits

## worst_rating

Type: str | None; Description: Lower rating limits

## authors_urls

Type: list[str] | None; Description: List of actor URLs starring in this video

## tags

Type: list[str] | None; Description: Tag labels parsed from the HTML page

## categories

Type: list[str] | None; Description: Category labels parsed from the HTML page

## uploader

Type: str | None; Description: Uploader name parsed from the HTML page

## Methods

## video_qualities

Returns a list of resolutions available for download.

```python
video.video_qualities() -> list[str]
```

### Returns

→ list[str]

## get_url_by_quality

Finds the specific CDN file URL matching the quality height and encoding format.

```python
video.get_url_by_quality(
    quality: str | int,
    mode: Encoding | str
) -> str
```

### Parameters
- quality str | int — Target resolution (e.g. `1080` or `"1080p"`)
- mode Encoding | str — Video codec format (e.g. `Encoding.mp4_h264` or `"h264"`)

### Returns

→ str

## download

Downloads the video directly from CDN server using `DownloadConfigRAW`. Failure raises `DownloadFailed` with full context and chained cause.

```python
await video.download(
    configuration: DownloadConfigRAW,
    mode: Encoding | str
)
```

### Parameters
- configuration DownloadConfigRAW — RAW download options (quality, path, etc.). See [Downloading Options](../guides/downloading.md).
- mode Encoding | str — Video codec format (e.g. `Encoding.mp4_h264` or `Encoding.av1`)
- use_workaround bool — Enable download pipeline workarounds (default: `True`)

### Returns

→ bool

## get_authors

Yields pornstar profiles starring in this video.

```python
async for result in video.get_authors(
    load_html: bool = True
) -> AsyncGenerator[Pornstar, None]
```

### Parameters
- load_html bool — If `True`, pre-fetches full metadata properties for the yielded pornstar

### Returns

→ AsyncGenerator[Pornstar, None]

## Behavior and edge cases

`get_url_by_quality()` selects among heights available for the requested encoding. An AV1-only height will not prevent selection of an available H.264 alternative. Listing keywords and thumbnails are lists; `length_seconds` is an integer. Optional structured metadata may be absent. German and French profile statistics are recognized, and missing channels that return HTTP 200 raise `NotFound`.

## Credits and publication metadata

`performers` contains the names and available URLs from the HTML page's structured actor metadata.

## Related MCP documents

- [Eporner API getting started](../getting-started.md)
- [Errors and troubleshooting — Eporner API](../troubleshooting/errors.md)
- [Overview — eaf_base_api](../../eaf-base-api/overview.md)
- [Legal disclaimer for EAF API wrappers](../../legal/disclaimer.md)

## Original public page

- [https://docs.echteralsfake.me/eporner/](https://docs.echteralsfake.me/eporner/)
