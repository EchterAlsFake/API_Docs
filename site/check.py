"""Check the generated site's crawlable pages, metadata, assets, and links."""

import argparse
import json
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit
from xml.etree import ElementTree

from build import ORIGIN, ROOT


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links = []
        self.ids = set()
        self.meta = {}
        self.canonical = None
        self.title = ""
        self.in_title = False
        self.headings = 0
        self.feed(path.read_text())
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        self.in_title = tag == "title"
        if tag == "h1":
            self.headings += 1
        if tag == "meta":
            self.meta[attrs.get("name", attrs.get("property"))] = attrs.get("content")
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical = attrs["href"]
        self.links.extend(attrs[key] for key in ("href", "src", "poster") if key in attrs)

    def handle_data(self, data):
        if self.in_title:
            self.title += data

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False


def check(directory, preview):
    pages = {
        "/" + p.relative_to(directory).as_posix().removesuffix("index.html"): Page(p)
        for p in directory.rglob("index.html")
    }
    assert pages and "/" in pages
    for route, page in pages.items():
        assert page.canonical == ORIGIN + route and page.headings == 1, route
        assert page.meta["robots"] == (
            "noindex, nofollow" if preview else "index, follow"
        ), route
        assert (
            page.title
            and page.meta["description"]
            and page.meta["og:title"] == page.title
        ), route
        for href in [*page.links, page.meta["og:image"]]:
            url = urlsplit(urljoin(ORIGIN + route, href))
            if url.scheme != "https" or url.netloc != urlsplit(ORIGIN).netloc:
                continue
            if url.path.startswith("/assets/"):
                assert (directory / url.path.lstrip("/")).is_file(), href
            else:
                assert url.path in pages and (
                    not url.fragment or url.fragment in pages[url.path].ids
                ), (route, href)
    assert len({p.title for p in pages.values()}) == len(pages)
    assert len({p.meta["description"] for p in pages.values()}) == len(pages)
    expected = {
        f"/providers/{slug}/"
        for slug in json.loads((ROOT / "provider_data.json").read_text())
    }
    assert expected == {
        p for p in pages if p.startswith("/providers/") and p != "/providers/"
    }
    sitemap = ElementTree.parse(directory / "sitemap.xml")
    assert {node.text for node in sitemap.findall(".//{*}loc")} == {
        ORIGIN + p for p in pages
    }
    print(
        f"Verified {len(pages)} pages and {len(expected)} providers in {directory.name}"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--preview", action="store_true")
    args = parser.parse_args()
    check(ROOT / ("preview" if args.preview else "dist"), args.preview)
