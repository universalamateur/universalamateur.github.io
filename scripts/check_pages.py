"""Check both production builds without publishing or overwriting a local preview."""

import json
import subprocess
import tempfile
import tomllib
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

from canonicalize_mirror import canonicalize

MIRROR = "https://universalamateur.github.io/"
PRIMARY = tomllib.loads(Path("hugo.toml").read_text())["baseURL"]


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.canonicals = []
        self.social = []
        self.links = []
        self.feed(path.read_text())
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonicals.append(attrs["href"])
        if tag == "meta" and attrs.get("property") == "og:url":
            self.social.append(attrs["content"])
        if tag == "a" and "href" in attrs:
            self.links.append(attrs["href"])


def check(primary, mirror):
    for path in [primary / "robots.txt", *primary.rglob("*.xml")]:
        assert path.read_bytes() == (mirror / path.relative_to(primary)).read_bytes(), path

    urls = ET.parse(primary / "sitemap.xml").findall("{*}url/{*}loc")
    assert urls, "Empty sitemap"
    for loc in urls:
        url = loc.text
        assert url.startswith(PRIMARY), url
        relative = Path(url.removeprefix(PRIMARY)) / "index.html"
        for root in (primary, mirror):
            page = Page(root / relative)
            assert page.canonicals == [url] == page.social, root / relative

    for url in Page(mirror / "about/index.html").links:
        assert not url.startswith((PRIMARY, "https://universalamateur.gitlab.io/")), url
    results = json.loads((mirror / "index.json").read_text())
    assert results and all(item["permalink"].startswith("/") for item in results)
    print(f"Checked {len(urls)} canonical and social URLs per site and {len(results)} search entries.")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        primary, mirror = Path(tmp) / "primary", Path(tmp) / "mirror"
        subprocess.run(["hugo", "--minify", "--destination", primary], check=True)
        subprocess.run(["hugo", "--minify", "--baseURL", MIRROR, "--destination", mirror], check=True)
        canonicalize(mirror, MIRROR)
        check(primary, mirror)
