# Hanami website launch

The production target is **https://khaiyen-salaria.github.io/Hanami/**. This is the static marketing/documentation site; deploying it does not install or expose a Hanami application workspace.

## Prepared release

Run `python website/tools/prepare_launch.py` in the website build environment. It produces:

- `website/dist/site/`: public files for hosting.
- `website/dist/hanami-website.zip`: the same files in a portable archive, including `.nojekyll`.
- `website/dist/launch-manifest.json`: file inventory and sizes, kept outside the public site.

The command rebuilds the repository-derived documentation and validates both the source site and the exact staged directory. It excludes application code, databases, environment files, authoring tools, and website maintenance notes. The packaged pages retain the full README, installation instructions, requirements, FAQ, local fonts, license notices, and screenshots.

Use `python website/tools/check_browser.py` after installing `website/tools/requirements-browser.txt` and Playwright Chromium. It serves the package on a temporary local port and checks all fourteen pages, header geometry, mobile and keyboard navigation, motion controls, reduced motion, content interactions, the nested 404, and no-JavaScript fallbacks.

## Launch on GitHub Pages

The public GitHub repository reported `has_pages: false` on December 26, 2026, and the intended website URL returned HTTP 404. Repository settings, branch publication, and public deployment have not been changed during local preparation.

1. Commit and push the reviewed website changes on `codex/hanami-landing-page`, then merge the reviewed branch into `main`. Include `.github/workflows/website.yml`, `.gitignore`, `README.md`, and `website/`; do not commit `website/dist/`.
2. Wait for the **Hanami website** build job to pass. Relevant pushes and pull requests run validation and save a downloadable package without publishing.
3. In **Settings → Pages → Build and deployment**, select **GitHub Actions** as the source. Check that the `github-pages` environment permits deployments from `main`.
4. Open **Actions → Hanami website → Run workflow**, choose `main`, and run it. The workflow rebuilds, validates, tests, uploads, and then deploys the tested artifact. Publication occurs only for this manual event.
5. Open the deployment's reported URL. Confirm the homepage, documentation search, installation selector, FAQ, dark/light themes, motion controls, full-width header, and a nested missing path. The missing path must return HTTP 404 while its home link works.

The workflow follows [GitHub's custom Pages workflow requirements](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages). GitHub credentials and repository settings are external prerequisites; a local passing build does not prove that a hosted Actions run or deployment has succeeded.

## Search and sharing after publication

- Open the sitemap at `https://khaiyen-salaria.github.io/Hanami/sitemap.xml` and the social image at `https://khaiyen-salaria.github.io/Hanami/assets/social-preview.png`.
- Verify a Search Console URL-prefix property for the exact project URL and submit the sitemap. The site does not include an invented verification token.
- Keep the original specification and 404 excluded from indexing; current product documentation remains indexable.
- GitHub project sites share the domain-root robots file. Do not assume `/Hanami/robots.txt` controls domain crawling.

If a custom domain is chosen, update the canonical base, social URLs, sitemap/robots configuration, preview prefix, and 404 root links before deploying. Do not point a domain at this package while its canonical URLs still name another host.

## Rollback and updates

Retain a successful manual deployment and its downloadable package. To roll back, re-run that successful workflow at its original revision, or deploy a branch/tag containing the previously reviewed website and workflow. Recheck the live URL afterward. Ordinary content changes use the same build and browser checks; only a new manual run publishes them.

This preparation covers the website. Application installation checks are separately dated in `validation.md`; no macOS/Windows installation, live email delivery, or production application hosting is implied by the website launch.
