from playwright.sync_api import sync_playwright
import random
import time

def human_type(element, text):
    element.click()
    for char in text:
        element.press_sequentially(char, delay=random.randint(30, 150))
    time.sleep(random.uniform(0.3, 0.8))

def human_think(min=0.3, max=1.30):
    time.sleep(random.uniform(min, max))

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://inventory.teamrabbil.com/userRegistration", wait_until="networkidle")

    human_type(page.locator("#email"), "walid@example.com")
    human_type(page.locator("#firstName"), "Walid")
    human_think(0.5,1)
    human_type(page.locator("#lastName"), "Hossain")
    human_think(0.5,0.9)
    human_type(page.locator("#mobile"), "01711000101")
    human_think(0.9, 1.2)
    human_type(page.locator("#password"), "test1234")

    time.sleep(random.uniform(0.5, 1.5))
    page.get_by_role("button", name="Complete").click()

    page.wait_for_timeout(2000)
    print(page.url)
    browser.close()