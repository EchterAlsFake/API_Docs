import asyncio
from pornhub_api import Client


async def main():
    client = Client()
    try:
        results = client.search_videos(
            query="interview",
            production_type="professional",
            sort_by="mv",
            pages=1,
        )
        async for result in results:
            video = result.unwrap()
            print(video.url)
    finally:
        await client.core.close()


asyncio.run(main())
