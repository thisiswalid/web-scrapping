from asyncio import wait_for

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://inventory.teamrabbil.com", wait_until="networkidle")
    print("page loaded")

    #text selector

    # element = page.get_by_text("LOGIN")
    # print("found:", element.count())
    # element.click()
    # print("clicked")
    # page.wait_for_load_state("networkidle")
    # print("current page url", page.url)

    #ID Selector
    # elementor = page.locator("#saleBtn")
    # elementor.click()
    # page.wait_for_load_state("networkidle")
    # print("page url", page.url)


    # Class selector

    # element = page.locator(".btn").nth(1)
    # text = element.inner_text()
    # print(text)
    # element.click()


    # Tag Selector

    # element = page.locator("h2").nth(0)
    # text = element.inner_text()
    # print(text)


    # How to read inner html
    # form = page.locator("form").first
    # html = form.evaluate("el => el.outerHTML")
    # print(html)


    # Attribute Selector

    name = page.locator("input[placeholder='Name']")
    name.fill("walid hossain")
    page.wait_for_timeout(5000)

    browser.close()