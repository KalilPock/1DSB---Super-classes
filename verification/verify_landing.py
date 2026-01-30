import os
from playwright.sync_api import sync_playwright

def verify_landing():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1280, "height": 800})

        cwd = os.getcwd()
        file_path = f"file://{cwd}/index.html"
        print(f"Loading: {file_path}")

        page.goto(file_path)
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(1000) # Wait for remote images

        # Screenshot Hero
        page.screenshot(path="verification/landing_hero.png")

        # Scroll to footer and screenshot
        page.locator('footer').scroll_into_view_if_needed()
        page.wait_for_timeout(500)
        page.screenshot(path="verification/landing_footer.png")

        print("Screenshots saved.")

        browser.close()

if __name__ == "__main__":
    verify_landing()
