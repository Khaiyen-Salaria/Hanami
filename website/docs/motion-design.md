# Hanami motion redesign

The website was redesigned using the [Engaging Explainer skill](https://github.com/Barty-Bart/motion-graphics/blob/main/skills/explainer-engaging/SKILL.md) from [Barty-Bart/motion-graphics](https://github.com/Barty-Bart/motion-graphics), reviewed at commit `3d83d987d658601d8a1269eb691622bdcd427335`.

## Direction

The product story is “one project, every next step.” A single document token travels through four illustrated moments from Hanami's fourteen-stage lifecycle. Each station reacts to its arrival, the camera follows the token, and a final pull-back reveals the connected course before returning to the beginning. The labels describe real workflow concepts; the example project and simplified UI are explicitly presented as illustrations. The animation does not claim that Hanami automatically approves work, processes payments, or deploys websites.

The wider design follows the owner's **Clear, Fluid, and Alive** philosophy and existing portfolio. Light mode uses cool white and blue surfaces; dark mode uses deep navy (`#071323`), layered blue panels, and sky-blue/cyan highlights. The portfolio's peach primary action provides a small warm accent. Translucent navigation, workflow, screenshot, and search surfaces give glass a specific purpose. Slowly moving blue/cyan light carries the same atmosphere down the page. The owner's existing blue H logo and original Hanami Flow typeface remain. Instrument Sans carries body text; system monospace is reserved for small labels.

## Combined design guidance

The motion skill adds storytelling to the established brand; it does not replace the owner's design philosophy or the portfolio's other guides. The palette correction was a polish pass: the earlier warm-ivory and green-tinted neutrals conflicted with the original blue direction. Layout, product content, typography, and the workflow sequence were retained.

- **Owner's philosophy:** `Downloads/design-philosophy.md`, supported by the existing portfolio's theme tokens. Clarity, blue identity, purposeful glass, accessible contrast, and gentle motion are the governing choices.
- **Unified Design Creator:** the owner's local `Documents/sklls/SKILL.md`. Applied its semantic color roles, hierarchy, reusable components, and explicit motion purpose and fallback.
- **Unslop by Damir Sokolovsky:** [original guide](https://heydamir.design/unslop), CC BY 4.0, read from the owner's `Downloads/unslop-main.zip`. Applied in polish mode to consistency, contrast, copy, and restraint. The owner's explicit glass and blue-light preferences take precedence over the guide's generic defaults. No skill text is reproduced in the public site.
- **Engaging Explainer:** the requested Barty-Bart skill supplies the connected workflow, deterministic timing, reactive stations, and camera framing described below.

Product: an open-source freelance business workspace. Character: clear, fluid, and alive. World: blue light and transparent layers. Main moments: understand the workflow, inspect the real product, and choose an installation path. Signature: the blue H, Hanami Flow, and one project moving through a connected course.

The homepage now has a split introduction and live workflow, a screenshot gallery with a side navigation, three product chapters, the full lifecycle, an ownership diagram, OS-specific installation entries, a documentation index, FAQs, and a closing action. Documentation uses a shared split introduction, unboxed reading column, sticky navigation, active section indicator, and reading progress. The library, FAQ page, installation guide, all readers, and 404 share the same system.

## Applying a video skill to a website

The requested artifact is a website. The skill's continuous-shot method, deterministic timeline, reactive stations, restrained camera motion, and frame review were adapted to an interactive SVG instead of a rendered video. The site is silent and does not download or play an audio track. Fonts remain locally hosted website assets rather than duplicated base64 files. The implementation requires no video player, third-party animation runtime, external font service, or canvas dependency.

`motion.js` contains the beat sheet and animation logic. `window.HanamiMotion.seek(seconds)` renders a frame independently of previous frames. `duration` is 16 seconds; `seek(16)` and `seek(0)` are identical. The API also exposes `overview()`, `time`, and `running` for inspection. The SVG and its static fallback are authored in `index.html`. The easing/keyframe helpers follow the MIT-licensed skill; its license is included in `assets/licenses/motion-graphics.txt`.

| Time | Moment |
| --- | --- |
| 0–2.2 s | Initial inquiry and brief capture |
| 2.2–3.2 s | Travel to scope and planning |
| 3.2–5.4 s | Planning progress and recorded approval |
| 5.4–6.4 s | Travel to review |
| 6.4–8.6 s | Illustrative QA checks |
| 8.6–9.6 s | Travel to handover |
| 9.6–11.8 s | Handover result and readable hold |
| 11.8–14.4 s | Whole-course reveal and gradual reset |
| 14.4–16 s | Return to the initial framing |

## Visitor controls

- Pause/play persists across pages. Selecting a story moment pauses playback and opens that moment as a still.
- Reduced-motion users start with the whole-course overview; no animation loop runs. They can select individual stills.
- The loop stops when the illustration leaves the viewport or the document becomes hidden, and resumes without skipping through unseen time.
- Without JavaScript, the complete SVG overview, page copy, links, screenshots, and native FAQ disclosures remain available.
- Section entrances are a brief, restrained enhancement of already visible content. They respect pause/reduced-motion settings and do not hide content when JavaScript fails.
- Reading progress follows the visitor's own scroll. Long tables and code scroll inside their containers; the page does not pan horizontally.

## Motion beyond the hero

The owner's launch-preparation review asked for the rest of the site to feel alive as well. `effects.css` and `effects.js` extend the existing identity with a shared motion system. The full-width sticky header includes a persistent pause/play control on every content page, alongside the theme switch. Both controls retain their settings between pages.

| Effect | Purpose and trigger | Timing and movement | Static alternative |
| --- | --- | --- | --- |
| Blue/cyan ambient light | Carry the brand atmosphere through scrolling | Two transform-only layers drift over 26 and 34 seconds | Paused by default without JavaScript; stopped by pause, hidden-tab, or reduced-motion settings |
| Section and card entrances | Clarify the progression through product chapters | Enter once on intersection; 28px rise over 900ms; sibling delay capped at 225ms | All content is visible in the HTML; a pause finishes active entrances |
| Glass reflections | Respond locally to a mouse or trackpad | Pointer position changes the reflection on the hovered surface; screenshot tilt capped at 1.5°/2° | No tilt or pointer tracking on coarse pointers or reduced motion; no continuous JavaScript loop |
| Buttons and navigation | Make hover, focus, and pressed states distinct | Short lift, arrow movement, underline, and a passing reflection | Instant color/focus states remain available |
| Screenshot transition | Confirm the selected gallery view changed | 420ms fade/scale after the new image has loaded | Immediate image replacement |
| Lifecycle and FAQ details | Show progression and disclosure | 1.2s line reveal; 400ms answer entrance | Complete line and native disclosure content |
| Closing section light | Finish with the same atmosphere | Slow local light movement after entering the viewport | Static blue panel |

The effects use transforms and opacity for continuous motion, native browser animations for entrances, and pointer events only while interacting. There is no scroll hijacking, audio, third-party animation runtime, or hidden-content dependency.

## Maintenance

Edit `index.html`, `style.css`, `docs.css`, `effects.css`, `script.js`, `docs.js`, `effects.js`, and `motion.js` for visual changes. Rebuild all documentation using `tools/build_site.py` after changing the shared header/footer or generator, and run `tools/check_site.py`. The sharing card source is `tools/social-preview.html`; regenerate it using `tools/generate_social_preview.py`.

The publishing workflow stages all site assets through `tools/prepare_launch.py` and runs browser checks. There is no automatic publication triggered by an ordinary push.
