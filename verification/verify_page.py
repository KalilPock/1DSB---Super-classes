from playwright.sync_api import sync_playwright, expect
import urllib.parse
import os

def verify_tracking(page):
    # Load the page
    cwd = os.getcwd()
    file_url = f"file://{cwd}/index.html"
    print(f"Loading {file_url}")
    page.goto(file_url)

    # Wait for the Tailwind CDN to load/process (give it a moment)
    page.wait_for_timeout(2000)

    # 1. Verify Visuals: Check if the Hero CTA has the correct background color (Green-600 is approx rgb(22, 163, 74))
    # We find the link with text "AGENDAR MINHA AVALIAÇÃO" in the hero section.
    # The hero section has id="top".
    hero_cta = page.locator("#top a.btn-primary").first
    expect(hero_cta).to_be_visible()

    # Get computed style
    bg_color = hero_cta.evaluate("element => getComputedStyle(element).backgroundColor")
    print(f"Hero CTA Background Color: {bg_color}")

    # Check if it's green-ish. rgb(22, 163, 74) is #16a34a (green-600).
    # Allow some variance or just check it's not transparent/white.
    if bg_color == 'rgba(0, 0, 0, 0)' or bg_color == 'rgb(255, 255, 255)':
        print("WARNING: Button background seems transparent or white. Styles might not be applied.")

    # 2. Verify Tracking Logic
    # The tracking script runs on DOMContentLoaded.
    # It updates the href of links with data-context.
    # We check the 'href' attribute.

    target_href = hero_cta.get_attribute("href")
    print(f"Modified HREF: {target_href}")

    # Parse the URL
    parsed = urllib.parse.urlparse(target_href)
    params = urllib.parse.parse_qs(parsed.query)

    # Expected tracking text
    # The original text was "Oi Luca! Vim do Google..."
    # The context is "Hero Top"
    # So we expect "... - Vim de: Hero Top"

    text_param = params.get('text', [''])[0]
    print(f"Text Parameter: {text_param}")

    expected_substring = " - Vim de: Hero Top"
    if expected_substring in text_param:
        print("SUCCESS: Tracking context found in URL.")
    else:
        print(f"FAILURE: Tracking context '{expected_substring}' NOT found in '{text_param}'")
        raise AssertionError("Tracking context missing")

    # 3. Take Screenshot
    page.screenshot(path="verification/screenshot_fixed.png", full_page=True)
    print("Screenshot saved to verification/screenshot_fixed.png")

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        try:
            verify_tracking(page)
        finally:
            browser.close()
