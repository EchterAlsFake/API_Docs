---
title: "PornHub API getting started"
summary: "Explains how to install, configure, and make a first asynchronous request with the PornHub API."
public_url: "https://docs.echteralsfake.me/pornhub/"
aliases:
  - "PornHub setup"
  - "install PornHub API"
keywords:
  - "PornHub"
  - "pip install"
  - "asyncio"
  - "RuntimeConfig"
  - "BaseCore"
---

# PornHub API getting started

Explains how to install, configure, and make a first asynchronous request with the PornHub API.

## Installation

Install from PyPI using pip:

```bash
pip install unofficial-api-for-pornhub
```

For **TS→MP4 remuxing** and metadata tagging support (recommended for HLS downloads with `remux=True`), ensure `ffmpeg` is installed on your system `PATH` (or set `RuntimeConfig.ffmpeg_path`).

**Note**
Requires **Python ≥ 3.12**. `eaf-base-api>=4.3.0` is installed automatically as a dependency.

Release **6.0.3** requires `eaf-base-api>=4.3.0` from PyPI. A local base-API checkout is not required.

## Quick Start

Every method in this API is **asynchronous**. You need to run your code inside an `async` function:

```python
import asyncio
from pornhub_api import Client

async def main():
    client = Client()

    # Fetch a video
    video = await client.get_video("https://www.pornhub.com/view_video.php?viewkey=...")

    # Access metadata
    print(video.title)
    print(video.views)
    print(video.tags)

    # Download the video
    from base_api import DownloadConfigHLS
    config = DownloadConfigHLS(quality="best", path="./downloads")
    await video.download(configuration=config)

asyncio.run(main())
```

## Configuration

Fresh sessions use the site's normal access flow. Supply your own authorized session when the site requires sign-in.

The API uses `eaf-base-api>=4.3.0` for networking. Configure its singular `proxy`, bounded request attempts, timeouts, and other runtime behavior through a custom `BaseCore`.

Please refer to the [eaf_base_api Documentation](../eaf-base-api/overview.md) for the complete reference on how to set up `RuntimeConfig` and properly integrate it with this API.

```python
from base_api import BaseCore
from base_api.modules.config import RuntimeConfig
from pornhub_api import Client

my_config = RuntimeConfig()
my_config.proxy = "socks5://127.0.0.1:9050"
my_config.request_attempts = 3

core = BaseCore(configuration=my_config)
client = Client(core=core)
```

## Related MCP documents

- [RuntimeConfig — eaf_base_api](../eaf-base-api/configuration/runtime-config.md)
- [IteratorConfig — eaf_base_api](../eaf-base-api/configuration/iterator-config.md)
- [Errors and troubleshooting — PornHub API](troubleshooting/errors.md)
- [Overview — eaf_base_api](../eaf-base-api/overview.md)
- [Legal disclaimer for EAF API wrappers](../legal/disclaimer.md)

## Original public page

- [https://docs.echteralsfake.me/pornhub/](https://docs.echteralsfake.me/pornhub/)
