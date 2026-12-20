from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    # set view port
    page.set_viewport_size({"width": 414, "height": 896})
    page.goto("https://www.rabbil.com", wait_until="networkidle")
    page.screenshot(path="img/view.png")
    browser.close()

