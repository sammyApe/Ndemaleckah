"""Run with Playwright and Chromium after building the production directory."""
from pathlib import Path
from playwright.sync_api import sync_playwright

dist = Path(__file__).resolve().parents[1] / "dist"
with sync_playwright() as playwright:
    browser = playwright.chromium.launch()
    page = browser.new_page()
    for width in (320, 390, 768, 1024, 1280, 1440):
        page.set_viewport_size({"width": width, "height": 850})
        for file in sorted(dist.glob("*.html")):
            page.goto(file.as_uri())
            page.evaluate("document.fonts.ready.then(() => true)")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (width, file)
            menu = page.locator(".menu-btn")
            if width < 1024:
                menu.click()
                assert menu.get_attribute("aria-expanded") == "true"
            assert page.locator("#nav").is_visible()
            assert page.locator("#nav").evaluate("el => el.scrollWidth <= el.clientWidth + 1"), (width, file)
            if width < 1024:
                page.keyboard.press("Escape")
                assert not page.locator("#nav").is_visible()
            for image in page.locator("img").all():
                image.scroll_into_view_if_needed()
                image.evaluate("img => img.decode()")
            assert not page.locator(f'main a[href="{file.name}"]').count(), file
        print(f"Passed at {width}px")
    browser.close()
