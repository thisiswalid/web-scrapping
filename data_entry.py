from playwright.sync_api import sync_playwright
import csv
import time
import random
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://inventory.teamrabbil.com/userLogin", wait_until="networkidle")
    page.wait_for_timeout(2000)

    page.locator("#email").fill("walid@gmail.com")
    page.wait_for_timeout(2000)

    page.locator("#password").fill("walid123")
    page.wait_for_timeout(2000)


    with page.expect_navigation(wait_until="networkidle"):
        page.get_by_text("next").click()
        page.wait_for_timeout(2000)

    print("log in successful")

    page.goto("https://inventory.teamrabbil.com/customerPage",wait_until="networkidle")
    time.sleep(random.uniform(0.5, 1.5))

    with open("customers.csv", newline="", encoding="utf-8") as f:
        render = csv.DictReader(f)
        for row in render:
            page.get_by_role("button", name="Create").click()
            time.sleep(random.uniform(1, 2))

            page.locator("#customerName").fill(row["customerName"])
            page.locator("#customerEmail").fill(row["customerEmail"])
            page.locator("#customerMobile").fill(row["customerMobile"])
            page.get_by_role("button", name="Save").click()
            page.wait_for_selector("#create-model", state="hidden")
            print("created:", row["customerName"])

            time.sleep(random.uniform(1, 2))

    browser.close()
