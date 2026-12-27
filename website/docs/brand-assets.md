# Hanami identity update

The owner requested a new Hanami logo using the Euraolly blue E as a reference, plus an original font based on the portfolio's Clear, Fluid, and Alive philosophy.

## Logo

Reference inspected: `/home/canadianham/Downloads/1000167227.png`, the owner's layered blue E mark. The new H uses related ribbon shapes, blue/azure color, rounded outer corners, and diagonal cuts. The original E file is unchanged.

Final asset: `assets/brand/hanami-mark.png`, a 1254 × 1254 transparent PNG. Created with the built-in image-generation tool and copied unchanged into the repository. It is used in navigation, footer, self-hosting illustration, favicon, error page, and sharing image. The previous flower mark has been removed from the site. The motion redesign retains this asset unchanged; see [motion design](motion-design.md) for the updated page system.

Generation prompt:

> Use case: logo-brand. Asset type: production symbol for the Hanami CRM website, no wordmark. Generate one new logo using the provided blue E logo only as a design reference, not as the letter to reproduce. Create a very clear capital H monogram for Hanami, using the reference's layered ribbon geometry, precise diagonal cuts, subtly softened outer corners, and blue/cyan palette. Two balanced upright ribbon stems joined by a broad central bridge, immediately readable as H at 24px. Clean vector-like flat shapes with restrained blue shading: rich cobalt and bright azure, with only one understated darker fold at an intersection. Mature, simple, intentional, embodies clear/fluid/alive. A single centered H symbol filling approximately 88 percent of a square canvas with even transparent padding. Genuinely transparent background, no black/white/checkerboard backdrop, no tile, no text, no letters other than H, no flower, no orbit, no 3D extrusion, no cast shadow, no glow, no tiny details. Crisp solid edges, useful in light and dark themes.

## Hanami Flow

Hanami Flow is an original display typeface created for this project. All letter outlines are authored in `tools/build_hanami_font.py`; none are imported from or traced over another font.

- **Clear:** open counters, generous x-height, distinct capital I, lowercase l, and numeral 1.
- **Fluid:** continuous curved shoulders, oval bowls, and rounded terminals.
- **Alive:** lifted terminals in a and u, an open e, and a gently curved l.

The fonts include 209 mapped characters per face: uppercase/lowercase Latin, digits, common punctuation, selected currency signs, and common precomposed Latin accents. This is a display family, not a comprehensive multilingual text family. Unsupported characters can use the CSS fallback. It has explicit kerning pairs and consistent line metrics; no hand-tuned screen hinting or variable-font axis is included.

| Face | Installable file | Website file |
| --- | --- | --- |
| Regular / 400 | `assets/fonts/hanami-flow-regular.ttf` | `assets/fonts/hanami-flow-regular.woff2` |
| Medium / 500 | `assets/fonts/hanami-flow-medium.ttf` | `assets/fonts/hanami-flow-medium.woff2` |

Hanami Flow is applied to the wordmark and headings. Instrument Sans remains the companion for paragraph copy and controls. The original font source and binary files are distributed under the repository's MIT License; see `assets/fonts/Hanami-Flow-LICENSE.txt`.

For a local specimen, run the preview server and open `/Hanami/tools/font-specimen.html`. The page shows both weights, glyph coverage, spacing, and several sizes. It is a development artifact excluded from the public deployment workflow.

To rebuild the fonts in a separate development environment:

```bash
python -m pip install fonttools brotli skia-pathops
python website/tools/build_hanami_font.py
```

The website does not require these packages. It serves the local WOFF2 files directly. The font build uses FontTools and Skia PathOps for outline conversion and font packaging, not for generating or substituting existing letter designs.
