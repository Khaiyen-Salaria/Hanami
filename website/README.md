# Hanami CRM website and documentation

A standalone static product and documentation website for Hanami CRM, built with HTML, CSS, and vanilla JavaScript. Generated documentation HTML is included for immediate preview; rebuilding it uses two Python development packages. The published site has no server-side runtime or production dependencies. The Flask application is independent of this website.

## Preview

From the Hanami repository root:

```bash
python3 website/tools/serve.py
```

Open **http://127.0.0.1:4173/Hanami/**. Use `--port 4174` if the default port is occupied. This preview serves the same subdirectory path as GitHub Pages and returns the custom page for missing URLs. Stop it with Ctrl+C.

## Documentation library

The homepage links to twelve additional pages:

| Page | Purpose and source |
| --- | --- |
| `documentation.html` | Searchable library and guided entry points |
| `installation.html` | Linux distribution/macOS/Windows WSL preparation and nine shared setup steps; `content/installation.md` |
| `requirements.html` | Requirements, included features, configuration needs, and service boundaries; `content/requirements.md` |
| `faq.html` | 29 categorized, searchable questions; `content/faq.json` |
| `learn/readme.html` | Full repository `README.md`, with a designed screenshot gallery |
| `learn/user-guide.html` | Repository `docs/user-guide.md` |
| `learn/operations.html` | Repository `docs/deployment.md` |
| `learn/first-run.html` | First sign-in, business settings, evaluation, and update guidance; `content/first-run.md` |
| `learn/architecture.html` | Repository `docs/architecture.md` |
| `learn/validation.html` | Repository `docs/validation.md`, labeled as the recorded application checks |
| `learn/specification.html` | Original `docs/requirements.md`, prominently labeled as historical intent, not shipped features |
| `learn/license.html` | Complete repository `LICENSE` |

All article text is delivered in static HTML. The reader adds a table of contents, document navigation, readable code/table layouts, copy buttons, full-size screenshot links, and original Markdown downloads. External badge images in the README are omitted; its document content is retained. All 20 source screenshots are copied unchanged and loaded lazily in the reader.

Local search loads `assets/search-index.json` only when used. It indexes current guide sections and FAQs; the historical specification has only a labeled overview entry to avoid mixing aspirations with current behavior. Search does not send queries to an external service. The OS selector has shareable query parameters and honors section links. Every platform's preparation instructions and native FAQ disclosures remain usable without JavaScript.

### Rebuild after content changes

From the repository root, create a separate website development environment:

```bash
python3 -m venv /tmp/hanami-website-build
/tmp/hanami-website-build/bin/python -m pip install -r website/tools/requirements.txt
/tmp/hanami-website-build/bin/python website/tools/build_site.py
/tmp/hanami-website-build/bin/python website/tools/check_site.py
```

Use Python 3.12 or later for the website builder. This environment is separate from Hanami's application environment. Edit the source Markdown/JSON or the builder instead of hand-editing generated pages. The builder also regenerates the search index, downloadable documents, screenshot copies, and sitemap. It uses the homepage's shared header/footer as its shell. The publishing workflow runs this build and link check before staging the site, keeping the website README and guides synchronized with the chosen repository revision.

`check_site.py` validates local targets, fragments, unique page titles, H1 counts, metadata, JSON-LD, sitemap entries, and search destinations. See [validation](docs/validation.md) for browser and isolated installation checks and their limitations.

### Build the launch package

```bash
/tmp/hanami-website-build/bin/python website/tools/prepare_launch.py
```

This rebuilds the documentation, validates the source and staged HTML, and writes `website/dist/site/`, `website/dist/hanami-website.zip`, and a file manifest. Only public files are included. Generated launch output is Git-ignored. Preview the exact package with `python3 website/tools/serve.py --directory website/dist/site --port 4174`.

For the browser regression checks, install `website/tools/requirements-browser.txt` in the same development environment, run `python -m playwright install chromium`, then `python website/tools/check_browser.py` using that environment's Python. The browser check starts and stops its own localhost server and checks the staged package. See [launch instructions](docs/launch.md) for deployment and rollback.

## Design and content

The design follows the owner's portfolio philosophy, **Clear, Fluid, and Alive**, combining Unified Design Creator, [Unslop by Damir Sokolovsky](https://heydamir.design/unslop) (CC BY 4.0), and the requested [Engaging Explainer skill](https://github.com/Barty-Bart/motion-graphics/blob/main/skills/explainer-engaging/SKILL.md). Cool white and blue surfaces, deep navy dark mode, sky-blue/cyan accents, purposeful glass, and the portfolio's peach primary action frame the original Hanami Flow display typeface and Instrument Sans body copy. The blue H mark retains its reference to the owner's Euraolly E logo. The motion skill adds a continuous workflow story within this existing identity. A persistent motion pause control and reduced-motion support are included. See [motion design](docs/motion-design.md) for the combined guidance, attribution, timeline, website adaptations, and controls; [brand assets](docs/brand-assets.md) records the existing logo/font sources and licenses.

The homepage includes:

