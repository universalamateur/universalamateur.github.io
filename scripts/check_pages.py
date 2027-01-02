"""Check both production builds without publishing or overwriting a local preview."""

import json
import subprocess
import tempfile
import tomllib
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

from canonicalize_mirror import LEGACY, canonicalize

MIRROR = "https://universalamateur.github.io/"
PRIMARY = tomllib.loads(Path("hugo.toml").read_text())["baseURL"]
SITE_HOSTS = {urlsplit(url).hostname for url in (PRIMARY, MIRROR, LEGACY)}


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.canonicals = []
        self.social = []
        self.images = {}
        self.links = []
        self.redirects = []
        self.schemas = []
        self.in_schema = False
        self.feed(path.read_text())
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "script":
            self.in_schema = attrs.get("type") == "application/ld+json"
        if tag == "meta":
            key = attrs.get("property") or attrs.get("name")
            if key == "og:url":
                self.social.append(attrs["content"])
            if key in ("og:image", "twitter:image"):
                self.images.setdefault(key, []).append(attrs["content"])
            if attrs.get("http-equiv", "").lower() == "refresh":
                self.redirects.append(attrs["content"].partition("url=")[2])
        if tag == "link":
            if attrs.get("rel") == "canonical":
                self.canonicals.append(attrs["href"])
                return
            if "hreflang" in attrs or attrs.get("type") == "application/rss+xml":
                return
        if tag in ("a", "link") and "href" in attrs:
            self.links.append(attrs["href"])
        if "src" in attrs:
            self.links.append(attrs["src"])

    def handle_data(self, data):
        if self.in_schema:
            self.schemas.append(json.loads(data))

    def handle_endtag(self, tag):
        if tag == "script":
            self.in_schema = False


def check_target(root, url, origin, source):
    path = unquote(urlsplit(url).path).lstrip("/")
    target = root / path
    if not url.startswith(origin) or ".." in Path(path).parts:
        raise ValueError(f"{source}: expected a URL on {origin}, got {url}")
    if not (target.is_file() or (target / "index.html").is_file()):
        raise ValueError(f"{source}: missing target {url}")


def check_page(root, origin, relative, expected):
    source = root / relative
    page = Page(source)
    if len(page.canonicals) != 1:
        raise ValueError(f"{source}: expected one canonical URL")
    canonical = page.canonicals[0]
    check_target(root, canonical, PRIMARY, source)
    if expected and canonical != expected:
        raise ValueError(f"{source}: expected {expected}, got {canonical}")

    base = urljoin(origin, relative.as_posix())
    if page.redirects:
        target = origin + canonical.removeprefix(PRIMARY)
        if expected or page.redirects != [target] or target == base.removesuffix("index.html"):
            raise ValueError(f"{source}: invalid alias destination {page.redirects}")
        check_target(root, page.redirects[0], origin, source)
    elif page.social != [canonical]:
        raise ValueError(f"{source}: og:url differs from {canonical}")

    for link in page.links:
        url = urljoin(base, link)
        if urlsplit(url).hostname in SITE_HOSTS:
            # The historical Hugo tutorial explicitly names both original hosts.
            if relative == Path("post/blog-setup-with-hugo-on-gitlab/index.html") and link in (
                LEGACY.rstrip("/"),
                MIRROR.rstrip("/"),
            ):
                continue
            check_target(root, url, origin, source)

    for schema in page.schemas:
        if (
            schema.get("@type") == "BlogPosting"
            and schema.get("mainEntityOfPage", {}).get("@id") != canonical
        ):
            raise ValueError(f"{source}: JSON-LD page ID differs from {canonical}")
    if page.images and set(page.images) != {"og:image", "twitter:image"}:
        raise ValueError(f"{source}: missing Open Graph or Twitter image")
    for images in page.images.values():
        for image in images:
            check_target(root, image, PRIMARY, source)
    return page


def check(primary, mirror):
    for path in [primary / "robots.txt", primary / "index.json", *primary.rglob("*.xml")]:
        if path.read_bytes() != (mirror / path.relative_to(primary)).read_bytes():
            raise ValueError(f"Mirror differs from {path}")

    urls = {}
    for loc in ET.parse(primary / "sitemap.xml").findall("{*}url/{*}loc"):
        check_target(primary, loc.text, PRIMARY, "sitemap.xml")
        urls[Path(loc.text.removeprefix(PRIMARY)) / "index.html"] = loc.text
    if not urls:
        raise ValueError("Empty sitemap")

    pages = {path.relative_to(primary) for path in primary.rglob("*.html")}
    other = {path.relative_to(mirror) for path in mirror.rglob("*.html")}
    if pages != other or not urls.keys() <= pages:
        raise ValueError(f"Missing or extra HTML pages: {(pages ^ other) | (urls.keys() - pages)}")

    aliases = schemas = 0
    for relative in sorted(pages):
        original = check_page(primary, PRIMARY, relative, urls.get(relative))
        copy = check_page(mirror, MIRROR, relative, urls.get(relative))
        if original.canonicals != copy.canonicals or len(original.redirects) != len(copy.redirects):
            raise ValueError(f"{relative}: canonical or alias mismatch")
        if original.schemas != copy.schemas:
            raise ValueError(f"{relative}: JSON-LD mismatch")
        if original.images != copy.images:
            raise ValueError(f"{relative}: social image mismatch")
        aliases += len(original.redirects)
        schemas += len(original.schemas)

    index = primary / "index.json"
    results = json.loads(index.read_text())
    if not results:
        raise ValueError(f"{index}: empty search index")
    for item in results:
        link = item["permalink"]
        if not link.startswith("/") or link.startswith("//"):
            raise ValueError(f"{index}: expected a relative permalink, got {link}")
        check_target(primary, urljoin(PRIMARY, link), PRIMARY, index)
        check_target(mirror, urljoin(MIRROR, link), MIRROR, index)
    print(
        f"Checked {len(urls)} sitemap URLs, {aliases} aliases, {schemas} JSON-LD blocks "
        f"and {len(results)} search entries per site."
    )


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        primary, mirror = Path(tmp) / "primary", Path(tmp) / "mirror"
        subprocess.run(["hugo", "--minify", "--destination", primary], check=True)
        subprocess.run(
            ["hugo", "--minify", "--baseURL", MIRROR, "--destination", mirror], check=True
        )
        canonicalize(mirror, MIRROR)
        check(primary, mirror)
