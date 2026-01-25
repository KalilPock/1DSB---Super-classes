import pytest
from playwright.sync_api import sync_playwright
import os

def test_landing_page_ux():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Load local index.html
        cwd = os.getcwd()
        page.goto(f"file://{cwd}/index.html")

        # 1. Verify Title
        assert "Oralclin" in page.title()

        # 2. Verify Data Context
        hero_btn = page.locator('a[data-context="hero"]')
        assert hero_btn.count() == 1

        floating_btn = page.locator('a[data-context="floating"]')
        assert floating_btn.count() == 1

        # 3. Verify Accessibility (Focus Styles)
        class_attr = hero_btn.get_attribute("class")
        assert "focus-visible:ring-2" in class_attr
        assert "focus-visible:ring-offset-2" in class_attr

        # 4. Verify Aria Label
        aria_label = floating_btn.get_attribute("aria-label")
        assert aria_label == "Falar no WhatsApp"

        # 5. Verify Script Logic (Lead Tracking)
        # Inject a script to prevent navigation so we can check the href change
        page.evaluate("""
            const buttons = document.querySelectorAll('a[data-context]');
            buttons.forEach(b => {
                b.addEventListener('click', (e) => {
                    e.preventDefault();
                    // The original script listener should run before or after?
                    // DOM order matters. The script is at the end of body.
                    // If we add this listener now, it will be added *after* the original one (if it ran on DOMContentLoaded).
                    // So both run. The original changes href. This one prevents nav.
                });
            });
        """)

        # Get initial href
        initial_href = hero_btn.get_attribute("href")
        print(f"Initial href: {initial_href}")

        # Click
        hero_btn.click()

        # Get new href
        new_href = hero_btn.get_attribute("href")
        print(f"New href: {new_href}")

        # Verify it changed and contains context
        # Note: The JS uses encodeURIComponent, so spaces become %20 and : becomes %3A usually
        # But wait, browser might decode it when reading attribute?
        # Let's check for encoded version or partial match
        assert new_href != initial_href
        assert "hero" in new_href
        assert "Vim" in new_href

        browser.close()

if __name__ == "__main__":
    test_landing_page_ux()
