---
title: "Profile — EMPFlix API"
summary: "Documents Profile behavior, signatures, fields, constraints, and examples for the EMPFlix API."
public_url: "https://docs.echteralsfake.me/empflix/"
aliases:
  - "EMPFlix Profile"
keywords:
  - "EMPFlix"
  - "Profile"
  - "videos"
  - "url"
  - "username"
  - "slug"
  - "display_name"
  - "avatar_url"
  - "cover_url"
  - "bio"
  - "rank"
  - "profile_views"
  - "subscribers_count"
  - "video_views"
  - "total_videos_count"
  - "gender"
  - "interested_in"
  - "location"
  - "age"
  - "relationship_status"
---

# Profile — EMPFlix API

Documents Profile behavior, signatures, fields, constraints, and examples for the EMPFlix API.

dataclass Inherits from `BaseMedia`. Represents an EMPFlix user profile page containing uploader statistics and community profile information.

## Attributes

## url

Type: str; Description: Profile page URL

## username

Type: str | None; Description: Profile username

## slug

Type: str | None; Description: Profile URL slug identifier

## display_name

Type: str | None; Description: Display name or page title

## avatar_url

Type: str | None; Description: Profile avatar image URL

## cover_url

Type: str | None; Description: Profile header cover banner URL

## bio

Type: str | None; Description: Biography or description text

## rank

Type: str | None; Description: Site ranking position

## profile_views

Type: str | None; Description: Total profile views count

## subscribers_count

Type: int | None; Description: Total subscriber count

## video_views

Type: str | None; Description: Cumulative views across all uploaded videos

## total_videos_count

Type: str | None; Description: Total uploaded videos count

## gender

Type: str | None; Description: Stated gender identity

## interested_in

Type: str | None; Description: Sexual orientation preference

## location

Type: str | None; Description: Geographical location

## age

Type: str | None; Description: Age of the user

## relationship_status

Type: str | None; Description: Relationship status

## is_pornstar

Type: bool; Description: Whether this profile represents a recognized adult performer

## Methods

## videos

Asynchronously yields video scrape results uploaded by this user profile across listing pages.

```python
async for result in profile.videos(
    pages: int | Literal["all"] = 1,
    iterator_config: IteratorConfig | None = None,
    *,
    start_page: int = 1
) -> AsyncGenerator[ScrapeResult[Video], None]
```

### Parameters
- `pages` — A positive page count or `"all"` (default `1`).
- `start_page` — One-based starting page (default `1`).
- iterator_config IteratorConfig | None — Per-iterator concurrency, source loading, ordering, retry, error-mode, and custom-handler settings.

### Returns

→ AsyncGenerator[ScrapeResult[Video], None]

## Related MCP documents

- [EMPFlix API getting started](../getting-started.md)
- [Errors and troubleshooting — EMPFlix API](../troubleshooting/errors.md)
- [Overview — eaf_base_api](../../eaf-base-api/overview.md)
- [Legal disclaimer for EAF API wrappers](../../legal/disclaimer.md)

## Original public page

- [https://docs.echteralsfake.me/empflix/](https://docs.echteralsfake.me/empflix/)
