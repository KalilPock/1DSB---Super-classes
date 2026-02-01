import re
import sys

def verify_ux():
    try:
        with open('index.html', 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        print("❌ index.html not found!")
        sys.exit(1)

    errors = []

    # Check for data-context on WhatsApp links
    # Heuristic: Find href="https://wa.me/..." and check if it has data-context
    wa_links = re.findall(r'<a[^>]+href=["\']https://wa\.me/[^"\']+["\'][^>]*>', content)

    print(f"ℹ️ Found {len(wa_links)} WhatsApp links.")

    if len(wa_links) == 0:
        errors.append("❌ No WhatsApp links found!")

    for i, link in enumerate(wa_links):
        if 'data-context="' not in link:
            errors.append(f"❌ WhatsApp link #{i+1} missing data-context attribute: {link[:50]}...")

    # Check for focus-visible classes definition
    if '.btn-focus' not in content:
         errors.append("❌ CSS class .btn-focus definition not found.")

    # Check usage count
    focus_usage = content.count('btn-focus')
    if focus_usage < 5:
        errors.append(f"❌ .btn-focus class used only {focus_usage} times. Expected usage on interactive elements.")

    if errors:
        for e in errors:
            print(e)
        sys.exit(1)
    else:
        print("✅ UX Verification Passed!")
        sys.exit(0)

if __name__ == "__main__":
    verify_ux()
