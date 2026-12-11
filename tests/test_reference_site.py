import html
import json
import re
import tempfile
import unittest
from collections import Counter
from pathlib import Path
from urllib.parse import urljoin, urlsplit

from docs.build import highlight_python_blocks
from docs.reference import build


class ReferenceSiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.docs = Path(__file__).resolve().parents[1] / "docs"
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.output = Path(cls.temp.name) / "dist"
        build(cls.docs, highlight_python_blocks, cls.output)
        cls.pages = {
            "/"
            + str(path.relative_to(cls.output)).removesuffix(
                "index.html"
            ): path.read_text()
            for path in cls.output.rglob("index.html")
        }

    def test_links_bookmarks_assets_and_search_targets_resolve(self):
        ids = {
            url: set(re.findall(r' id="([^"]+)"', page))
            for url, page in self.pages.items()
        }

        def check(base, href):
            target = urlsplit(urljoin(base, html.unescape(href)))
            if target.scheme or target.netloc:
                return
            if target.path.startswith("/assets/"):
                self.assertTrue((self.output / target.path.lstrip("/")).is_file(), href)
                return
            self.assertIn(target.path, ids, (base, href))
            if target.fragment:
                self.assertIn(target.fragment, ids[target.path], (base, href))

        for url, page in self.pages.items():
            aliases = re.search(r'id="aliases">(.*?)</script>', page, re.S)
            for href in [
                *re.findall(r'(?:href|src)="([^"]+)"', page),
                *json.loads(aliases[1]).values(),
            ]:
                check(url, href)
        for _, _, href in json.loads((self.output / "assets/search.json").read_text()):
            check("/", href)

    def test_all_package_examples_survive_topic_split(self):
        def examples(source):
            return Counter(
                html.unescape(re.sub(r"<[^>]*>", "", code))
                for code in re.findall(
                    r"<pre><code[^>]*>(.*?)</code></pre>", source, re.S
                )
            )

        for source in (self.docs / "content").glob("*.html"):
            base = f"/{source.stem}/"
            published = "".join(
                page
                for url, page in self.pages.items()
                if url.startswith(base) and url != base
            )
            self.assertEqual(
                examples(source.read_text()), examples(published), source.stem
            )

    def test_directory_count_and_special_packages(self):
        home = self.pages["/"]
        count = len(list((self.docs / "content").glob("*.html")))
        self.assertIn(f">{count} packages</span>", home)
        self.assertEqual(home.count('class="row"'), count)
        self.assertIn('data-kind="Game APIs"', home)
        self.assertIn("/youjizz/reference/client/", self.pages)
        self.assertIn(
            "/clashroyaleapi/getting-started/authentication/",
            self.pages["/clashroyaleapi/"],
        )
