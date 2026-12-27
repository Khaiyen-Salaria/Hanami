"""Optional authoring tool. Requires Playwright and its Chromium installation."""
from pathlib import Path

from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parent.parent
with sync_playwright() as playwright:
    browser = playwright.chromium.launch()
    page = browser.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
    page.goto((root / "tools/social-preview.html").as_uri())
    page.evaluate("document.fonts.ready")
    page.screenshot(path=str(root / "assets/social-preview.png"))
    browser.close()
print("Created assets/social-preview.png (1200 × 630).")
