"""Homepage and offline metadata specimens for the provider site."""

import html
import json


def home(packages):
    by_slug = {p["slug"]: p for p in packages}
    selected = [by_slug[k] for k in ("pornhub", "xvideos", "eporner")]
    choices = []
    panels = []
    for index, provider in enumerate(selected):
        name = html.escape(provider["name"].removesuffix(" API"))
        slug = provider["slug"]
        command = html.escape("pip install " + provider["package"])
        choices.append(
            f'<button type="button" aria-pressed="{str(index == 0).lower()}" '
            f'aria-controls="sample-{slug}" data-provider="{slug}">{name}</button>'
        )
        sample_lines = [
            f'  <span class="sample-key">{html.escape(json.dumps(key))}</span>: '
            f"{html.escape(json.dumps(value, ensure_ascii=False))}"
            for key, value in provider["sample"].items()
        ]
        output = "{\n" + ",\n".join(sample_lines) + "\n}"
        code = html.escape(provider["code"])
        panels.append(f'''<div class="sample-panel" id="sample-{slug}"{" hidden" if index else ""}>
<div class="sample-command"><span aria-hidden="true">$</span><code>{command}</code>
<button type="button" data-copy="{command}" aria-label="Copy {name} install command">Copy</button></div>
<div class="sample-views" aria-label="Specimen view"><button type="button" data-view="output" aria-pressed="true">Sample output</button>
<button type="button" data-view="code" aria-pressed="false">Python example</button></div>
<pre data-content="output" tabindex="0"><code>{output}</code></pre>
<pre data-content="code" tabindex="0" hidden><code>{code}</code></pre></div>''')
    entries = []
    for slug in ("pornhub", "xvideos", "eporner", "redgifs"):
        p = by_slug[slug]
        fields = " · ".join(html.escape(str(field)) for field in list(p["fields"])[:3])
        entries.append(
            f'<a href="/providers/{slug}/"><strong>{html.escape(p["name"].removesuffix(" API"))}</strong><span>{fields}</span><b aria-hidden="true">↗</b></a>'
        )
    return f"""
<div class="landing">
<section class="hero wrap">
<div class="hero-copy"><h1>Search, fetch, and download <em>with Python.</em></h1>
<p>I maintain open-source, async Python clients for {len(packages)} adult platforms. Build a searchable video catalog, collect channel and pornstar uploads, or run a download queue. Each provider page lists its supported operations.</p>
<div class="hero-links"><a class="primary-link" href="/providers/">Find your API <span aria-hidden="true">→</span></a>
<a href="https://docs.echteralsfake.me/eporner/#quickstart">Read the quickstart ↗</a></div></div>
<figure class="terminal"><figcaption><span class="terminal-icon" aria-hidden="true">›_</span><strong>Fetch a video</strong><small>Recorded API call</small></figcaption>
<div class="sample-command"><span aria-hidden="true">$</span><code>pip install unofficial-api-for-eporner</code><button type="button" aria-label="Copy Eporner install command" data-copy="pip install unofficial-api-for-eporner">Copy</button></div>
<video controls muted playsinline preload="none" width="960" height="440" poster="/assets/demo/eporner.webp" aria-label="Recorded Eporner Python client returning video metadata"><source src="/assets/demo/eporner.mp4" type="video/mp4"></video>
<p><span>Returned <strong>480 seconds</strong> and <strong>2,078 views</strong>.</span><button class="replay" type="button" hidden>Play demo</button></p></figure></section>
<section class="capabilities wrap" aria-labelledby="features"><div class="feature-intro"><h2 id="features">From search to download.</h2><p>Here’s what one integration can do with the <a href="/providers/pornhub/">Pornhub client</a>.</p></div>
<ul class="checks features">
<li><strong>Search videos</strong><span>Filter by duration or production type, sort the results, and iterate through pages asynchronously.</span></li>
<li><strong>Fetch video details</strong><span>Look up a video by URL. Load API or HTML fields for titles, tags, duration, ratings, and more.</span></li>
<li><strong>Browse channels</strong><span>Fetch a channel and iterate over its videos to build a channel catalog.</span></li>
<li><strong>Explore pornstar and model profiles</strong><span>Resolve a creator’s profile and page through their uploads.</span></li>
<li><strong>Work with playlists and other media</strong><span>Iterate over playlist entries or fetch albums, GIFs, and shorts as their own Python objects.</span></li>
<li><strong>Download videos</strong><span>Select a quality, track progress, and save HLS or MP4 media. Configure MP4 fallback when an HLS download fails.</span></li>
</ul></section>
<section class="runtime wrap"><div class="section-copy"><h2>Your network settings, across clients.</h2><p>Pass a configured <code>BaseCore</code> into a provider client. Your application owns the session lifecycle and decides how much work can run at once.</p>
<pre class="runtime-config" aria-label="Example runtime settings"><code>settings = RuntimeConfig()
settings.timeout = 15
settings.request_attempts = 3
settings.pages_concurrency = 2

async with BaseCore(settings) as core:
    client = Client(core=core)</code></pre>
<a href="https://docs.echteralsfake.me/eaf_base_api/#runtime-config">Explore the runtime configuration →</a></div>
<ul class="checks runtime-list">
<li><strong>Route connections</strong><span>Choose an HTTP version, proxy, network interface, IPv4 or IPv6, and DNS over HTTPS.</span></li>
<li><strong>Control retries and timeouts</strong><span>Set request attempts, backoff, jitter, and timeout. Give page and item failures separate retry policies.</span></li>
<li><strong>Bound concurrent work</strong><span>Limit concurrent pages, concurrent items, and pending results. Choose source order or completion order for processing.</span></li>
<li><strong>Budget memory and bandwidth</strong><span>Set byte limits and expiry for response and segment caches. Cap download bandwidth and configure download workers.</span></li>
</ul></section>
<section class="playground wrap"><div class="section-copy"><h2>See what you get.</h2><p>Choose a provider. Flip between a Python call and the shape of its result.</p><a href="/providers/">Browse all {len(packages)} providers →</a></div>
<div class="specimen"><div class="provider-picks" aria-label="Sample provider">{"".join(choices)}</div>{"".join(panels)}</div></section>
<section class="platforms wrap"><h2>Start with your platform.</h2><div class="directory-list">{"".join(entries)}</div></section>
<section class="workflow wrap"><div><h2>Ask your editor.</h2><p>Connect the docs over MCP. Your assistant can look up an actual method signature or loading option while you write the integration.</p>
<a href="/mcp/">Set up MCP →</a></div><blockquote>“Which fields on a Pornhub video need HTML loading?”<a href="https://docs.echteralsfake.me/pornhub/#video">Read the video reference ↗</a></blockquote></section>
<section class="project wrap"><div><h2>Open source, down to the runtime.</h2><p>Inspect the <a href="https://github.com/EchterAlsFake/unofficial-api-for-pornhub">provider code</a>, its tests, and the <a href="https://github.com/EchterAlsFake/eaf_base_api">shared engine</a>. Each package page names a published release so you can pin and test the version you deploy. Use the libraries free under the AGPL or request a commercial license.</p>
<a href="/licensing/">See licensing options →</a></div><div><h2>Get help directly.</h2><p>Working around a provider change? Send me the package version and a short example so I can look into it.</p>
<a href="mailto:support@echteralsfake.me">support@echteralsfake.me</a><p class="contact-line">Discord <code>echteralsfake</code> <button type="button" data-copy="echteralsfake">Copy</button></p></div></section>
</div>"""
