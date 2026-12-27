# Website validation

The original landing page was validated locally on December 24, 2026, using Chromium 161, Playwright 1.66.1, axe-core, and Lighthouse 13.9.1. The documentation expansion was checked on December 26, 2026, as recorded below. The preview was served at `http://127.0.0.1:4173/Hanami/` using `website/tools/serve.py`.

## Launch preparation and site-wide motion — December 26, 2026

This is the latest revision. The navigation now has a full-width sticky glass surface with an aligned inner container. The mobile menu supports constrained-height scrolling, visible close state, keyboard exit, and focus preservation across breakpoints. Site-wide ambient flow, scroll entrances, interactive glass, button states, screenshot transitions, and lifecycle/FAQ movement follow the owner's design philosophy. The header exposes a persistent motion control on every content page.

Results are recorded in [launch-validation.json](launch-validation.json). Deployment steps and remaining external prerequisites are in [launch instructions](launch.md).

- The production build and expanded metadata checks pass for all fourteen pages. Canonicals, sharing URLs, the exact set of indexable sitemap entries, stylesheet assets, license notices, local links, and search destinations are checked before and after staging.
- `tools/check_browser.py` passes 168 page/theme/width combinations, plus sticky-header geometry, mobile/keyboard navigation, short-screen menus, pause persistence, reduced motion, scroll/pointer effects, search, installation selection, nested 404 handling, and no-JavaScript behavior. These tests use the packaged site and a temporary local server.
- Twenty-eight axe-core audits across all fourteen pages at desktop/light and phone/dark report zero violations for the selected WCAG 2 A/AA and 2.1 AA rules. No page JavaScript errors were recorded.
- A final focused pass on the homepage and documentation library checks running, paused, and reduced-motion states, including the explicit visible-label/name rule: all six combinations pass. The pause icon is drawn as decoration rather than Roman-numeral text. Text entrances keep full opacity to preserve contrast during movement.
- Desktop navigation matching the user's screenshot, the scrolled feature section, and the open mobile menu were visually reviewed. A silent local screen recording captures the new scroll and pointer behavior.
- The final local mobile Lighthouse run scores 98 for performance and 100 for accessibility, best practices, and SEO, with zero layout shift. The visible-label/name audit also passes. These are simulated local results, not field measurements or ranking guarantees.
- The launch ZIP contains 68 public files; each file was compared byte for byte with the validated staging directory. Authoring tools, maintenance notes, application code, and databases are excluded. JavaScript/Python syntax, workflow YAML structure, and Git whitespace checks pass.

GitHub-hosted Actions and the public deployment have not run. The source workflow now validates relevant pushes and pull requests; only a manual dispatch can publish after its build/browser checks succeed. GitHub Pages still needs to be enabled for the repository. Application runtime and operating-system installation checks were not repeated for this website revision.

## Portfolio palette restoration — December 26, 2026

This revision restored the original portfolio's blue identity and purposeful glass across the full site, with the motion redesign retained. See [brand-validation.json](brand-validation.json) and the combined guidance in [motion design](motion-design.md).

- All fourteen pages passed the selected axe-core WCAG 2 A/AA and 2.1 AA checks in both themes at 1440px and 390px: 56 audits with zero reported violations. FAQ answers were expanded for these checks.
- No horizontal page overflow in those audits or additional representative page checks at 320, 768, 1024, and 1920px. No page JavaScript errors were reported.
- Theme switching, reload persistence, browser theme-color metadata, navy code-block surfaces, workflow playback, cross-page pause persistence, and reduced-motion behavior passed.
- Desktop light/dark homepage views and the dark mobile FAQ were visually reviewed. The sharing card was regenerated from its updated source.
- All fourteen pages passed local link, fragment, metadata, JSON-LD, sitemap, and search-target checks. Changed JavaScript passed syntax checks, and Git whitespace checks passed.
- A fresh local mobile Lighthouse run on the homepage scored 100 for performance, accessibility, best practices, and SEO, with zero layout shift and zero blocking time. These are simulated local measurements, not field data or ranking guarantees.

The application installation and functional checks below are earlier records; this palette pass does not represent a new installation test.

## Motion redesign — December 26, 2026

This revision introduced the requested Engaging Explainer skill as a live, silent SVG workflow and redesigned product/documentation system. See [motion design](motion-design.md) and [redesign-validation.json](redesign-validation.json). Its palette was subsequently corrected as recorded above.

