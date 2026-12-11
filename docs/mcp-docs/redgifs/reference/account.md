---
title: "Account — RedGIFs API"
summary: "Read a signed-in RedGIFs account’s liked GIFs and images, private collections and followed creators with Client.get_account. Methods include get_favorites, get_collections, get_subscriptions and verify_session."
public_url: "https://docs.echteralsfake.me/redgifs/reference/account/"
keywords: ["RedGIFs", "Account", "browser_cookie3", "get_favorites", "get_collections", "get_subscriptions", "following"]
---

# Account

Install `browser-cookie3` to import an existing Brave sign-in. Pass the cookie jar directly so the authentication cookie retains its domain and path.

```python
import asyncio
import browser_cookie3
from redgifs_api import Client, Image

async def main():
    cookies = await asyncio.to_thread(browser_cookie3.brave, domain_name="redgifs.com")
    async with Client() as client:
        account = client.get_account(cookies)
        await account.verify_session()
        async with account.get_favorites(pages="all") as liked:
            async for result in liked:
                media = result.unwrap()
                print("image" if isinstance(media, Image) else "GIF", media.url)

asyncio.run(main())
```

| Method | Result |
| --- | --- |
| `account.get_favorites(media_type="all")` | Liked media in feed order. Use `"gif"` for videos or `"image"` for stills. |
| `account.get_collections()` | The account’s public and private `Collection` objects. Iterate `folder.items()` for mixed media. |
| `account.get_subscriptions()` | Followed `User` objects. Each has a canonical profile URL and an `items()` stream of GIFs and images. |

All three methods return async result streams and accept keyword arguments `pages=1`, `start_page=1`, `count=40` and `iterator_config=None`. Liked feeds accept counts from 10 to 100. Use `pages="all"` for complete traversal. A signed-in account may have empty lists.

`verify_session()` checks the live account. An expired or missing sign-in raises `base_api.LoginFailed`. `clear_session()` discards the handle’s credentials. `copy_session_cookies()` returns a copy of the current authentication cookie for applications that manage session storage. Private requests bypass the response cache. Account credentials stay scoped to the authentication and API hosts.
