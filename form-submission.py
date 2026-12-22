from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://inventory.teamrabbil.com/userLogin", wait_until="networkidle")

    # page.locator("#email").fill("walid@gmail.com")
    # page.wait_for_timeout(2000)
    #
    # page.locator("#firstName").fill("walid")
    # page.wait_for_timeout(2000)
    #
    # page.locator("#lastName").fill("hossain")
    # page.wait_for_timeout(2000)
    #
    # page.locator("#mobile").fill("741749474")
    # page.locator("#password").fill("walid123")
    #
    # with page.expect_navigation(wait_until="networkidle"):
    #     page.get_by_text("Complete").click()
    #
    # print("success")





    page.locator("#email").fill("walid@gmail.com")
    page.wait_for_timeout(2000)

    page.locator("#password").fill("walid123")
    page.wait_for_timeout(2000)


    with page.expect_navigation(wait_until="networkidle"):
        page.get_by_text("next").click()
        page.wait_for_timeout(2000)


    browser.close()

