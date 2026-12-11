# Project documentation and public MCP service

This repository contains the sources for [docs.echteralsfake.me](https://docs.echteralsfake.me) and the [public MCP endpoint](https://mcp.echteralsfake.me/mcp). The website serves static HTML. The MCP service answers documentation searches and reads Markdown from [the public corpus](docs/mcp-docs). Its [HTTP service](mcp_service/app.py) and [catalog implementation](mcp_service/catalog.py) show the available tools and how document paths are resolved.

## Build and test

From the repository root, build the website and run its tests with Python 3.14. Start the MCP service with the commands below.

```sh
python3.14 docs/build.py
python3.14 -m unittest discover -s tests
uv sync --project mcp_service --locked --python 3.14
mcp_service/.venv/bin/python -m unittest discover -s mcp_service/tests
mcp_service/.venv/bin/python -m uvicorn mcp_service.app:app --host 127.0.0.1 --port 8002 --no-access-log
```

Edit [page sources](docs/content), the [reader template](docs/reference_template.html), [site generator](docs/reference.py), or [assets](docs/assets) and serve the resulting `docs/dist/` directory at the site root. Package metadata, section IDs, example code, search entries, and legacy bookmark destinations are built from the same package sources. Python 3.14 and its standard library are sufficient for the site build. The older standalone [Porn Fetch guide](Porn_Fetch.md) and [API guides](Porn_APIs/) retain their original paths.

The imported documentation and MCP implementation came from [Server at f94e8fd](https://github.com/EchterAlsFake/Server/tree/f94e8fd). Its [license](LICENSE.server) and bundled font notices accompany those files.

## Developer website

The standalone marketing site is built for `https://apis.echteralsfake.me`. It reads package metadata from the documentation sources and uses checked-in provider examples, legal notices, and locally hosted assets.

```sh
python3.14 site/build.py --preview
python3.14 -m http.server 18746 --bind 127.0.0.1 --directory site/preview
```

Build with `python3.14 site/build.py` to generate the indexable production artifact in `site/dist/`. Serve it at the domain root with directory indexes and real 404 responses. CI archives this directory as `eaf-apis-website`. The Acer Swift 3 serves the production release at https://apis.echteralsfake.me/. Its sitemap is available at https://apis.echteralsfake.me/sitemap.xml.
