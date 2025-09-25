import re
from playwright.sync_api import sync_playwright, expect

def test_page_title():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()

        page.goto("https://playwright.dev/")

        expect(page).to_have_title(re.compile("Playwright"))

        browser.close()
