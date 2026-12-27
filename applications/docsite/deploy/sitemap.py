"""Writes sitemap.xml and robots.txt for a folder of built pages.

    python3 sitemap.py FOLDER https://example.org

Every page is listed, an index.html as its folder's address; one that says noindex is not. Run when the
image is built, so the list is always that of the pages it carries."""

import re
import sys
from pathlib import Path
from urllib.parse import quote
from xml.sax.saxutils import escape

NOINDEX = re.compile(r"<meta[^>]*\bnoindex\b", re.I)


def main(folder: str, site: str) -> None:
    root, site = Path(folder), site.rstrip("/")
    found = []
    for page in root.rglob("*.html"):
        if page.name == "404.html" or NOINDEX.search(page.read_text(encoding="utf-8", errors="replace")):
            continue
        path = page.relative_to(root).as_posix()
        found.append(path.removesuffix("index.html") if page.name == "index.html" else path)
    if not found:
        sys.exit(f"no page in {root}")
    listed = "".join(f"<url><loc>{escape(f'{site}/{quote(p)}')}</loc></url>\n" for p in sorted(found, key=lambda p: (p.count("/"), p)))
    (root / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{listed}</urlset>\n', encoding="utf-8"
    )
    (root / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {site}/sitemap.xml\n", encoding="utf-8")
    print(f"sitemap.xml: {len(found)} pages of {site}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
