"""Check public HTML links, fragments, metadata, and the sitemap after building."""
import argparse
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

from bs4 import BeautifulSoup

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--site", type=Path, default=Path(__file__).resolve().parents[1], help="Validate a staged production directory instead of the source site.")
SITE = parser.parse_args().site.resolve()
BASE = "https://khaiyen-salaria.github.io/Hanami/"
PAGES = [*SITE.glob("*.html"), *SITE.glob("learn/*.html")]
SOUPS = {path: BeautifulSoup(path.read_text(), "html.parser") for path in PAGES}
errors = []
titles = set()
indexable = set()
if len(PAGES) != 14:
    errors.append(f"Expected 14 HTML pages, found {len(PAGES)}")

for path, soup in SOUPS.items():
    label = str(path.relative_to(SITE))
    ids = [node["id"] for node in soup.select("[id]")]
    if len(ids) != len(set(ids)):
        errors.append(f"{label}: duplicate IDs")
    if len(soup.select("h1")) != 1:
        errors.append(f"{label}: expected one H1")
    title = soup.title.get_text() if soup.title else ""
    if not title or title in titles:
        errors.append(f"{label}: missing or duplicate title")
    titles.add(title)
    if not soup.select_one('meta[name="description"]'):
        errors.append(f"{label}: missing description")
    if path.name != "404.html" and not soup.select_one('link[rel="canonical"]'):
        errors.append(f"{label}: missing canonical URL")
    if path.name != "404.html":
        expected = BASE if label == "index.html" else BASE + label
        canonical = soup.select_one('link[rel="canonical"]')
        if canonical and canonical.get("href") != expected:
            errors.append(f"{label}: incorrect canonical URL")
        for selector, value in [('meta[property="og:url"]', expected), ('meta[property="og:image"]', BASE + 'assets/social-preview.png'), ('meta[name="twitter:image"]', BASE + 'assets/social-preview.png')]:
            node = soup.select_one(selector)
            if not node or node.get("content") != value:
                errors.append(f"{label}: incorrect or missing {selector}")
        if not soup.select('script[type="application/ld+json"]'):
            errors.append(f"{label}: missing structured data")
    robots = soup.select_one('meta[name="robots"]')
    noindex = robots and "noindex" in robots.get("content", "")
    if bool(noindex) != (label in {"404.html", "learn/specification.html"}):
        errors.append(f"{label}: incorrect indexing policy")
    if not noindex:
        indexable.add(BASE if label == "index.html" else BASE + label)
    for script in soup.select('script[type="application/ld+json"]'):
        try:
            json.loads(script.string)
        except (ValueError, TypeError):
            errors.append(f"{label}: invalid JSON-LD")
    for node in soup.select("[href], [src]"):
        for attr in ("href", "src"):
            value = node.get(attr)
            if value is None:
                continue
            url = urlsplit(value)
            if url.scheme or url.netloc:
                continue
            if url.path.startswith("/Hanami/"):
                target = SITE / unquote(url.path.removeprefix("/Hanami/"))
            else:
                target = (path.parent / unquote(url.path)).resolve() if url.path else path
            if target.is_dir():
                target /= "index.html"
            if not target.is_relative_to(SITE) or not target.is_file():
                errors.append(f"{label}: missing local target {value}")
            elif target.suffix == ".html" and url.fragment:
                target_soup = SOUPS.get(target)
                if target_soup is None or not target_soup.find(id=unquote(url.fragment)):
                    errors.append(f"{label}: missing fragment {value}")

sitemap_urls = []
for node in ET.parse(SITE / "sitemap.xml").iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc"):
    sitemap_urls.append(node.text)
    url = urlsplit(node.text)
    target = SITE / url.path.removeprefix("/Hanami/")
    if target.is_dir():
        target /= "index.html"
    if target not in SOUPS:
        errors.append(f"Sitemap: missing page {node.text}")
if set(sitemap_urls) != indexable or len(sitemap_urls) != len(indexable):
    errors.append("Sitemap must contain exactly the indexable canonical URLs")

for css in SITE.glob("*.css"):
    for reference in re.findall(r'url\([\'\"]?([^\)\'\"]+)', css.read_text()):
        if urlsplit(reference).scheme or reference.startswith("#"):
            continue
        if not (css.parent / reference).is_file():
            errors.append(f"{css.name}: missing stylesheet asset {reference}")
for name in [".nojekyll", "assets/social-preview.png", "assets/licenses/motion-graphics.txt", "assets/fonts/OFL.txt", "assets/fonts/Hanami-Flow-LICENSE.txt"]:
    if not (SITE / name).is_file():
        errors.append(f"Missing production asset: {name}")
if f"Sitemap: {BASE}sitemap.xml" not in (SITE / "robots.txt").read_text():
    errors.append("robots.txt has an incorrect sitemap URL")

for entry in json.loads((SITE / "assets/search-index.json").read_text()):
    url = urlsplit(entry["url"])
    target = SITE / url.path
    if target not in SOUPS or (url.fragment and not SOUPS[target].find(id=url.fragment)):
        errors.append(f"Search index: missing section {entry['url']}")

if errors:
    raise SystemExit("\n".join(errors))
print(f"Checked {len(PAGES)} pages: links, fragments, titles, metadata, JSON-LD, sitemap, and search targets passed.")
