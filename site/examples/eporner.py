import asyncio
from eporner_api import Client

URL = "https://www.eporner.com/video-cbZ0aKu4v3M/"


async def main():
    client = Client()
    try:
        video = await client.get_video(URL)
        print(video.video_id, video.length_seconds, video.views)
    finally:
        await client.core.close()


asyncio.run(main())
