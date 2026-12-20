from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    #page browser
    page.goto("https://www.google.com")
    page.wait_for_timeout(5000)

    #new site browser
    page.goto("https://www.github.com")
    page.wait_for_timeout(5000)

    #another new site
    page.goto("https://www.rabbil.com")
    page.wait_for_timeout(5000)

    page.reload()
    page.wait_for_timeout(5000)

    browser.close()
