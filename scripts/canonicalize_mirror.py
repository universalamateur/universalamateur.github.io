"""Use the primary site's discovery URLs without making readers leave GitHub Pages."""

import sys
import tomllib
from html.parser import HTMLParser
from pathlib import Path

LEGACY = "https://universalamateur.gitlab.io/"


class MirrorPage(HTMLParser):
    """Keep PaperMod's original markup, including asset URLs and alias redirects."""

    def __init__(self, html, mirror, primary):
        super().__init__(convert_charrefs=False)
        self.html = html
        self.mirror = mirror
        self.primary = primary
        self.in_schema = False
        self.feed(html)
        self.close()

    def rewrite(self, fragment, source, target):
        if source in fragment:
            self.html = self.html.replace(fragment, fragment.replace(source, target), 1)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "script":
            self.in_schema = attrs.get("type") == "application/ld+json"
        elif tag == "a":
            # Older posts and About contain absolute links to our own pages.
            href = attrs.get("href") or ""
            for origin in (LEGACY, self.primary):
                if href.startswith(origin):
                    self.rewrite(self.get_starttag_text(), origin, self.mirror)
        elif tag == "link" and (
            attrs.get("rel") == "canonical"
            or "hreflang" in attrs
            or attrs.get("type") == "application/rss+xml"
        ):
            self.rewrite(self.get_starttag_text(), self.mirror, self.primary)
        elif tag == "meta" and (
            (attrs.get("property") or "").startswith("og:")
            or (attrs.get("name") or "").startswith("twitter:")
        ):
            self.rewrite(self.get_starttag_text(), self.mirror, self.primary)

    def handle_data(self, data):
        if self.in_schema:
            self.rewrite(data, self.mirror, self.primary)

    def handle_endtag(self, tag):
        if tag == "script":
            self.in_schema = False


def canonicalize(site, mirror):
    primary = tomllib.loads(Path("hugo.toml").read_text())["baseURL"]
    if not mirror.startswith("https://") or mirror == primary:
        raise ValueError("Expected a separate HTTPS mirror URL")

    for path in site.rglob("*.html"):
        html = path.read_text()
        updated = MirrorPage(html, mirror, primary).html
        if updated != html:
            path.write_text(updated)

    for path in [site / "robots.txt", site / "sitemap.xml", *site.rglob("index.xml")]:
        path.write_text(path.read_text().replace(mirror, primary))


if __name__ == "__main__":
    canonicalize(Path(sys.argv[1]), sys.argv[2].rstrip("/") + "/")
