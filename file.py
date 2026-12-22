import random
import time
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://inventory.teamrabbil.com/public/UploadPage", wait_until="networkidle")
    time.sleep(random.uniform(1, 2))
    #
    # page.locator("input[type='file']").set_input_files("img/view.png")
    # time.sleep(random.uniform(1, 2))
    #
    # page.locator("button[type='submit']").click()
    # page.wait_for_load_state("networkidle")



    images = sorted(Path("img").glob("*.png"))

    for img in images:
        page.locator("input[type='file']").set_input_files(str(img))
        page.get_by_role("button", name="Upload").click()
        page.wait_for_load_state("networkidle")
        try:
            page.wait_for_selector(".alert-success", timeout=5000)
            print(f"{img.name} is uploaded")
        except Exception:
            print(f"{img.name} upload failed")


    print("uploaded:", page.url)
    browser.close()