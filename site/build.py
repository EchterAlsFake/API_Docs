"""Generate the standalone EAF APIs site. Run from any working directory."""

import argparse
import html
import json
import shutil
import tempfile
from pathlib import Path
from urllib.parse import quote

from home import home
from providers import catalog

ROOT = Path(__file__).resolve().parent
ORIGIN = "https://apis.echteralsfake.me"
DOCS = "https://docs.echteralsfake.me"
EMAIL = "support@echteralsfake.me"
LEGAL = {
    "impress": "Impressum",
    "privacy": "Privacy policy",
    "terms": "Terms of use",
    "legal-statement": "Legal statement",
}
e = html.escape


def link(url, label, style=""):
    return f'<a class="{style}" href="{e(url)}">{e(label)}</a>'


def copy(value, label="Copy"):
    return f'<button type="button" class="clip" data-copy="{e(value)}">{label}</button>'


def panel(label, value, can_copy=True):
    return f'<div class="snippet"><div><span>{e(label)}</span>{copy(value) if can_copy else ""}</div><pre><code>{e(value)}</code></pre></div>'


def inquiry(name="EAF Python APIs"):
    return link(
        f"mailto:{EMAIL}?subject=" + quote(f"Commercial integration · {name}"),
        "Ask about a commercial license ↗",
        "action",
    )


def support():
    return f"""<p>Need help with an integration? Email me or message me on Discord. Include the provider, package version, and a short example so I can reproduce the issue.</p>
    <dl class="contacts"><dt>Email</dt><dd>{link("mailto:" + EMAIL, EMAIL)}</dd><dt>Discord</dt><dd><code>echteralsfake</code> {copy("echteralsfake", "Copy handle")}</dd></dl>"""


def directory(packages):
    items = []
    for p in packages:
        items.append(
            f'<a class="provider-item" href="/providers/{p["slug"]}/"><strong>{e(p["name"])}</strong><span>{e(", ".join(p["fields"][:3]))}</span><small>{e(p["package"])}</small><i aria-hidden="true">↗</i></a>'
        )
    return f'<header class="intro"><h1>Provider directory<span>.</span></h1><p class="lead">Explore {len(packages)} unofficial Python libraries for adult platforms. Choose a provider to see its metadata, async example, and installation command.</p></header><div class="listing">{"".join(items)}</div><section class="chapter"><h2>Shared Python runtime</h2><p>The provider libraries use <code>eaf_base_api</code> for shared networking and media handling. Its reference covers configuration, client lifecycle, and loaders.</p>{link(DOCS + "/eaf_base_api/", "Read the core engine guide ↗")}</section>'


WORKFLOWS = {
    "pornhub": (
        "Search Pornhub videos by production type",
        "Search for interviews, keep professional productions, and sort by most viewed. Print the video URLs from the first page.",
        "One matching video URL per line. An empty first page produces no lines.",
        "Client.search_videos",
    ),
    "xvideos": (
        "Export an XVideos playlist as JSON Lines",
        "Read the first page of a public playlist and write its titles and URLs as JSON Lines. Change PLAYLIST to export a different public collection.",
        "One JSON object per video, with title and url keys. Redirect stdout to a .jsonl file to save the records.",
        "Client.get_playlist",
    ),
    "eporner": (
        "Fetch duration and views for an Eporner video",
        "Look up a video by URL and print its ID, duration in seconds, and view count. The replay shows the response from an earlier run.",
        "Recorded output: cbZ0aKu4v3M 480 2078. The live view count can change.",
        "Client.get_video",
    ),
}


def workflow(p):
    slug = p["slug"]
    title, summary, output, method = WORKFLOWS[slug]
    code = (ROOT / "examples" / (slug + ".py")).read_text().rstrip()
    replay = (
        '<video class="workflow-replay" controls muted playsinline preload="none" width="960" height="440" poster="/assets/demo/eporner.webp" aria-label="Recorded Eporner metadata lookup"><source src="/assets/demo/eporner.mp4" type="video/mp4"></video>'
        if slug == "eporner"
        else ""
    )
    return f"""<section class="chapter" id="workflow">
    <h2>{e(title)}</h2><p>{e(summary)}</p>
    <p>After installing the package above, save this as <code>example.py</code>
    and run <code>python example.py</code>.</p>
    {panel("example.py", code)}
    <p><strong>Expected output</strong><br>{e(output)}</p>
    {replay}{link(p["references"][method], method + "() reference ↗")}
    </section>"""


