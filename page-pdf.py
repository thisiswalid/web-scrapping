from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)

    page = browser.new_page()

    page.goto("https://www.rabbil.com", wait_until="networkidle")

    page.pdf(path="pdf/page.pdf", format="A4", print_background=True)

    browser.close()