- All fourteen pages, including the custom 404, passed axe-core's selected WCAG 2 A/AA and 2.1 AA checks at 1440px/light and 390px/dark: 28 audits with zero reported violations. All FAQ answers were open during the FAQ audits.
- No page overflow at those combinations. Representative homepage, library, installation, requirements, FAQ, README, and specification views also passed at 320, 375, 768, 1024, and 1920px; the homepage received an additional 600px visual check.
- The full browser pass recorded no page JavaScript errors. Search and its network-failure/retry path, all six OS preparation options, query persistence, deep links, code copying and fallback, FAQ filtering, gallery selection and image-failure recovery, and mobile navigation passed.
- Motion autoplay, pause persistence, manual stage selection, viewport suspension, and reduced-motion behavior passed. The project token stayed inside the illustration at 20 sampled frames per second. Arbitrary-time rendering was deterministic, and frame 16 matched frame 0 exactly.
- Timeline stills were inspected at 1.8, 2.7, 5.1, 5.9, 8.4, 11.3, 13.2, 14.4, and 15.5 seconds. Desktop/mobile page views and the new sharing image were visually reviewed.
- Without JavaScript, navigation, the static workflow overview, all OS instructions, native FAQ disclosures, README content and its twenty screenshots, and the nested 404 return path remain usable.
- Local link, anchor, title, metadata, JSON-LD, sitemap, and search-destination checks pass for all fourteen pages. JavaScript syntax and Git whitespace checks pass.

| Page / preset | Performance | Accessibility | Best practices | SEO | CLS |
| --- | --- | --- | --- | --- | --- |
| Homepage / mobile | 100 | 100 | 100 | 100 | 0 |
| Documentation library / mobile | 100 | 100 | 100 | 100 | 0 |
| Installation / mobile | 100 | 100 | 100 | 100 | 0 |
| Homepage / desktop | 100 | 100 | 100 | 100 | <0.001 |

An initial installation audit found a layout shift when mobile navigation disclosures closed after first paint. Their initial state now updates synchronously during HTML parsing. The final installation audit records zero CLS and a performance score of 100; native disclosure behavior, no-JavaScript content, and mobile accessibility were rechecked after the fix. The original and corrected measurements are both retained in the JSON record.

These are local simulated measurements. No public deployment, real-device certification, or application runtime change is claimed. The earlier isolated application installation check below remains a separate record.

## Documentation expansion — December 26, 2026

The site now has thirteen public content pages plus the custom 404. Results are recorded in [documentation-validation.json](documentation-validation.json).

- All fourteen HTML files passed `tools/check_site.py`: local URLs, anchors, unique titles, one H1 per page, descriptions, canonical metadata, JSON-LD parsing, sitemap destinations, and search targets.
- All thirteen content pages passed axe-core's selected WCAG 2 A/AA and 2.1 AA checks at desktop/light (1440px) and phone/dark (390px): 26 audits with zero reported violations.
- No horizontal page overflow at those page/theme combinations. Seven representative pages also passed at 320, 375, 768, 1024, and 1920 pixels. Wide reference tables and code samples scroll within their own containers.
- All six preparation paths (Ubuntu/Debian, Fedora, Arch, openSUSE, macOS, Windows WSL) switch correctly, persist through query parameters/reload, and open from direct section links. Changing platforms clears a stale platform fragment.
- Code copying succeeds with permission and selects the text for manual copying when permission is denied.
- Documentation search passes results, no results, clearing, literal-input rendering, failed-index loading, and retry checks. FAQs pass filtering, empty state, clearing, and direct-answer opening.
- Mobile navigation opens and closes with Escape. With JavaScript disabled, all platform instructions are visible, FAQ disclosures work, and the README contains all twenty screenshot images.
- Desktop/light and phone/dark reader views were visually inspected. Nested missing paths return HTTP 404 and a working home link. Successful interaction flows produced no page JavaScript errors.
- Public staging includes the reader pages and supporting assets while excluding maintenance sources/tools and application/private data. JavaScript syntax and Git whitespace checks pass.

### Local Lighthouse samples

| Page / preset | Performance | Accessibility | Best practices | SEO | CLS |
| --- | --- | --- | --- | --- | --- |
| Homepage / mobile | 100 | 100 | 100 | 100 | 0 |
| Documentation library / mobile | 100 | 100 | 100 | 100 | 0 |
| Installation / mobile | 100 | 100 | 100 | 100 | 0 |
| Documentation library / desktop | 100 | 100 | 100 | 100 | 0 |

