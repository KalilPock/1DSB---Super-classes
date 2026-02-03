import os
import sys
import urllib.parse
from playwright.sync_api import sync_playwright

def verify_ux():
    print("Starting UX Verification...")

    file_path = os.path.abspath("index.html")
    if not os.path.exists(file_path):
        print(f"Error: {file_path} not found.")
        sys.exit(1)

    url = f"file://{file_path}"

    try:
        with sync_playwright() as p:
            # Use chromium
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            page.goto(url)

            # 1. Verify Title
            title = page.title()
            print(f"Page Title: {title}")
            assert "Oralclin" in title, "Title should contain Oralclin"

            # 2. Verify Tracking Logic
            print("Verifying Tracking Logic...")
            # Check Hero CTA
            hero_cta = page.locator('a[data-context="hero-cta"]').first
            if not hero_cta.is_visible():
                 print("Error: Hero CTA not found")
                 sys.exit(1)

            href = hero_cta.get_attribute("href")
            print(f"Hero CTA Href: {href}")

            # Decode the URL to check the message
            parsed = urllib.parse.urlparse(href)
            query = urllib.parse.parse_qs(parsed.query)
            text = query.get('text', [''])[0]

            print(f"WhatsApp Message: {text}")

            # Check if the context was replaced correctly
            if "Origem: Hero Cta" in text:
                print("✅ Tracking Logic Verified: Context 'Hero Cta' found in message.")
            else:
                print(f"❌ Tracking Logic Failed: Expected 'Origem: Hero Cta', got '{text}'")
                sys.exit(1)

            # 3. Verify Accessibility (Basic)
            print("Verifying Accessibility...")

            # Check Alt text on images
            images = page.locator("img").all()
            for i, img in enumerate(images):
                alt = img.get_attribute("alt")
                if not alt:
                    print(f"❌ Image {i} missing alt text.")
                    sys.exit(1)
            print(f"✅ All {len(images)} images have alt text.")

            # Check ARIA labels on buttons with no text
            # (Simplified check: just look for the specific ones we know)
            fab = page.locator('a[data-context="floating-button"]')
            aria_label = fab.get_attribute("aria-label")
            if aria_label == "Fale conosco no WhatsApp":
                print("✅ FAB has correct ARIA label.")
            else:
                 print(f"❌ FAB missing or incorrect ARIA label: {aria_label}")
                 sys.exit(1)

            # Check Star Ratings Accessibility
            # Look for elements with role="img" and aria-label containing "estrelas"
            star_containers = page.locator('div[role="img"][aria-label*="estrelas"]')
            count = star_containers.count()
            if count >= 3:
                print(f"✅ Found {count} accessible star ratings.")
                # Verify inner content is hidden
                for i in range(count):
                     hidden_content = star_containers.nth(i).locator('[aria-hidden="true"]')
                     if hidden_content.count() == 0:
                         print(f"❌ Star rating {i} does not have aria-hidden content.")
                         sys.exit(1)
                print("✅ All accessible star ratings have aria-hidden content.")
            else:
                 print(f"❌ Found {count} accessible star ratings, expected at least 3.")
                 sys.exit(1)

            browser.close()
            print("🎉 UX Verification Passed!")

    except Exception as e:
        print(f"❌ Verification Failed with error: {e}")
        # Check if it is a browser missing error
        if "Executable doesn't exist" in str(e):
             print("Try running: playwright install chromium")
        sys.exit(1)

if __name__ == "__main__":
    verify_ux()