- The supplied positioning and five SEO pillars, placed naturally in the introduction, feature headings, lifecycle section, self-hosting section, and FAQs.
- Four original repository screenshots, explicitly labeled as fictional demonstration data. The gallery loads additional screenshots only when selected, and each image links to its full-size original.
- A silent, sixteen-second live SVG story: one example project moves through inquiry, planning, review, and handover. The full fourteen-stage workflow remains described separately. Any moment can be selected as a still; playback stops outside the viewport and for reduced-motion users.
- Flowing blue/cyan light, scroll reveals through the product sections and documentation, glass reflections that respond to the pointer, button highlights, screenshot transitions, and lifecycle line reveals. The header's motion control pauses these effects across pages; reduced motion keeps the content static and readable.
- The fourteen documented website lifecycle stages, MIT licensing, honest product limits, and links to the real setup and deployment guides.
- Native FAQ disclosures, keyboard-accessible controls, a mobile navigation menu, theme persistence, and a clipboard button with a selection fallback.
- Useful content and navigation without JavaScript. No tracking scripts or external font requests.

Product facts come from the repository README, LICENSE, user/deployment guides, and implementation at base commit `7c42e8e`. The documentation expansion checks Python/configuration defaults, administrator access, email test modes, scheduler locking, and PDF font handling against the code. The installation guide links official Microsoft, Apple, and Astral documentation for platform/tool preparation. Hardware capacity is explicitly unbenchmarked. Screenshots are copied unchanged from `assets/screenshots/`. No usage metrics, testimonials, hosted demo, customer counts, or unsupported product features are invented.

## SEO configuration

The expected GitHub Pages address is **https://khaiyen-salaria.github.io/Hanami/**. This is a deployment assumption, not confirmation that a public site is live.

Every public content page includes a unique title and description, one H1, semantic headings, a canonical URL, and Open Graph/Twitter metadata. The homepage includes `WebSite`, `WebPage`, and `SoftwareApplication`/`SoftwareSourceCode` structured data; library pages add `WebPage` and `BreadcrumbList`. A sitemap lists the twelve indexable content pages. The historical specification is readable but marked noindex so its aspirations do not become current-feature search results; the custom 404 is also noindex. All main copy is in the HTML response. Structured data does not include fabricated reviews or promise search-result enhancements.

| SEO pillar | Primary placement |
| --- | --- |
| Self-hosted CRM | Page title, hero eyebrow, ownership section, FAQ |
| Open-source project management | Feature heading and supporting copy |
| Freelance business management | Hero positioning and feature section |
| Website development lifecycle management | Lifecycle heading, fourteen stages, FAQ |
| Client and agency management | Feature heading and scope-aware FAQ |

Google's [SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide), [crawlable-link guidance](https://developers.google.com/search/docs/crawling-indexing/links-crawlable), and [software structured-data documentation](https://developers.google.com/search/docs/appearance/structured-data/software-app) informed the implementation. Search rankings and rich results are not guaranteed.

If using another domain or repository path, update `BASE` in `tools/build_site.py`, the absolute site URLs in `index.html` and `robots.txt`, and the root-relative links in `404.html`. Rebuild to update documentation metadata and the sitemap. Keep canonical URLs, JSON-LD IDs, and the social image URL consistent. The preview server's `PREFIX` and the link checker's root-path mapping also need to match the new path.

`robots.txt` is included for standalone hosting. On a GitHub project site, crawlers consult the domain-root `/robots.txt`, not `/Hanami/robots.txt`. Submit the exact sitemap URL through a verified Search Console URL-prefix property after publishing. Do not modify the portfolio's domain-wide robots file without considering the other sites it serves.

## Publish when ready

The workflow in `.github/workflows/website.yml` validates and packages public website files on relevant pushes and pull requests. It excludes the Flask application, data, development tools, and website maintenance docs. Only an explicit manual run proceeds to publication; build and browser checks must pass first.

1. Review and merge the landing-page changes to the repository's default branch.
2. In GitHub, set **Settings → Pages → Build and deployment → Source** to **GitHub Actions**.
3. Run **Actions → Hanami website → Run workflow** on the intended branch.
4. Verify the URL reported by the deployment, all assets, sharing metadata, the custom 404, and the documentation links.
5. Verify the URL-prefix property in Google Search Console, submit `https://khaiyen-salaria.github.io/Hanami/sitemap.xml`, and inspect the homepage.

The workflow follows the [GitHub Pages custom-workflow documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages). It has been prepared locally; repository settings and public deployment remain unchanged.

For another static host, publish the contents of `website/dist/site/` after running `prepare_launch.py`. Configure its missing-page handler to return `404.html` with HTTP 404. Keep deployment URLs consistent as described above.

## Maintenance

- Copy and metadata: `index.html`.
- Documentation source, generated page metadata, and layouts: `content/`, repository Markdown, and `tools/build_site.py`.
- Reader/library styling and interactions: `docs.css` and `docs.js`.
- Deterministic workflow story and timeline: `motion.js`; SVG artwork and static fallback: `index.html`.
- Color, type, responsive layout, and motion: `style.css`.
- Controls and progressive enhancement: `script.js`; early theme restoration: `theme.js`.
- Shared ambient flow, scroll reveals, and interactive surfaces: `effects.css` and `effects.js`.
- Sharing image: `assets/social-preview.png`. Its editable HTML source is `tools/social-preview.html`.
- Logo: `assets/brand/hanami-mark.png`. Font files: `assets/fonts/hanami-flow-*`; editable source: `tools/build_hanami_font.py`.
- Verification results: `docs/validation.md`.

To regenerate the sharing image, use an optional development environment with Playwright and Chromium, then run `python website/tools/generate_social_preview.py`. These tools are not needed to serve the website.