def provider(p):
    name = p["name"]
    fields = "".join(f"<li><code>{e(x)}</code></li>" for x in p["fields"])
    operation_labels = {
        "Client.get_video": "Fetch videos",
        "Client.get_account": "Browse signed-in account lists",
        "Client.search": "Search the catalog",
        "Client.search_videos": "Search videos",
        "Client.get_channel": "Fetch channels",
        "Client.get_pornstar": "Fetch pornstar profiles",
        "Client.get_performer": "Fetch performer profiles",
        "Client.get_model": "Fetch model profiles",
        "Client.get_playlist": "Fetch playlists",
        "Client.get_album": "Fetch albums",
        "Client.get_short": "Fetch shorts",
        "Client.get_gif": "Fetch GIFs",
        "Video.download": "Download videos",
    }
    operations = "".join(
        f"<li><strong>{link(p['references'][method], operation_labels[method])}</strong><code>{method}()</code></li>"
        for method in p["operations"]
    )
    featured = p["slug"] in WORKFLOWS
    example = (
        workflow(p)
        if featured
        else f'<section class="chapter"><h2>Use it in Python</h2>{panel("Python · async example", p["code"])}</section>'
    )
    entry = (
        link("#workflow", "Run the example ↓", "action")
        if featured
        else link(p["guide"], "Open the quickstart ↗", "action")
    )
    install = "pip install " + p["package"]
    release_note = (
        " was published on " + e(p["release_date"]) if p.get("release_date") else ""
    )
    return f"""<header class="intro provider-hero"><div><p class="crumb">{link("/providers/", "All providers")} / {e(p["package"])}</p>
    <h1>{e(name.removesuffix(" API"))} API<span>.</span></h1>
    <p class="lead">{e(p["description"])}</p><p class="release">Unofficial Python library　·　v{e(p["version"])}　·　{e(p["license"])}</p>
    {panel("Install", install)}{entry} {link(p["guide"], "Package quickstart ↗") if featured else ""}</div>
    <aside>{panel("Illustrative metadata · JSON", json.dumps(p["sample"], ensure_ascii=False, indent=2), False)}</aside></header>
    {example if featured else ""}
    <section class="chapter"><h2>What you can build with {e(name)}</h2><ul class="checks operations">{operations}</ul></section>
    <section class="chapter"><h2>Metadata fields</h2><ul class="fields">{fields}</ul><p>{e(p["caveat"])}</p></section>
    {"" if featured else example}
    <section class="chapter"><h2>Release and tests</h2><p>Release <code>{e(p["version"])}</code>{release_note}. Inspect the published distribution, source, and tests for this integration.</p>
    <div class="related">{link("https://pypi.org/project/" + p["package"] + "/" + p["version"] + "/", "PyPI release ↗")}{link(p["github"], "Source ↗")}{link(p["tests"], "Package tests ↗")}{link(DOCS + "/" + p["slug"] + "/", "API documentation ↗")}</div></section>
    <section class="chapter"><h2>Integrating commercially?</h2><p>The library is free under {e(p["license"])}. Email me to discuss alternative commercial terms.</p>{inquiry(name)}</section>"""


def mcp():
    return f"""<header class="intro"><h1>Docs in your editor<span>.</span></h1><p class="lead">Give your coding assistant access to the same Python API reference you use.</p></header>
    <section class="chapter"><h2>Connect the documentation server</h2><p>Add this remote MCP endpoint to a supported editor. The server exposes tools to search and read the published Markdown guides.</p>
    {panel("MCP endpoint", "https://mcp.echteralsfake.me/mcp")}{link(DOCS + "/#mcp", "Open editor setup instructions ↗", "action")}</section>
    <section class="chapter"><h2>Try a provider-specific question</h2><blockquote>Which Pornhub video fields need HTML loading, and how do I request them in Python?</blockquote>
    <p>Search for <code>video</code> in package <code>pornhub</code> with <code>search_documentation</code>, then read <code>pornhub/reference/video.md</code> with <code>read_documentation</code>. The guide describes the differences between API and HTML loading and lists fields for each.</p>
    {link("https://github.com/EchterAlsFake/API_Docs/blob/master/docs/mcp-docs/pornhub/reference/video.md", "Read the source document ↗")}</section>"""


