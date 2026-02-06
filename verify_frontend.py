from playwright.sync_api import sync_playwright
import os

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        # Ensure we use absolute path
        file_path = os.path.abspath("index.html")
        page.goto(f"file://{file_path}")

        # Scroll to testimonials
        page.locator("#testimonials").scroll_into_view_if_needed()

        # Take screenshot of the testimonials section
        page.locator("#testimonials").screenshot(path="testimonials_screenshot.png")

        browser.close()

if __name__ == "__main__":
    run()
