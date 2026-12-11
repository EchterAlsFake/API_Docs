"""Generate the public static directory, topic pages and client-side search index."""

import html
import json
import re
import shutil
from urllib.parse import urljoin

e = html.escape
GROUPS = ("Getting started", "Guides", "Reference", "Resources")


def plain(value):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", value)).split())


def slug(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-") or "section"


def classify(key):
    if key in {
        "installation",
        "quickstart",
        "authentication",
        "overview",
        "getting-started",
    }:
        return GROUPS[0]
    if any(
        word in key
        for word in (
            "error",
            "troubleshoot",
            "changelog",
            "platform",
            "availability",
            "support",
        )
    ):
        return GROUPS[3]
    if key.startswith("reference-") or key in {
        "client",
        "video",
        "model",
        "models",
        "pornstar",
        "channel",
        "playlist",
        "gif",
        "short",
        "user",
        "album",
        "cli",
        "players",
        "clans",
        "cards",
        "tournaments",
        "locations",
        "events",
        "leaderboards",
        "global-tournaments",
        "account",
        "profile",
        "sorting-enums",
        "user-helper",
        "pornstar-helper",
        "model-fields",
    }:
        return GROUPS[2]
    return GROUPS[1]


def link(url, label, active=False):
    current = ' aria-current="page"' if active else ""
    return f'<a href="{e(url)}"{current}>{e(label)}</a>'


def block(source, key):
    return source.split(f"<!-- BEGIN:{key} -->", 1)[1].split(f"<!-- END:{key} -->", 1)[
        0
    ]


def package(path, highlight):
    source = path.read_text()
    meta = dict(re.findall(r"<!-- SLOT:(\w+)\s*=\s*(.*?)\s*-->", source))
    name = meta["HERO_TITLE"]
    base = f"/{path.stem}/"
    body = highlight(block(source, "MAIN_CONTENT"))
    body = re.sub(r' style="[^"]*"|<span class="section-icon">.*?</span>', "", body)
    body = re.sub(
        r'<section id="([^"]+)" class="doc-section">',
        r'<section class="section" id="\1">',
        body,
    )
    used = set(re.findall(r'\bid="([^"]+)"', body))
    topics = []
    targets = {}
    for section in re.split(r'(?=<(?:section|div) class="section"(?:\s|>))', body):
        ids = re.findall(r'\bid="([^"]+)"', section)
        if not ids:
            continue
        heading = re.search(r"<h[12]\b[^>]*>(.*?)</h[12]>", section, re.S)
        key = ids[0].removesuffix("-section")
        label = plain(heading[1]).split(" — ")[0] if heading else "Project information"
        if key == "getting-started":
            label = "Getting started"
        group = classify(key) if heading else GROUPS[3]
        short = re.sub(r"^(reference-|guides-|troubleshooting-)", "", key)
        url = f"{base}{slug(group)}/{short}/"
        # The previous reader generated heading slugs when a section had no anchor span.
        if (
            heading
            and heading[0].startswith("<h2")
            and 'class="section-anchor"' not in section.split("</h2>", 1)[0]
        ):
            old_slug = slug(plain(heading[1]))
            if old_slug not in used:
                targets[old_slug] = url
                used.add(old_slug)
        outline = []

        def anchor(match):
            tag, attrs, content = match.groups()
            title = plain(content)
            existing = re.search(r'\bid="([^"]+)"', attrs)
            if existing:
                target = existing[1]
            else:
                target = stem = slug(title)
                count = 2
                while target in used:
                    target = f"{stem}-{count}"
                    count += 1
                used.add(target)
                attrs += f' id="{target}"'
            if tag == "h3" and title not in {"Parameters", "Returns"}:
                outline.append((target, title))
            return f'<{tag}{attrs}>{content}<a class="permalink" href="#{target}" aria-label="Link to {e(title)}">#</a></{tag}>'

        if heading:
            section = section.replace(heading[0], "", 1)
        section = re.sub(r"<(h[234])([^>]*)>(.*?)</\1>", anchor, section, flags=re.S)
        # Some newer guides supply bare preformatted blocks without copy controls.
        section = re.sub(
            r'(<pre><code(?: class="language-([^"]+)")?>.*?</code></pre>)',
            lambda m: (
                m[0]
                if section[: m.start()].rstrip().endswith("</button></div>")
                else '<div class="code-window"><div class="code-header"><span>'
                + e(m[2] or "Example")
                + '</span><button onclick="copyCode(this)">Copy</button></div>'
                + m[1]
                + "</div>"
            ),
            section,
            flags=re.S,
        )
        for target in re.findall(r'\bid="([^"]+)"', section):
            targets[target] = url + "#" + target
        topics.append((group, label, url, section, outline))
    return dict(
        meta=meta,
        name=name,
        base=base,
        topics=topics,
        targets=targets,
        kind={"clashroyaleapi": "Game APIs", "eaf_base_api": "Core engine"}.get(
            path.stem, "Provider APIs"
        ),
    )


def install(command):
    return f'<div class="code-window install"><div class="code-header"><span>Terminal</span><button onclick="copyCode(this)">Copy</button></div><pre><code>{e(command)}</code></pre></div>'


def build(root, highlight, out=None):
    out = out or root / "dist"
    shutil.rmtree(out, ignore_errors=True)
    assets = out / "assets"
    assets.mkdir(parents=True)
    for path in (root / "assets").iterdir():
        if path.suffix not in {".css", ".js"} or path.stem == "reference":
            shutil.copy(path, assets)
    packages = sorted(
        (package(p, highlight) for p in (root / "content").glob("*.html")),
        key=lambda p: p["name"].casefold(),
    )
    search = []
    footer = " · ".join(
        link("/" + key + "/", label)
        for key, label in (
            ("shared-features", "Shared capabilities"),
            ("legal", "Legal notice"),
            ("support", "Support & licensing"),
            ("transparency", "AI transparency"),
        )
    )

    template = (root / "reference_template.html").read_text()

    def page(url, title, body, nav="", outline="", aliases=None):
        target = out / url.strip("/") / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        layout = "reader" if nav else "single"
        mobile = (
            f'<details class="mobiletopics"><summary>Browse topics</summary><nav>{nav}</nav></details>'
            if nav
            else ""
        )
        aside = f'<aside class="topics"><nav>{nav}</nav></aside>' if nav else ""
        contents = (
            f'<details class="mobileoutline"><summary>On this page</summary>{outline}</details>'
            if outline
            else ""
        )
        rail = (
            f'<aside class="outline"><strong>On this page</strong>{outline}</aside>'
            if outline
            else ""
        )
        target.write_text(
            template.format(
                title=e(title),
                layout=layout,
                aside=aside,
                mobile=mobile,
                contents=contents,
                body=body,
                rail=rail,
                footer=footer,
                aliases=json.dumps(aliases or {}).replace("<", "\\u003c"),
            )
        )

    rows = []
    all_targets = {
        p["base"] + "#" + k: v for p in packages for k, v in p["targets"].items()
    }
    for p in packages:
        m, name, base, topics = p["meta"], p["name"], p["base"], p["topics"]
        desc = plain(m["HERO_SUBTITLE"])
        dist = m["PYPI_PACKAGE"]
        version = e(m["VERSION"])
        rows.append(
            f'<a class="row" data-kind="{p["kind"]}" data-search="{e(name + " " + dist + " " + m["IMPORT_NAME"] + " " + desc)}" href="{base}"><div><strong>{e(name)}</strong><small>{e(dist)}</small></div><span>{e(desc.split(". ")[0].rstrip("."))}.</span><code>v{version}</code><i aria-hidden="true">→</i></a>'
        )
        search.append([name, dist + " · " + m["IMPORT_NAME"], base])

        def menu(active):
            items = [
                link("/", "All packages"),
                f"<h2>{e(name)}</h2>",
                link(base, "Overview", active == base),
            ]
            for group in GROUPS:
                links = [
                    link(u, l, active == u) for g, l, u, *_ in topics if g == group
                ]
                if links:
                    items.extend([f"<h3>{group}</h3>", *links])
            return "".join(items)

        first = next(
            (
                u
                for _, _, u, *_ in topics
                if "/quickstart/" in u or "/getting-started/getting-started/" in u
            ),
            topics[0][2],
        )
        first_label = "Open first example"
        if base == "/clashroyaleapi/":
            first = base + "getting-started/authentication/"
            first_label = "Set up your API token"
        elif base == "/eaf_base_api/":
            first = base + "guides/client-integration/"
            first_label = "Integrate a client"
        overview = f'<p class="crumb">{link("/", "Packages")} / Overview</p><h1>{e(name)}</h1><p class="lead">{e(desc)}</p><p class="metadata">v{version} · Python {e(m["PYTHON_REQUIRES"])} · {e(m.get("LICENSE_LABEL", "AGPLv3"))} · {link(m["GITHUB_URL"], "GitHub")}</p>{install(m.get("INSTALL_COMMAND", "pip install " + dist))}<a class="primary" href="{first}">{first_label} →</a><h2>Explore the documentation</h2>'
        for group in GROUPS:
            links = [link(u, l) for g, l, u, *_ in topics if g == group]
            if links:
                overview += f'<section class="topicgroup"><h3>{group}</h3><div>{"".join(links)}</div></section>'
        page(base, name, overview, menu(base), aliases=p["targets"])
        for group, label, url, section, outline in topics:

            def resolve(match):
                href = html.unescape(match[1])
                if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:|//", href):
                    return match[0]
                target = urljoin(base, href).replace("/index.html", "/")
                return 'href="' + e(all_targets.get(target, target)) + '"'

            section = re.sub(r'href="([^"]+)"', resolve, section)
            section = section.replace('src="../assets/', 'src="/assets/')
            article = f'<p class="crumb">{link(base, name)} / {group}</p><h1>{e(label)}</h1>{section}'
            if base == "/clashroyaleapi/" and url.endswith("/authentication/"):
                article += link(
                    base + "getting-started/quickstart/", "Next: Your first request →"
                )
            local = (
                "".join(link("#" + k, v) for k, v in outline)
                if len(outline) > 1
                else ""
            )
            page(url, label + " · " + name, article, menu(url), local)
            search.append([label, name, url])
            search.extend([v, name + " / " + label, url + "#" + k] for k, v in outline)
            for k, v in p["targets"].items():
                if v.startswith(url + "#") and ("_" in k or k.startswith("model-")):
                    search.append([k, name + " / " + label, v])
    filters = "".join(
        f'<button aria-pressed="{str(x == "All packages").lower()}">{x}</button>'
        for x in ("All packages", "Core engine", "Provider APIs", "Game APIs")
    )
    directory = f'<div class="directory"><h1>API documentation</h1><p class="lead">Browse Python packages and their guides, examples, and API references.</p><input type="search" id="filter" aria-label="Find a package" placeholder="Find a package by name or capability"><div id="filters">{filters}</div><div class="listhead"><h2>Packages</h2><span id="count" role="status">{len(rows)} packages</span></div>{"".join(rows)}<p id="empty" hidden>No matching packages. <button id="reset">Clear filters</button></p></div>'
    project = (root / "index_template.html").read_text()
    aliases = {}
    for key, label in [
        ("mcp", "MCP setup"),
        ("shared-features", "Shared capabilities"),
        ("support", "Support and licensing"),
        ("legal", "Legal notice"),
    ]:
        section = project.split(f'id="{key}-section">')[1].split("</section>")[0]
        if key == "mcp":
            coverage = sum(
                (root / "mcp-docs" / p["base"].strip("/").replace("_", "-")).is_dir()
                for p in packages
            )
            section = (
                f'<p class="lead">Connect your editor to search and read documentation for {coverage} packages.</p>'
                + install("https://mcp.echteralsfake.me/mcp").replace(
                    ">Terminal<", ">Server URL<"
                )
                + section[section.index("<h4>") :].rsplit("</div>", 1)[0]
            )
        else:
            section = re.sub(r"<h2>.*?</h2>", "", section)
        page("/" + key + "/", label, f"<h1>{label}</h1>" + section)
        search.append([label, "Project", "/" + key + "/"])
        aliases[key] = aliases[key + "-section"] = "/" + key + "/"
    page(
        "/",
        "API documentation",
        directory,
        aliases={
            **aliases,
            **{
                k: "/#filter"
                for k in (
                    "scrapers",
                    "core-networking",
                    "scrapers-section",
                    "core-networking-section",
                    "welcome",
                )
            },
        },
    )
    transparency = (
        (root / "transparency.html")
        .read_text()
        .split('<article class="content-area">')[1]
        .rsplit("</article>", 1)[0]
    )
    page("/transparency/", "AI transparency", "<h1>AI transparency</h1>" + transparency)
    (assets / "search.json").write_text(json.dumps(search, ensure_ascii=False))
