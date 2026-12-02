---
title: "Downloading — PornHub API"
summary: "Explains the documented download configuration and download procedure for the PornHub API."
public_url: "https://docs.echteralsfake.me/pornhub/"
aliases:
  - "PornHub Downloading"
keywords:
  - "PornHub"
  - "Downloading"
---

# Downloading — PornHub API

Explains the documented download configuration and download procedure for the PornHub API.

The PornHub API uses **two download modes** depending on the content type:
- **HLS** (`DownloadConfigHLS`) — For **Videos** and **Shorts**. Downloads HLS streams with quality selection, threaded segment downloading, resume support, and optional TS→MP4 remuxing.
- **RAW** (`DownloadConfigRAW`) — For **Videos**, **GIFs**, and **Album photos**. Direct file downloads support range requests.

## HLS Download (Videos & Shorts)

```python
from base_api import DownloadConfigHLS

config = DownloadConfigHLS(
    quality="best",           # "best", "half", "worst", or height int (e.g. 720)
    path="./downloads",       # Output directory or file path
    no_title=False,           # Auto-append video.title + ".mp4" if False
)

video = await client.get_video(url)
success = await video.download(configuration=config)
```

Video downloads fetch playback metadata as needed. If the HLS source expires,
the SDK can refresh the playback page and fall back to MP4 when the site offers
one. In 6.0.3, refreshes keep the caller's session routing and continue to honor
the site's playback restrictions.

Pass a `DownloadConfigRAW` as the primary configuration to request MP4
directly. For an HLS download, `backup_configuration` can set RAW worker,
callback, and resume options for the fallback. Both modes use the primary
configuration's output path, quality, and stop signal.

## RAW Download (GIFs & Photos)

```python
from base_api import DownloadConfigRAW

config = DownloadConfigRAW(
    quality="best",           # "best", "half", "worst", or height int
    path="./downloads",       # Output directory or file path
    no_title=False,           # Auto-append title + ".mp4" if False
    allow_multipart=True,     # Use multi-threaded range requests
    max_workers=5             # Number of parallel download threads
)

gif = await client.get_gif(url)
success = await gif.download(configuration=config)
```

For full details on all download configuration options, refer to the [eaf_base_api Documentation](../../eaf-base-api/overview.md).

## Related MCP documents

- [PornHub API getting started](../getting-started.md)
- [Download configuration — eaf_base_api](../../eaf-base-api/configuration/downloads.md)
- [Errors and troubleshooting — PornHub API](../troubleshooting/errors.md)
- [Overview — eaf_base_api](../../eaf-base-api/overview.md)
- [Legal disclaimer for EAF API wrappers](../../legal/disclaimer.md)

## Original public page

- [https://docs.echteralsfake.me/pornhub/](https://docs.echteralsfake.me/pornhub/)
