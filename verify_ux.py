import sys
import re
from html.parser import HTMLParser
import urllib.parse

class UXVerifier(HTMLParser):
    def __init__(self):
        super().__init__()
        self.whatsapp_buttons_with_context = 0
        self.images_without_alt = []
        self.buttons_without_label = []
        self.has_tracking_script = False
        self.in_script = False
        self.script_content = ""

    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)

        # Check WhatsApp buttons
        if tag == 'a' and 'whatsapp-cta' in attrs_dict.get('class', ''):
            if 'data-context' in attrs_dict:
                self.whatsapp_buttons_with_context += 1
                # Verify href
                href = attrs_dict.get('href', '')
                if 'wa.me' not in href:
                     print(f"Warning: WhatsApp button missing wa.me link: {attrs_dict}")

        # Check Images
        if tag == 'img':
            if 'alt' not in attrs_dict or not attrs_dict['alt'].strip():
                src = attrs_dict.get('src', 'unknown')
                self.images_without_alt.append(src)

        # Check Script
        if tag == 'script':
            self.in_script = True

    def handle_endtag(self, tag):
        if tag == 'script':
            self.in_script = False
            if 'data-context' in self.script_content and 'URLSearchParams' in self.script_content:
                self.has_tracking_script = True
            self.script_content = ""

    def handle_data(self, data):
        if self.in_script:
            self.script_content += data

def verify():
    try:
        with open('index.html', 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        print("Error: index.html not found.")
        sys.exit(1)

    verifier = UXVerifier()
    verifier.feed(content)

    errors = 0

    print("--- UX Verification Report ---")

    # 1. Check Tracking Logic
    if verifier.whatsapp_buttons_with_context > 0:
        print(f"✅ Found {verifier.whatsapp_buttons_with_context} WhatsApp CTAs with tracking context.")
    else:
        print("❌ No WhatsApp CTAs with data-context found.")
        errors += 1

    # 2. Check Script
    if 'data-context' in content and 'URLSearchParams' in content:
         # Simple string check as fallback/confirmation
         print(f"✅ Tracking script logic detected.")
    else:
        print("❌ Tracking script logic missing.")
        errors += 1

    # 3. Accessibility - Alt Text
    if not verifier.images_without_alt:
        print("✅ All images have alt text.")
    else:
        print(f"❌ Found {len(verifier.images_without_alt)} images without alt text:")
        for img in verifier.images_without_alt:
            print(f"   - {img}")
        errors += 1

    # 4. Check for smooth scroll
    if 'scroll-smooth' in content:
        print("✅ Smooth scrolling enabled.")
    else:
        print("❌ Smooth scrolling not enabled.")
        errors += 1

    if errors == 0:
        print("\n🎉 All UX/Tracking checks passed!")
        sys.exit(0)
    else:
        print(f"\n⚠️ Found {errors} issues.")
        sys.exit(1)

if __name__ == "__main__":
    verify()
