import os
import pytest
from playwright.sync_api import sync_playwright

def test_whatsapp_tracking_context():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Get absolute path to index.html
        cwd = os.getcwd()
        file_path = f"file://{cwd}/index.html"
        print(f"Loading: {file_path}")

        page.goto(file_path)

        # Wait for JS to execute
        page.wait_for_load_state("domcontentloaded")

        # Give a small buffer for script execution just in case
        page.wait_for_timeout(500)

        # Check Hero Button
        hero_link = page.locator('a[data-context="hero"]').first
        expect_href_contains(hero_link, "Origem: Seção Principal")

        # Check Footer Button
        footer_link = page.locator('a[data-context="footer"]').first
        expect_href_contains(footer_link, "Origem: Rodapé")

        # Check Floating FAB
        fab_link = page.locator('a[data-context="floating-fab"]').first
        expect_href_contains(fab_link, "Origem: Botão Flutuante")

        browser.close()

def expect_href_contains(locator, text):
    href = locator.get_attribute("href")
    # URL decode mostly for the space or brackets if encoded
    from urllib.parse import unquote_plus
    href_decoded = unquote_plus(href)

    print(f"Checking href: {href_decoded}")
    assert text in href_decoded, f"Expected '{text}' in href but got '{href_decoded}'"

if __name__ == "__main__":
    test_whatsapp_tracking_context()
