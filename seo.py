from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    print("procecing...")
    page.goto("https://www.rabbil.com")

    title = page.locator("title").first.inner_text()
    print(title)
    print("title done")

    description = page.locator("meta[name='description']").get_attribute("content")
    print(description)
    print("description done")

    browser.close()