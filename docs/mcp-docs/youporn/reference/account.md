---
title: "Account — YouPorn API"
summary: "Use Client.get_account with session cookies to call get_collections, get_favorites, get_subscriptions and get_history."
public_url: "https://docs.echteralsfake.me/youporn/reference/account/"
aliases:
  - "YouPorn Account"
keywords:
  - "get_account"
  - "session cookies"
  - "get_subscriptions"
---

# Account — YouPorn API

YouPorn API 2.1.0 adds signed-in collections, favorites, watch history, and subscriptions.

Pass a cookie name/value mapping or an http.cookiejar.CookieJar to client.get_account(cookies). The optional browser-cookie3 package can read the YouPorn cookies from a signed-in Brave profile.

```python
import asyncio
import browser_cookie3
from base_api import BaseCore
from youporn_api import Client

async def main():
    cookies = browser_cookie3.brave(domain_name="youporn.com")
    async with BaseCore() as core:
        account = Client(core).get_account(cookies)
        async for result in account.get_subscriptions(kind="pornstars", pages="all"):
            print(result.unwrap().name)

asyncio.run(main())
```

| Method | Item | Contents |
|---|---|---|
| `get_collections()` | Collection | Your own collections. Call collection.videos() to read their videos. |
| `get_favorites()` | Video | Videos you have favorited. |
| `get_subscriptions()` | Pornstar or Channel | Subscribed performers followed by channels. Use kind="pornstars" or kind="channels" to select one list. |
| `get_history()` | Video | Videos in the order shown in your signed-in watch history. |

Each method yields ScrapeResult objects. Call result.unwrap() to get the listed item or raise its error. Listings accept pages (a positive integer or "all"), start_page (one-based), and iterator_config. The default fetches one page of listing metadata. Subscription page limits apply separately to performers and channels.

## Session lifecycle

Use `await account.verify_session()` to check the login before loading a list. A rejected login raises `LoginFailed`. A client that manages secure session storage can obtain a separate `CookieJar` with `account.copy_session_cookies()`. Call `account.clear_session()` to remove the in-memory cookies from the handle and its media objects.
