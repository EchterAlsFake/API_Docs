---
title: "Account — RedTube API"
summary: "Use get_history, get_liked_videos, get_favorites, get_playlists and get_subscriptions with a signed-in RedTube session."
public_url: "https://docs.echteralsfake.me/redtube/reference/account/"
aliases:
  - "RedTube account"
keywords:
  - "get_account"
  - "browser_cookie3"
  - "get_history"
  - "get_liked_videos"
  - "get_favorites"
  - "get_playlists"
  - "get_subscriptions"
---

# Account — RedTube API

Install the browser extra with `pip install "unofficial-api-for-redtube[browser]==2.1.0"` to read your signed-in Brave session. `Client.get_account(cookies)` also accepts an existing `http.cookiejar.CookieJar` or a cookie name/value mapping.

```python
import asyncio
import browser_cookie3
from redtube_api import Client

async def main():
    cookies = browser_cookie3.brave(domain_name="redtube.com")
    async with Client() as client:
        account = client.get_account(cookies)
        await account.verify_session()
        async for result in account.get_history():
            video = result.unwrap()
            print(video.title)

asyncio.run(main())
```

| Method | Item | Contents |
|---|---|---|
| `get_history()` | Video | Videos in watch history, in site order. |
| `get_liked_videos()` | Video | Videos in the liked tab of Recently Viewed. |
| `get_favorites()` | Video | Favorites from the profile dashboard. |
| `get_playlists()` | Playlist | Your playlists. Use playlist.get_videos() to read a playlist. |
| `get_subscriptions()` | Amateur, Pornstar, or Channel | Subscribed performers followed by channels. Use creator.get_videos() to read their videos. |

Each method returns an async stream of ScrapeResult objects. Call result.unwrap() to get the item or raise its error. By default the stream reads one page of listing metadata. Pass pages="all" for every available page, start_page for a one-based offset, or iterator_config for eager loading and ordering. Subscription page limits apply per tab. Use kind="pornstars" for performers (including amateurs) or kind="channels" for channels.

Use await account.verify_session() to check the login before reading personal lists. A signed-out session raises base_api.LoginFailed. Use account.copy_session_cookies() for a separate, site-scoped cookie jar and account.clear_session() to clear the in-memory session.
