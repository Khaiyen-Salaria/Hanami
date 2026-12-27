"""Build the public documentation from repository Markdown. No runtime dependencies."""
from __future__ import annotations

import copy
import html
import json
import os
from pathlib import Path
import re
import shutil
import struct
from urllib.parse import urlsplit, urlunsplit

from bs4 import BeautifulSoup
import markdown

SITE = Path(__file__).resolve().parents[1]
REPO = SITE.parent
BASE = "https://khaiyen-salaria.github.io/Hanami/"
GITHUB = "https://github.com/Khaiyen-Salaria/Hanami"
PAGES = [
    ("installation.html", "website/content/installation.md", "Install Hanami CRM", "A complete local setup, from your operating system to your first workspace. Choose your platform, then follow the shared steps.", "Installation"),
    ("requirements.html", "website/content/requirements.md", "Know your workspace", "System requirements, included features, and the services you bring. A clear picture before you install.", "Features & requirements"),
    ("learn/first-run.html", "website/content/first-run.md", "Your first workspace", "Make Hanami yours: set your business context, choose a clean start or a demo, and follow your first client through the workflow.", "Getting started"),
    ("learn/readme.html", "README.md", "The Hanami README", "The repository's full introduction, brought into a quieter reading space. Explore the product, screenshots, setup, and project scope.", "Repository overview"),
    ("learn/user-guide.html", "docs/user-guide.md", "A guide to everyday work", "From the first lead to maintenance and support. Learn how records, approvals, and the fourteen lifecycle stages fit together.", "User guide"),
    ("learn/operations.html", "docs/deployment.md", "A workspace that keeps running", "Deploy, configure, back up, restore, and maintain your self-hosted Hanami instance.", "Deployment & operations"),
    ("learn/architecture.html", "docs/architecture.md", "Inside Hanami", "The application structure, data model, and integration contracts behind the workspace.", "Architecture"),
    ("learn/validation.html", "docs/validation.md", "The validation record", "Read the repository's recorded checks, test environment, and operational limits.", "Project validation"),
    ("learn/specification.html", "docs/requirements.md", "Where the project began", "The original development specification, preserved as historical reference. It describes intent; current guides describe the application you install.", "Original specification"),
    ("learn/license.html", "LICENSE", "Open source. Yours to build on.", "Hanami is released under the MIT License. Read the complete license below.", "License"),
]
SOURCE_MAP = {(REPO / source).resolve(): path for path, source, *_ in PAGES}
HOME = BeautifulSoup((SITE / "index.html").read_text(), "html.parser")
SEARCH = []


def relative(target: str, output: str) -> str:
    return os.path.relpath(SITE / target, (SITE / output).parent)


def tag(name, **attrs):
    return BeautifulSoup("", "html.parser").new_tag(name, attrs=attrs)


def chrome(selector: str, output: str) -> str:
    node = copy.deepcopy(HOME.select_one(selector))
    for item in node.select("[href], [src]"):
        for attr in ("href", "src"):
            value = item.get(attr)
            if not value or urlsplit(value).scheme or value.startswith("#"):
                continue
            split = urlsplit(value)
            item[attr] = urlunsplit(("", "", relative(split.path, output), split.query, split.fragment))
    if selector == ".site-header":
        nav = node.select_one("#main-nav")
        nav.clear()
        for label, path in [("Features", "requirements.html"), ("Docs", "documentation.html"), ("FAQs", "faq.html"), ("Get Hanami ↗", "installation.html")]:
            a = tag("a", href=relative(path, output))
            a.string = label
            if path == "installation.html":
                a["class"] = "nav-install"
            if output == path or (path == "documentation.html" and output.startswith("learn/")):
                a["aria-current"] = "page"
            nav.append(a)
        cta = node.select_one(".nav-actions .button")
        cta["href"] = relative("installation.html", output)
        cta.clear()
        cta.append("Get Hanami")
        arrow = tag("span", **{"aria-hidden": "true"})
        arrow.string = "↗"
        cta.append(arrow)
    for a in node.select('a[href="#home"]'):
        a["href"] = relative("index.html", output)
    if selector == ".site-footer":
        node.select_one(".footer-bottom > a")["href"] = "#main"
    return str(node)


