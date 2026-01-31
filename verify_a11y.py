from playwright.sync_api import sync_playwright
import os

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Load local index.html
        cwd = os.getcwd()
        page.goto(f"file://{cwd}/index.html")

        # Verify Iframe Title
        iframe = page.locator('iframe[title="Mapa de localização da Oralclin"]')
        if iframe.count() > 0:
            print("✅ SUCCESS: Iframe has correct title.")
        else:
            print("❌ FAILURE: Iframe missing title or incorrect title.")
            exit(1)

        # Verify Star Ratings
        stars_container = page.locator('div[role="img"][aria-label="Avaliação: 5 de 5 estrelas"]')
        count = stars_container.count()
        print(f"Found {count} accessible star ratings.")

        if count == 3:
             print("✅ SUCCESS: All 3 star ratings have correct ARIA attributes.")
        else:
             print(f"❌ FAILURE: Expected 3 star ratings, found {count}.")
             exit(1)

        # Verify Stars are hidden
        hidden_stars = stars_container.locator('span[aria-hidden="true"]')
        if hidden_stars.count() == 3:
            print("✅ SUCCESS: All star texts are hidden from screen readers.")
        else:
             print("❌ FAILURE: Stars are not properly hidden.")
             exit(1)

        browser.close()

if __name__ == "__main__":
    run()
