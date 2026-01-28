from playwright.sync_api import sync_playwright
import os
import urllib.parse

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Load local index.html
        cwd = os.getcwd()
        page.goto(f"file://{cwd}/index.html")

        # Verify Context-Aware Link in Hero
        hero_btn = page.locator("a[data-context='Hero']")
        href = hero_btn.get_attribute("href")
        print(f"Hero Button HREF: {href}")

        # Decode the URL
        decoded_href = urllib.parse.unquote_plus(href)
        print(f"Decoded HREF: {decoded_href}")

        if "(Vim de: Hero)" in decoded_href:
            print("✅ SUCCESS: Hero button has context.")
        else:
            print("❌ FAILURE: Hero button missing context.")
            exit(1)

        # Verify Context-Aware Link in Specialties
        spec_btn = page.locator("a[data-context='Specialties']")
        spec_btn.scroll_into_view_if_needed()
        href_spec = spec_btn.get_attribute("href")
        decoded_href_spec = urllib.parse.unquote_plus(href_spec)
        print(f"Specialties Button HREF (Decoded): {decoded_href_spec}")

        if "(Vim de: Specialties)" in decoded_href_spec:
             print("✅ SUCCESS: Specialties button has context.")
        else:
            print("❌ FAILURE: Specialties button missing context.")
            exit(1)

        # Verify Context-Aware Link in FloatingWidget
        fab_btn = page.locator("a[data-context='FloatingWidget']")
        href_fab = fab_btn.get_attribute("href")
        decoded_href_fab = urllib.parse.unquote_plus(href_fab)
        print(f"FAB HREF (Decoded): {decoded_href_fab}")

        if "(Vim de: FloatingWidget)" in decoded_href_fab:
             print("✅ SUCCESS: FAB has context.")
        else:
            print("❌ FAILURE: FAB missing context.")
            exit(1)

        # Take screenshot
        page.screenshot(path="verification_screenshot.png", full_page=True)
        print("📸 Screenshot saved to verification_screenshot.png")

        browser.close()

if __name__ == "__main__":
    run()
