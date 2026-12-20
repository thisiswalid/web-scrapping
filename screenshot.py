from playwright.sync_api import sync_playwright
with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://www.rabbil.com", wait_until="networkidle")


    #screen shot
    page.screenshot(path="img/screenshot.png", full_page=False)

    browser.close()


