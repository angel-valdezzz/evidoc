"""Smoke-test the built EviDoc manual with Chromium (requires Playwright)."""

from pathlib import Path
from tempfile import gettempdir

from playwright.sync_api import sync_playwright

SITE = Path(__file__).resolve().parents[1] / "evidoc/resources/docs/site"
SHOTS = Path(gettempdir()) / "manual-review"
SHOTS.mkdir(exist_ok=True)


def main() -> None:
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 1000})
        remote_requests: list[str] = []
        page.on("request", lambda request: remote_requests.append(request.url)
                if request.url.startswith(("http://", "https://")) else None)
        page.goto((SITE / "index.html").as_uri())
        first_card = page.locator(".evidoc-nav > ul > li").first
        assert first_card.is_visible(), "Home navigation card missing"
        box = first_card.bounding_box()
        assert box
        page.screenshot(path=str(SHOTS / "01-home.png"), full_page=True)
        page.mouse.click(box["x"] + box["width"] - 20, box["y"] + box["height"] - 16)
        page.wait_for_url("**/primeros-pasos/instalacion.html")
        assert page.locator(".tabbed-labels label").count() >= 2
        page.locator(".tabbed-labels label").nth(1).click()
        assert page.get_by_text("python -m pip install", exact=False).first.is_visible()
        assert page.locator(".highlight .hll").count() > 0, "Highlight missing"
        page.screenshot(path=str(SHOTS / "02-install.png"), full_page=True)

        page.goto((SITE / "primeros-pasos/configuracion-basica.html").as_uri())
        assert page.locator(".md-typeset table").count() >= 2
        page.screenshot(path=str(SHOTS / "03-config.png"), full_page=True)

        page.goto((SITE / "guias/robot-framework.html").as_uri())
        page.locator(".md-content a[href='../robot-library.html']").first.click()
        page.wait_for_url("**/robot-library.html")
        page.get_by_text("Capture Page Evidence", exact=True).first.wait_for()

        page.goto((SITE / "guias/reportes-y-salidas.html").as_uri())
        image = page.locator("img[src*='preview-reporte']")
        image.scroll_into_view_if_needed()
        assert image.evaluate("(img) => img.complete && img.naturalWidth > 0")
        page.screenshot(path=str(SHOTS / "04-reports.png"), full_page=True)
        page.set_viewport_size({"width": 390, "height": 844})
        page.goto((SITE / "index.html").as_uri())
        assert page.locator(".evidoc-nav > ul > li").first.is_visible()
        assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1")
        page.screenshot(path=str(SHOTS / "05-mobile.png"), full_page=True)
        assert not remote_requests, f"Manual requested remote resources: {remote_requests}"
        browser.close()
    print("Manual smoke checks passed: cards, tabs, highlights, tables, Libdoc, preview, mobile, offline.")


if __name__ == "__main__":
    main()