def shell(output, title, description, eyebrow, body, *, sidebar="", actions=""):
    prefix = "../" if output.startswith("learn/") else ""
    canonical = BASE + output
    seo_title = {
        "documentation.html": "Documentation & Guides",
        "installation.html": "Installation on Linux, macOS & Windows",
        "requirements.html": "System Requirements & Included Features",
        "faq.html": "Frequently Asked Questions",
        "learn/readme.html": "README: Open-Source CRM Overview",
        "learn/user-guide.html": "User Guide: Clients, Projects & Website Delivery",
        "learn/operations.html": "Self-Hosting, Deployment & Operations",
        "learn/first-run.html": "Set Up Your First Workspace",
        "learn/architecture.html": "Application Architecture",
        "learn/validation.html": "Project Validation Record",
        "learn/specification.html": "Original Project Specification",
        "learn/license.html": "MIT License",
    }.get(output, title) + " | Hanami CRM"
    graph = [
        {"@type": "WebPage", "@id": canonical + "#webpage", "url": canonical,
         "name": seo_title, "description": description, "inLanguage": "en",
         "isPartOf": {"@id": BASE + "#website"}, "about": {"@id": BASE + "#software"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Hanami CRM", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": "Documentation", "item": BASE + "documentation.html"},
        ] + ([] if output == "documentation.html" else [{"@type": "ListItem", "position": 3, "name": title, "item": canonical}])},
    ]
    document = f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(seo_title)}</title>
