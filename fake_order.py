import csv
import time
import random

from playwright.sync_api import sync_playwright

csv_path = "creds.csv"
target = "https://inventory.teamrabbil.com/userRegistration"

USER_AGENTS = [
    # Windows Chrome
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
    # Windows Edge
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36 Edg/142.0.0.0",
    # Windows Firefox
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:133.0) Gecko/20100101 Firefox/133.0",
    # Mac Chrome
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
    # Mac Safari
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.2 Safari/605.1.15",
    # Linux Chrome
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
    # Linux Firefox
    "Mozilla/5.0 (X11; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
]


# Read CSV File
def read_csv(csv_path):
    rows = []
    with open(csv_path, newline="", encoding="utf-8") as csvfile:
        reader = csv.reader(csvfile)
        next(reader)  # header বাদ

        for row in reader:
            rows.append({
                "email": row[0].strip(),
                "firstname": row[1].strip(),
                "lastname": row[2].strip(),
                "mobile": row[3].strip(),
                "password": row[4].strip()
            })
    return rows


def human_think(min_time=0.3, max_time=1.5):
    time.sleep(random.uniform(min_time, max_time))


def human_type(element, text):
    element.click()
    for char in text:
        element.press_sequentially(char, delay=random.randint(30, 150))
    human_think(0.3, 0.8)


rows = read_csv(csv_path)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context(user_agent=random.choice(USER_AGENTS))
    page = context.new_page()

    for i, r in enumerate(rows, 1):
        page = context.new_page()
        try:
            page.goto(target, wait_until="domcontentloaded")
            human_think()

            human_type(page.locator("#email"), r["email"])
            human_type(page.locator("#firstName"), r["firstname"])
            human_type(page.locator("#lastName"), r["lastname"])
            human_type(page.locator("#mobile"), r["mobile"])
            human_type(page.locator("#password"), r["password"])

            human_think()
            page.get_by_role("button", name="Complete").click()
            page.wait_for_timeout(2000)
            print(i, r["email"], "done")
        except Exception as e:
            print(i, r["email"], "failed:", e)
        finally:
            page.close()

    browser.close()
    print("All done")