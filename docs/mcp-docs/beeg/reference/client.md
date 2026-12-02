---
title: "Client — Beeg API"
summary: "Documents Client behavior, signatures, fields, constraints, and examples for Beeg video requests, account login, and collection streams."
public_url: "https://docs.echteralsfake.me/beeg/"
aliases:
  - "Beeg Client"
keywords:
  - "Beeg"
  - "Client"
  - "get_video"
  - "login_from_browser"
  - "refreshToken"
  - "saved videos"
  - "liked videos"
  - "Watch Later"
  - "followed creators"
---

# Client — Beeg API

Documents Client behavior, signatures, fields, constraints, and examples for Beeg video requests, account login, and collection streams.

## URL handling

This version requires `eaf-base-api>=4.3.0`. The numeric video ID is extracted only from the URL path. Leading signs and padding are normalized, while meaningful trailing zeros are preserved. Trailing slashes, query parameters, and fragments do not become part of the ID.

The `Client` class is the entry point for all API requests. It initializes and manages the networking core to request video information pages.

```python
from beeg_api import Client
from base_api import BaseCore

client = Client()

# Or initialize with custom core config
client_custom = Client(core=BaseCore())
```

## Constructor Parameters
- core BaseCore — Networking core instance (default: `BaseCore()`)

## Methods

## get_video

Fetches a video profile and returns a populated `Video` object. Queries Beeg's external store endpoints to obtain video parameters.

```python
await client.get_video(
    url: str,
    load_api: bool = True
)
```

### Parameters
- url str — The full Beeg video URL
- load_api bool — If `True` (default), fetches and parses the JSON metadata API response

### Returns

→ Video

**Source-aware fields**
With `load_api=True`, all remote fields are loaded from the `"api"` source. If you construct a lightweight object with `load_api=False`, call `await video.load_sources("api")`, `await video.load_fields("title", "duration")`, or `await video.get_field("title")` before reading unresolved fields. Direct unresolved access raises `DataNotLoadedError`; a real loaded `None` does not.

## Accepted video links

`get_video()` accepts a complete Beeg URL, a protocol-relative URL, a URL without a scheme, or a bare video ID. Tag-scoped links, optional trailing slugs, query strings and fragments are normalized before the API key is extracted. Malformed or missing API records raise `NotFound`.

## Account login and libraries

Account support was added in Beeg API 1.7.6 and requires `eaf-base-api>=4.3.0`. Install the browser extra with `pip install 'unofficial-api-for-beeg[browser]>=1.7.6'` and sign in to Beeg in your browser.

`await client.login_from_browser(browser=None)` reads local cookies with the optional `browser-cookie3` dependency. Pass a browser name such as `"brave"` to select it. Applications that already manage sessions can call `await client.login(cookies)` with a `CookieJar` or a mapping containing `refreshToken`. Both methods return an `Account` and set `client.account` on success. The API keeps tokens in memory and renews the access token when Beeg rejects it.

The account exposes four read-only video streams through `get_saved_videos()`, `get_liked_videos()`, `get_watch_later_videos()`, and `get_following_videos()`. Each accepts `pages=1` (or `"all"`), `start_page=1` (one-based), and an optional `iterator_config`. Use `result.unwrap()` to get the `Video` or raise the result's error. Videos are lazy by default. Call `await video.load_sources("api")` or configure `load_specific_sources=("api",)` in the iterator to load metadata.

`await account.get_followed_creators()` returns a list of followed performers and studios as `FollowedCreator` objects with `id`, `name`, `slug`, `kind`, and `url`.

Catch `beeg_api.AuthenticationError` for a missing or rejected login cookie or when Beeg denies account access after renewal. Sign in to Beeg in the browser again and supply a fresh session. A valid empty collection ends without yielding results.

## Related MCP documents

- [Beeg API getting started](../getting-started.md)
- [Errors and troubleshooting — Beeg API](../troubleshooting/errors.md)
- [Overview — eaf_base_api](../../eaf-base-api/overview.md)
- [Legal disclaimer for EAF API wrappers](../../legal/disclaimer.md)

## Original public page

- [https://docs.echteralsfake.me/beeg/](https://docs.echteralsfake.me/beeg/)
