from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("https://inventory.teamrabbil.com/public/DownloadPage")

    page_count = page.locator("a.btn.btn-success.btn-sm")

    total = page_count.count()
    print(total)
