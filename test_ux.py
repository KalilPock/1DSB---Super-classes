import pytest
from playwright.sync_api import Page, expect
import os
import re

def test_whatsapp_links_have_context(page: Page):
    # Get absolute path to index.html
    file_path = os.path.abspath("index.html")
    page.goto(f"file://{file_path}")

    # Define test cases: selector -> expected context in text
    test_cases = [
        ('a[data-context="header"]', "header"),
        ('a[data-context="hero"]', "hero"),
        ('a[data-context="specialties-implants"]', "specialties-implants"),
        ('a[data-context="footer"]', "footer"),
    ]

    for selector, context in test_cases:
        locator = page.locator(selector)
        expect(locator).to_be_visible()

        # We expect the href to contain the encoded context string
        # URLSearchParams usually encodes spaces as '+'.
        # The script appends: " (Origem: context)"
        # So we look for "(Origem: context)" encoded.

        # We use a regex that matches the context appearing at the end of the text param
        # URLSearchParams encodes '(', ')', and ':' as well.
        # '(' -> %28, ')' -> %29, ':' -> %3A, ' ' -> +

        # We construct a regex that handles potential encoding variations just in case
        # But based on the failure log, it is fully encoded.
        # Actual: ...%28Origem%3A+header%29

        escaped_context = re.escape(context)
        # Matches encoded version
        pattern_str = rf"%28Origem%3A(\+|%20){escaped_context}%29"

        pattern = re.compile(pattern_str)

        expect(locator).to_have_attribute("href", pattern)
