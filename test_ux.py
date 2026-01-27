import pytest
from playwright.sync_api import Page, expect
import os
import urllib.parse

def test_page_title(page: Page):
    # Determine the absolute path to index.html
    cwd = os.getcwd()
    file_path = f"file://{cwd}/index.html"

    page.goto(file_path)
    expect(page).to_have_title("Oralclin Odontologia Integrada - Implantes e Próteses")

def test_hero_cta_context(page: Page):
    cwd = os.getcwd()
    file_path = f"file://{cwd}/index.html"
    page.goto(file_path)

    # Locate the button
    cta = page.locator("section#hero a[data-context='Hero Banner']")
    expect(cta).to_be_visible()

    # Since we added target="_blank", we can wait for the popup
    with page.expect_popup() as popup_info:
        cta.click()

    popup = popup_info.value

    # Parse URL to check text param robustly
    parsed = urllib.parse.urlparse(popup.url)
    params = urllib.parse.parse_qs(parsed.query)
    text = params.get('text', [''])[0]

    assert "Olá, vim através do Hero Banner" in text

def test_accessibility_sections(page: Page):
    cwd = os.getcwd()
    file_path = f"file://{cwd}/index.html"
    page.goto(file_path)

    expect(page.locator("header")).to_be_visible()
    expect(page.locator("main")).to_be_visible()
    expect(page.locator("footer")).to_be_visible()
    expect(page.locator("h1")).to_contain_text("Recupere seu Sorriso")
