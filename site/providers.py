"""Combine the documentation catalog with reviewed provider examples."""

import json
import re
from pathlib import Path

SITE = Path(__file__).resolve().parent
DOCS = SITE.parent / "docs" / "content"
DOCS_URL = "https://docs.echteralsfake.me"


def operation_reference(method, ids):
    name = method.split(".")[1]
    subject = name.removeprefix("get_")
    candidates = ["client-" + name]
    if method == "Video.download":
        candidates = ["downloading", "guides-downloading", "video-download"]
    elif name.startswith("search"):
        candidates += ["guides-searching-and-filtering", "searching", "search-engine"]
    else:
        candidates += ["reference-" + subject, subject]
    candidates += ["reference-client", "client"]
    return next(anchor for anchor in candidates if anchor in ids)


def catalog():
    """Return one public record for each supported adult-site library."""
    editorial = json.loads((SITE / "provider_data.json").read_text())
    pages = {
        p.stem: p
        for p in DOCS.glob("*.html")
        if p.stem not in {"clashroyaleapi", "eaf_base_api"}
    }
    if editorial.keys() != pages.keys():
        raise ValueError(
            f"Provider catalog mismatch: {sorted(editorial.keys() ^ pages.keys())}"
        )

    providers = []
    for slug, page in pages.items():
        source = page.read_text()
        meta = dict(re.findall(r"<!-- SLOT:(\w+)\s*=\s*(.*?)\s*-->", source))
        info = editorial[slug]
        fields = list(info["sample"])
        field_lines = "\n".join(
            f'        "{field}": video.{field},' for field in fields
        )
        example = (
            f"from {meta['IMPORT_NAME']} import Client\n\n"
            "async def metadata(client: Client, url: str):\n"
            "    video = await client.get_video(url)\n"
            "    return {\n" + field_lines + "\n    }"
        )
        fragment = "quickstart" if 'id="quickstart"' in source else "getting-started"
        name = meta["HERO_TITLE"].removesuffix(" API")
        name = {
            "pornhub": "Pornhub",
            "redtube": "RedTube",
            "porntrex": "PornTrex",
            "porndoe": "PornDoe",
        }.get(slug, name)
        ids = set(re.findall(r' id="([^"]+)"', source))
        base_url = f"{DOCS_URL}/{slug}/#"
        providers.append(
            {
                "slug": slug,
                "name": name,
                "package": meta["PYPI_PACKAGE"],
                "version": meta["VERSION"],
                "license": meta["LICENSE_LABEL"],
                "github": meta["GITHUB_URL"],
                "description": info["description"],
                "search_description": info["search_description"],
                "references": {
                    method: base_url + operation_reference(method, ids)
                    for method in info["operations"]
                },
                "operations": info["operations"],
                "fields": fields + info["additional_fields"],
                "release_date": info["release_date"],
                "code": example,
                "sample": info["sample"],
                "caveat": info["caveat"],
                "guide": f"{DOCS_URL}/{slug}/#{fragment}",
                "tests": f"{meta['GITHUB_URL']}/blob/HEAD/{info['test_path']}",
            }
        )
    return sorted(providers, key=lambda p: p["name"].casefold())
