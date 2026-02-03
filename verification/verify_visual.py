import os
from playwright.sync_api import sync_playwright

def verify_stars_visual():
    print("Starting Visual Verification...")
    file_path = os.path.abspath("index.html")
    url = f"file://{file_path}"

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url)

        # Scroll to testimonials
        testimonials = page.locator("#testimonials")
        testimonials.scroll_into_view_if_needed()

        # Take screenshot of the testimonials section
        screenshot_path = "verification/testimonials.png"
        testimonials.screenshot(path=screenshot_path)
        print(f"Screenshot saved to {screenshot_path}")
        browser.close()

if __name__ == "__main__":
    verify_stars_visual()