These are local simulated audits, not field data, ranking guarantees, or a complete accessibility certification. The full article/library content is delivered as HTML; Markdown rendering is a build-time operation.

### Installation smoke check

A temporary copy of tracked application files was used with an isolated Python 3.12.15 environment on Linux x86_64. No existing workspace, database, or SMTP credentials were used. The runtime dependencies installed successfully and `pip check` passed. Database migration, template seeding, administrator creation, and optional fictional demo seeding passed. The localhost web server returned an OK database health result and a working sign-in page. The separate scheduler started successfully, and a second scheduler was rejected by its instance lock. Both test processes were stopped afterward.

The OS preparation package-manager commands were reviewed, not run on every distribution. macOS, Windows WSL, live SMTP, production hosting, and hardware capacity were not executed or benchmarked. The installation page cites official platform/tool instructions and states these limits. The repository's separate application validation record remains reproduced as a dated source document; it is not presented as a new test run.

## Original landing-page checks — December 24, 2026

- No horizontal page overflow at 320, 375, 390, 768, 1024, 1440, and 1920 CSS pixels.
- Desktop and phone layouts visually reviewed, including dark mode and the sharing image.
- All four screenshot selectors update the image, alternative text, caption, selected state, and full-size image link. A simulated image-load failure preserves the current image and succeeds on retry.
- Clipboard success copies both exact commands. Simulated permission denial selects the commands for manual copying.
- Light/dark switching persists after reload. Theme and motion controls continue working when browser storage is unavailable.
- Motion pause persists after reload. The reduced-motion setting disables animation and smooth scrolling.
- Mobile navigation supports Enter, Escape, focus on the first menu link, and focus transfer to the selected destination.
- FAQ disclosures support keyboard activation and remain usable without JavaScript.
- Without JavaScript, the mobile page retains visible content, navigation, screenshot links, and native disclosures.
- All local links and published assets return HTTP 200. A nested missing path returns the custom page with HTTP 404 and a working home link.
- Exactly one H1; valid JSON-LD parsing; no duplicate IDs, broken anchor destinations, or missing section-label targets.
- Zero axe-core violations for the selected WCAG A/AA checks in light and dark themes at both 1440 and 375 pixels. The separate experimental visible-label/name check also passes.
- No JavaScript errors or unexpected failed requests during successful interaction flows.
- JavaScript and Python syntax checks, sitemap XML parsing, workflow YAML parsing, and `git diff --check` pass.

The first accessibility pass identified brief low-contrast intermediate colors during theme changes. Background transitions were removed while retaining hover movement. The repeated checks pass in both themes. A visible-brand-label spacing issue was also corrected and rechecked.

## Original landing-page Lighthouse

Local mobile and desktop runs use Lighthouse's simulated throttling presets, not field measurements from a deployed site. Category scores are recorded in `validation.json` alongside measured loading metrics and the functional-check summary.

| Category | Mobile | Desktop |
| --- | --- | --- |
| Performance | 99 | 100 |
| Accessibility | 100 | 100 |
| Best practices | 100 | 100 |
| SEO | 100 | 100 |

Lighthouse scores are point-in-time local results, not promises about rankings, production performance, or complete accessibility. The local Python server does not apply production compression or cache headers. The large original screenshot is deliberately retained with a full-size link so product text can be inspected; additional screenshots load on demand.

## Logo and font revision

The blue H logo and original Hanami Flow Regular/Medium fonts were checked after integration. All 209 mapped characters per face parse in both TTF and WOFF2. Every heading character is covered. Accent and descender bounds fit the font metrics. The logo contains a real alpha channel, and its 1254 × 1254 dimensions match the HTML. The updated social preview renders at 1200 × 630.

The responsive, interaction, and light/dark axe checks were repeated successfully. A mobile layout shift caused by the enhanced menu initializing after first paint was fixed by moving the layout class into the early theme bootstrap. The final mobile audit records zero cumulative layout shift. The table above and validation.json reflect the updated brand; initial audit results remain recorded separately in the JSON.

## After publication

The GitHub Actions workflow is prepared but has not been run. Confirm the deployed URL, HTTPS, host compression and caching, social-image fetching, custom 404 behavior, and external navigation on the live site. Verify the Search Console property and submit its sitemap. Review with a screen reader and real mobile devices; browser automation does not replace those checks. No production indexing or public deployment is claimed.
