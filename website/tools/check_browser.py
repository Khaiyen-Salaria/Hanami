"""Exercise the production site's navigation, motion, and content in Chromium."""
import argparse
from functools import partial
from http.server import ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from playwright.sync_api import sync_playwright, expect

from serve import Handler


class QuietHandler(Handler):
    def log_message(self, *_args):
        pass


def check(site):
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(site)))
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base = f"http://127.0.0.1:{server.server_port}/Hanami/"
    errors = []
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            context = browser.new_context(reduced_motion="reduce")
            page = context.new_page()
            page.on("pageerror", lambda error: errors.append(str(error)))
            pages = sorted(str(path.relative_to(site)) for path in [*site.glob("*.html"), *site.glob("learn/*.html")])
            for theme in ["light", "dark"]:
                context.add_init_script(f'localStorage.setItem("hanami-site-theme", "{theme}")')
                for width in [320, 390, 760, 761, 1103, 1440]:
                    page.set_viewport_size({"width": width, "height": 850})
                    for path in pages:
                        assert page.goto(base + path).status == 200
                        page.evaluate("document.fonts.ready")
                        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), (path, width, theme)
                        if path == "404.html":
                            continue
                        geometry = page.locator(".site-header").bounding_box()
                        assert geometry["x"] == 0 and abs(geometry["width"] - width) < 1, (path, width)
                        assert page.locator(".header-inner").evaluate("e => e.scrollWidth <= e.clientWidth + 1"), (path, width)
                        assert page.locator(".nav-motion").is_visible()
                        expect(page.locator(".nav-motion")).to_be_disabled()
                        if width <= 760:
                            page.locator(".menu-toggle").click()
                            expect(page.locator("#main-nav")).to_be_visible()
                            expect(page.locator("#main-nav a").first).to_be_focused()
                            page.keyboard.press("Escape")
                            expect(page.locator("#main-nav")).to_be_hidden()
                            expect(page.locator(".menu-toggle")).to_be_focused()
                print(f"All pages: {theme} navigation and overflow checks passed", flush=True)

            page.set_viewport_size({"width": 1103, "height": 790})
            page.goto(base)
            page.evaluate("scrollTo(0, 700)")
            assert page.locator(".site-header").bounding_box()["y"] == 0
            page.set_viewport_size({"width": 390, "height": 200})
            page.locator(".menu-toggle").click()
            assert page.locator("#main-nav").evaluate("e => e.getBoundingClientRect().bottom <= innerHeight + 1")
            page.locator("#main-nav a:visible").last.scroll_into_view_if_needed()
            page.keyboard.press("Escape")
            page.set_viewport_size({"width": 390, "height": 850})
            page.goto(base)
            page.locator(".menu-toggle").click()
            page.locator('#main-nav a[href="#workspace"]').click()
            expect(page.locator("#workspace")).to_be_focused()
            expect(page.locator("#main-nav")).to_be_hidden()
            page.locator(".menu-toggle").click()
            page.locator(".menu-toggle").focus()
            page.keyboard.press("Tab")
            expect(page.locator("#main-nav")).to_be_hidden()
            page.set_viewport_size({"width": 1103, "height": 790})
            expect(page.locator(".menu-toggle")).to_be_hidden()
            expect(page.locator("#main-nav")).to_be_visible()
            page.locator("#main-nav a").first.focus()
            expect(page.locator("#main-nav a").first).to_be_focused()
            page.set_viewport_size({"width": 390, "height": 850})
            expect(page.locator(".menu-toggle")).to_be_focused()
            response = page.goto(base + "missing/nested/page")
            assert response.status == 404
            expect(page.locator('a[href="/Hanami/"]').first).to_be_visible()
            assert page.request.get(base + "tools/prepare_launch.py").status == 404
            assert page.request.get(base + "docs/launch.md").status == 404
            context.close()

            context = browser.new_context(viewport={"width": 1440, "height": 1000}, reduced_motion="no-preference")
            page = context.new_page()
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.goto(base)
            page.wait_for_function("window.HanamiMotion?.running")
            assert page.evaluate('getComputedStyle(document.body,"::before").animationPlayState') == "running"
            page.locator(".feature-card").first.scroll_into_view_if_needed()
            expect(page.locator(".feature-card").first).to_have_class("feature-card is-visible")
            page.locator(".feature-card").first.hover()
            page.wait_for_function('document.querySelector(".feature-card").style.getPropertyValue("--pointer-x") !== ""')
            page.locator(".nav-motion").click()
            expect(page.locator(".nav-motion")).to_have_attribute("aria-pressed", "true")
            assert page.evaluate('getComputedStyle(document.body,"::before").animationPlayState') == "paused"
            assert page.evaluate('document.querySelector(".feature-card").getAnimations().filter(a => a.playState === "running").length') == 0
            assert page.locator(".feature-card").first.evaluate('e => e.style.getPropertyValue("--pointer-x")') == ""
            page.goto(base + "documentation.html")
            expect(page.locator(".nav-motion")).to_have_attribute("aria-label", "Play motion")
            page.locator(".nav-motion").click()
            assert page.evaluate('getComputedStyle(document.body,"::before").animationPlayState') == "running"
            page.emulate_media(reduced_motion="reduce")
            expect(page.locator(".nav-motion")).to_be_disabled()
            assert page.evaluate('getComputedStyle(document.body,"::before").animationName') == "none"
            page.fill("#docs-query", "windows")
            expect(page.locator('#search-results a[href*="installation"]').first).to_be_visible()
            page.goto(base + "installation.html?os=windows")
            expect(page.locator("#install-os")).to_have_value("windows")
            page.select_option("#install-os", "macos")
            page.reload()
            expect(page.locator("#install-os")).to_have_value("macos")
            context.close()

            context = browser.new_context(java_script_enabled=False, viewport={"width": 320, "height": 850})
            page = context.new_page()
            page.goto(base)
            expect(page.locator("#main-nav")).to_be_visible()
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
            page.goto(base + "installation.html")
            assert page.locator(".platform-panel:visible").count() == 6
            context.close()
            browser.close()
        assert not errors, errors
        print("Passed: 168 page/theme/width checks; sticky/mobile/keyboard navigation; short-screen menu; reduced motion and pause; scroll reveals and pointer response; search; installation selector; production-only staging; nested 404; no-JavaScript content.")
    finally:
        server.shutdown()
        server.server_close()
        thread.join()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, default=Path(__file__).resolve().parents[1] / "dist/site")
    check(parser.parse_args().site.resolve())