<meta name="description" content="{html.escape(description, quote=True)}">
{'<meta name="robots" content="noindex, follow">' if output == 'learn/specification.html' else ''}
<meta name="color-scheme" content="light dark"><meta name="theme-color" content="#f4f7fb">
<link rel="canonical" href="{canonical}">
<link rel="icon" href="{prefix}assets/brand/hanami-mark.png" type="image/png">
<link rel="preload" href="{prefix}assets/fonts/instrument-sans-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{prefix}assets/fonts/hanami-flow-medium.woff2" as="font" type="font/woff2" crossorigin>
<meta property="og:type" content="website"><meta property="og:site_name" content="Hanami CRM">
<meta property="og:title" content="{html.escape(seo_title, quote=True)}">
<meta property="og:description" content="{html.escape(description, quote=True)}"><meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE}assets/social-preview.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Hanami CRM. Your freelance business, in full bloom.">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{html.escape(seo_title, quote=True)}">
<meta name="twitter:description" content="{html.escape(description, quote=True)}"><meta name="twitter:image" content="{BASE}assets/social-preview.png">
<link rel="stylesheet" href="{prefix}style.css"><link rel="stylesheet" href="{prefix}docs.css"><link rel="stylesheet" href="{prefix}effects.css">
<script src="{prefix}theme.js"></script><script src="{prefix}script.js" defer></script><script src="{prefix}docs.js" defer></script><script src="{prefix}effects.js" defer></script>
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace('</', '<\\/')}</script>
</head><body class="docs-page" data-site-root="{prefix}">
<div class="reading-progress" aria-hidden="true"></div>
{HOME.select_one('.svg-definitions')}
<a class="skip-link" href="#main">Skip to content</a>
{chrome('.site-header', output)}
<main id="main" class="wrap">
<header class="doc-hero">
<nav class="breadcrumbs" aria-label="Breadcrumb"><a href="{prefix}index.html">Hanami</a><span aria-hidden="true">/</span>{'<span aria-current="page">Documentation</span>' if output == 'documentation.html' else f'<a href="{prefix}documentation.html">Documentation</a><span aria-hidden="true">/</span><span aria-current="page">{eyebrow}</span>'}</nav>
<p class="eyebrow">{eyebrow}</p><h1>{html.escape(title)}</h1><p class="doc-intro">{html.escape(description)}</p>
<div class="doc-actions">{actions}{'<button class="motion-toggle text-button" type="button" aria-pressed="false" hidden><span class="motion-symbol" aria-hidden="true">Ⅱ</span> <span class="motion-label">Pause motion</span></button>' if output == 'documentation.html' else ''}</div>
</header>
{f'<div class="reading-layout">{sidebar}<article class="prose" id="article">{body}</article></div>' if sidebar else body}
</main>
{chrome('.site-footer', output)}
<span class="sr-only" id="doc-copy-status" role="status"></span>
</body></html>
'''
    dest = SITE / output
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(document)


def resolve_links(soup, source: Path, output: str):
    for node in soup.select("[href], [src]"):
        for attr in ("href", "src"):
            url = node.get(attr)
            if not url or url.startswith("#") or urlsplit(url).scheme:
                continue
            split = urlsplit(url)
            path = (source.parent / split.path).resolve()
            if path in SOURCE_MAP:
                target = relative(SOURCE_MAP[path], output)
            elif path.is_relative_to(SITE):
                target = relative(str(path.relative_to(SITE)), output)
            elif path.is_relative_to(REPO / "assets/screenshots"):
                target = relative("assets/screenshots/" + path.name, output)
            elif path.is_relative_to(REPO):
                target = GITHUB + "/blob/main/" + str(path.relative_to(REPO))
            else:
                raise ValueError(f"Unresolved local URL: {source}: {url}")
            # The maintenance README is intentionally not published as a reader page.
            if target.endswith("website/README.md") or path == SITE / "README.md":
                target = GITHUB + "/blob/main/website/README.md"
            node[attr] = urlunsplit(("", "", target, split.query, split.fragment))


def decorate(soup, output):
    for table in list(soup.select("table")):
        # Screenshots get a gallery instead of being squeezed into data-table cells.
        if table.select("img"):
            gallery = tag("div", **{"class": "doc-gallery"})
            for image in list(table.select("img")):
                figure = tag("figure")
                figure.append(image.extract())
                caption = tag("figcaption")
                caption.string = image.get("alt", "Product screenshot")
                figure.append(caption)
                gallery.append(figure)
            table.replace_with(gallery)
            continue
        wrapper = tag("div", **{"class": "table-scroll", "role": "region", "tabindex": "0", "aria-label": "Scrollable reference table"})
        table.wrap(wrapper)
        for th in table.select("thead th"):
            th["scope"] = "col"
        heads = table.select("thead th")
        if len(heads) == 2 and not any(th.get_text(strip=True) for th in heads):
            heads[0].string, heads[1].string = "Component", "Technology"
    for img in soup.select("img"):
        path = ((SITE / output).parent / img["src"]).resolve()
        if path.suffix == ".png" and path.is_file():
            width, height = struct.unpack(">II", path.read_bytes()[16:24])
            img["width"], img["height"] = str(width), str(height)
        img["loading"], img["decoding"] = "lazy", "async"
        if not img.find_parent("a"):
            link = tag("a", href=img["src"], **{"class": "doc-image-link", "aria-label": "Open full-size image: " + img.get("alt", "screenshot")})
            img.wrap(link)


def index_sections(soup, output, title):
    # Compact, local search index: include all section text, exclude the historical brief.
    if output == "learn/specification.html":
        SEARCH.append({"title": title, "section": "Historical specification", "url": output, "text": "Original project specification and development brief. Historical intent, not a release feature list."})
        return
    section, anchor, words = "Overview", "", []
    for node in soup.find_all(["h2", "h3", "p", "li", "td", "summary", "code"]):
        if node.name in ("h2", "h3"):
            if words:
                SEARCH.append({"title": title, "section": section, "url": output + ("#" + anchor if anchor else ""), "text": " ".join(words)})
            section, anchor, words = node.get_text(" ", strip=True), node.get("id", ""), []
        elif not node.find_parent(["li", "td", "p", "code"]):
            words.append(node.get_text(" ", strip=True))
    if words:
        SEARCH.append({"title": title, "section": section, "url": output + ("#" + anchor if anchor else ""), "text": " ".join(words)})


def sidebar(soup, output):
    links = "".join(f'<a href="{relative(path, output)}"{" aria-current=\"page\"" if path == output else ""}>{label}</a>' for label, path in [
        ("Documentation home", "documentation.html"), ("Features & requirements", "requirements.html"),
        ("Install Hanami", "installation.html"), ("Your first workspace", "learn/first-run.html"),
        ("README", "learn/readme.html"), ("User guide", "learn/user-guide.html"),
        ("Deployment & operations", "learn/operations.html"), ("Architecture", "learn/architecture.html"),
        ("Validation record", "learn/validation.html"), ("FAQs", "faq.html")])
    toc = "".join(f'<a href="#{heading["id"]}">{html.escape(heading.get_text(" ", strip=True))}</a>' for heading in soup.select("h2[id]"))
    # Set mobile disclosure state while parsing, before the article can paint.
    # Native details remain open and fully usable when JavaScript is disabled.
    compact = '<script>if(matchMedia("(max-width: 760px)").matches)document.currentScript.parentElement.querySelectorAll("details").forEach(d=>d.open=false);</script>'
    return f'<aside class="reader-sidebar"><details class="reader-menu" open><summary>Explore the docs</summary><nav aria-label="Documentation">{links}</nav></details><details class="reader-toc" open><summary>On this page</summary><nav aria-label="On this page">{toc or "<span>Full document</span>"}</nav></details>{compact}</aside>'


def build_reader(entry):
    output, source_name, title, description, label = entry
    source = REPO / source_name
    text = source.read_text()
    if source.name == "LICENSE":
        text = "## MIT License\n\n" + text.replace("MIT License\n\n", "", 1)
    text = re.sub(r"^\[!\[.*$", "", text, flags=re.M)
    text = text.replace("<details>", '<details markdown="1">')
    soup = BeautifulSoup(markdown.markdown(text, extensions=["extra", "toc", "sane_lists"], extension_configs={"toc": {"permalink": False}}), "html.parser")
    first = soup.find("h1")
    if first:
        first.decompose()
    for h1 in soup.select("h1"):
        h1.name = "h2"
    resolve_links(soup, source, output)
    decorate(soup, output)
    index_sections(soup, output, title)
    download = "assets/documents/" + Path(output).stem + (".txt" if source.name == "LICENSE" else ".md")
    (SITE / download).parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, SITE / download)
    actions = f'<a class="button button-secondary button-small" href="{relative(download, output)}" download>Download {"license" if source.name == "LICENSE" else "Markdown"} ↓</a>'
    if not source_name.startswith("website/content/"):
        actions += f'<a class="inline-link" href="{GITHUB}/blob/main/{source_name}">View source on GitHub ↗</a>'
    notices = ""
    if output == "learn/readme.html":
        notices = f'<div class="callout"><strong>Prefer a guided installation?</strong><p>The README is reproduced from the repository. Our <a href="../installation.html">OS-specific installation guide</a> walks through the complete setup, and the <a href="../requirements.html">feature overview</a> explains configuration and current limits.</p></div>'
    if output == "learn/specification.html":
        notices = '<div class="callout callout-peach"><strong>Historical specification · not a current feature list</strong><p>This is the original development brief, including aspirations and implementation instructions. It does not establish that a feature exists in the released application. Start with <a href="../requirements.html">current features and requirements</a>, the <a href="user-guide.html">user guide</a>, and the <a href="validation.html">validation record</a>.</p></div>'
    if output == "learn/validation.html":
        notices = '<div class="callout"><strong>A recorded project check</strong><p>Dates and results below belong to the repository’s validation record. They are not a fresh test of your machine, every supported platform, or your SMTP provider.</p></div>'
    end = f'<div class="reader-next"><span>Keep your next step close.</span><a href="{relative("documentation.html", output)}">Back to the documentation library →</a></div>'
    shell(output, title, description, label, notices + str(soup) + end, sidebar=sidebar(soup, output), actions=actions)


def library():
    cards = ""
    for i, entry in enumerate(PAGES):
        output, _, title, description, label = entry
        if output in ("learn/specification.html", "learn/license.html"):
            continue
        cards += f'<a class="library-card" href="{output}"><span class="card-label">{i + 1:02d} / {label}</span><h3>{title}</h3><p>{description}</p><span class="card-arrow" aria-hidden="true">↗</span></a>'
    search = '''<section class="search-panel" aria-labelledby="search-title"><h2 id="search-title">Find your next step.</h2><div id="docs-search-ui" hidden><label for="docs-query">Search the documentation</label><div class="search-input-row"><input id="docs-query" type="search" placeholder="Try Windows, backups, email, or invoices…" autocomplete="off" aria-describedby="search-help"><button class="text-button" id="search-clear" type="button">Clear</button></div><p id="search-help">Search this library locally. No account needed.</p><p id="search-status" role="status"></p><ol id="search-results" class="search-results"></ol></div><noscript><p>Browse the guides below. All documentation is readable without JavaScript.</p></noscript><div class="quick-topics"><a href="installation.html?os=windows#windows">Windows + WSL</a><a href="learn/operations.html#email-test-procedure">Email setup</a><a href="learn/operations.html#backup-and-restore">Backups</a><a href="faq.html">Common questions</a></div></section>'''
    body = search + f'''<section class="library-section" aria-labelledby="library-title"><div class="library-heading"><div><p class="eyebrow">From curious to confident</p><h2 id="library-title">A place for every answer.</h2></div><p>Understand it. Install it. Make it part of your day.</p></div><div class="library-grid">{cards}</div></section><section class="library-reference" aria-labelledby="reference-title"><div><p class="eyebrow">A little more context</p><h2 id="reference-title">The project, in the open.</h2><p>The guides above describe the current application. These references preserve its origins and terms.</p></div><div><a href="learn/specification.html"><strong>Original specification ↗</strong><span>Historical development brief, clearly separated from shipped features.</span></a><a href="learn/license.html"><strong>MIT License ↗</strong><span>Read the full terms for use, modification, and distribution.</span></a><a href="{GITHUB}"><strong>Source on GitHub ↗</strong><span>Explore the code, changes, and issue tracker.</span></a></div></section>'''
    shell("documentation.html", "Room to learn. Space to build.", "Your Hanami CRM documentation library. Read the README, install your workspace, and find clear guidance for the work ahead.", "The Hanami library", body, actions='<a class="button button-primary" href="installation.html">Start with installation →</a><a class="inline-link" href="learn/readme.html">Read the README ↗</a>')


def faq():
    items = json.loads((SITE / "content/faq.json").read_text())
    groups = list(dict.fromkeys(item["group"] for item in items))
    content = '<div class="faq-search" id="faq-search-ui" hidden><label for="faq-query">Find a question</label><input id="faq-query" type="search" placeholder="Search questions and answers…" autocomplete="off"><p id="faq-status" role="status"></p></div>'
    content += '<nav class="faq-categories" aria-label="Question categories">' + "".join(f'<a href="#category-{i}">{group}</a>' for i, group in enumerate(groups)) + '</nav><div id="faq-empty" class="callout" hidden><strong>No matching questions.</strong><p>Try another word, <a href="documentation.html">search the documentation</a>, or <button type="button" class="text-button" id="faq-clear">clear the filter</button>.</p></div>'
    for i, group in enumerate(groups):
        content += f'<section class="faq-group" aria-labelledby="category-{i}"><h2 id="category-{i}">{group}</h2><div class="faq-list">'
        for item in [item for item in items if item["group"] == group]:
            content += f'<details id="{item["id"]}"><summary>{html.escape(item["question"])}<span aria-hidden="true">+</span></summary><div class="faq-answer">{item["answer"]}<a class="answer-link" href="#{item["id"]}">Link to this answer</a></div></details>'
            SEARCH.append({"title": "Frequently asked questions", "section": item["question"], "url": "faq.html#" + item["id"], "text": BeautifulSoup(item["answer"], "html.parser").get_text(" ", strip=True)})
        content += '</div></section>'
    shell("faq.html", "Good questions. Clear answers.", "What Hanami includes, how installation works, and what to expect from your self-hosted CRM. Find an answer before your next step.", "Frequently asked questions", '<div class="faq-page-content">' + content + '</div>')


def main():
    (SITE / "assets/screenshots").mkdir(parents=True, exist_ok=True)
    for path in (REPO / "assets/screenshots").glob("*.png"):
        shutil.copyfile(path, SITE / "assets/screenshots" / path.name)
    for page in PAGES:
        build_reader(page)
    library()
    faq()
    (SITE / "assets/search-index.json").write_text(json.dumps(SEARCH, ensure_ascii=False, separators=(",", ":")))
    urls = ["", "documentation.html", "faq.html"] + [entry[0] for entry in PAGES if entry[0] != "learn/specification.html"]
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{BASE}{url}</loc></url>\n" for url in urls) + "</urlset>\n")
    print(f"Built {len(PAGES) + 2} pages and {len(SEARCH)} searchable sections from repository content.")


if __name__ == "__main__":
    main()
