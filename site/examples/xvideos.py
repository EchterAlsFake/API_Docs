import asyncio
import json
from xvideos_api import Client

PLAYLIST = "https://de.xvideos.com/favorite/89127817/playlist_3"


async def main():
    client = Client()
    try:
        async for result in client.get_playlist(PLAYLIST, pages=1):
            video = result.unwrap()
            print(json.dumps({"title": video.title, "url": video.url}))
    finally:
        await client.core.close()


asyncio.run(main())