def licensing():
    return f"""<header class="intro"><h1>Licensing<span>.</span></h1><p class="lead">Choose the terms that fit your integration.</p></header>
    <section class="chapter"><h2>Free under the AGPL</h2><p>You can use these libraries commercially under their applicable AGPL terms. The license sets conditions for distributing covered works and for offering users the corresponding source of modified versions they interact with over a network. Each provider page links to its source and identifies the package license.</p>
    {link("https://www.gnu.org/licenses/agpl-3.0.html", "Read the GNU AGPLv3 ↗")}</section>
    <section class="chapter"><h2>Commercial integration</h2><p>I offer commercial licenses for integrations that need different terms. Tell me which providers you use and how you plan to distribute or host the software so I can discuss scope and pricing with you.</p>{inquiry()}</section>"""


def build(preview=False):
    packages = catalog()
    pages = []

    def add(route, title, description, body, crumbs):
        pages.append((route, title, description, body, crumbs))

    add(
        "/",
        "Open-source adult platform APIs for Python | EAF APIs",
        "Search adult platforms, fetch videos and creator profiles, and download media with open-source async Python clients and a configurable networking runtime.",
        home(packages),
        [],
    )
    add(
        "/providers/",
        "Adult platform Python API directory | EAF APIs",
        "Browse provider-specific Python packages for Pornhub, XVideos, Eporner and more. Compare metadata fields and go directly to each quickstart.",
        directory(packages),
        ["Providers"],
    )
    for p in packages:
        name = p["name"].removesuffix(" API")
        add(
            f"/providers/{p['slug']}/",
            f"{name} API for Python — Metadata & Async Examples | EAF APIs",
            p["search_description"],
            provider(p),
            ["Providers", name],
        )
    add(
        "/mcp/",
        "Python API documentation MCP server | EAF APIs",
        "Connect your AI coding assistant to provider-specific EAF package documentation and Python reference examples.",
        mcp(),
        ["MCP setup"],
    )
    add(
        "/licensing/",
        "AGPL and commercial integration licenses | EAF APIs",
        "Understand free AGPL use and request a commercial license for your Python API integration.",
        licensing(),
        ["Licensing"],
    )
    add(
        "/support/",
        "Developer support | EAF APIs",
        "Contact me by email or Discord for help integrating the Python APIs or choosing a commercial license.",
        '<header class="intro"><h1>Developer support<span>.</span></h1></header>'
        + support(),
        ["Support"],
    )
    for slug, title in LEGAL.items():
        add(
            f"/{slug}/",
            title + " | EAF APIs",
            title + " for the EAF APIs developer website.",
            f'<header class="intro"><h1>{e(title)}<span>.</span></h1><p>{link("#en", "English")}　/　{link("#de", "Deutsch")}</p></header>'
            + (ROOT / "legal" / (slug + ".html")).read_text(),
            [title],
        )
    template = (ROOT / "template.html").read_text()
    out = ROOT / ("preview" if preview else "dist")
    with tempfile.TemporaryDirectory(dir=ROOT) as temp:
        dest = Path(temp)
        shutil.copytree(ROOT / "assets", dest / "assets")
        for route, title, description, content, crumbs in pages:
            canonical = ORIGIN + route
            trail = [("EAF APIs", ORIGIN + "/")]
            if len(crumbs) > 1:
                trail.append(("Providers", ORIGIN + "/providers/"))
            if crumbs:
                trail.append((crumbs[-1], canonical))
            structured = {
                "@context": "https://schema.org",
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": i, "name": label, "item": url}
                    for i, (label, url) in enumerate(trail, 1)
                ],
            }
            formatted = template.format(
                title=e(title),
                description=e(description),
                canonical=canonical,
                robots="noindex, nofollow" if preview else "index, follow",
                schema=json.dumps(structured),
                content=content
                if route == "/"
                else f'<div class="inside">{content}</div>',
                footer="".join(link("/" + k + "/", v) for k, v in LEGAL.items()),
            )
            file = dest / route.strip("/") / "index.html"
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(formatted)
        (dest / "sitemap.xml").write_text(
            '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
            + "".join(f"<url><loc>{ORIGIN + route}</loc></url>" for route, *_ in pages)
            + "</urlset>"
        )
        (dest / "robots.txt").write_text(
            "User-agent: *\nDisallow: /\n"
            if preview
            else "User-agent: *\nAllow: /\nSitemap: " + ORIGIN + "/sitemap.xml\n"
        )
        if out.exists():
            shutil.rmtree(out)
        dest.rename(out)
    print(f"Built {len(pages)} pages in {out}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--preview", action="store_true", help="Build a noindex local preview."
    )
    build(parser.parse_args().preview)
