---
title: "Porn.com API getting started"
summary: "Install unofficial-api-for-porn, construct Client with BaseCore, fetch scenes and browse typed result streams."
public_url: "https://docs.echteralsfake.me/porn/"
aliases: ["Porn.com API getting started"]
keywords: ["Porn.com", "porn_api", "unofficial-api-for-porn", "installation", "Client", "BaseCore", "quickstart"]
---

# Porn.com API getting started

Version **0.2.1**. Distribution: `unofficial-api-for-porn`. Import: `porn_api`.
Requires Python **3.12+**, `eaf-base-api[hls]>=4.3.0`, and `selectolax`.

Install from PyPI:

```sh
pip install unofficial-api-for-porn
```

```python
import asyncio

from porn_api import Client


async def main():
    async with Client() as client:
        category = await client.get_category("https://www.porn.com/yoga-porn")
        async with category.videos(pages=2) as results:
            async for result in results:
                video = result.unwrap()
                print(video.video_id, video.title)


if __name__ == "__main__":
    asyncio.run(main())
```

`Client()` owns its default core and closes it through its async context manager
or `await client.close()`. An injected core remains owned by the caller. Every
request and download uses that same backend; response caches, retries, proxy,
locale, timeouts, and cancellation remain configurable per core.

Porn.com listing cards can link to other sites. All three previously playable
test scenes redirected off-site on the English and German hosts on November 30,
2026. Listings still returned video summaries. Downloads require a scene that
currently serves a public HLS stream on Porn.com.

See [Client](reference/client.md), [source loading](guides/source-loading.md),
[downloads](guides/downloading.md), and [supported hosts](supported-platforms.md).
