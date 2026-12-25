import json
import os
import random

import requests
from dotenv import load_dotenv
SITE_NAME = "rabbil.com"
load_dotenv()

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36 Edg/142.0.0.0",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:133.0) Gecko/20100101 Firefox/133.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.2 Safari/605.1.15",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0",
]


def send_telegram(message):
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    requests.post(url, data={"chat_id": chat_id, "text": message}, timeout=20)


url = "https://rabbil.com/api/v1/courses"
headers = {"User-Agent": random.choice(USER_AGENTS)}

response = requests.get(url, headers=headers, timeout=20)
print("Status:", response.status_code)

data = response.json()
courses = data["data"]

new_prices = {}
for course in courses:
    new_prices[str(course["id"])] = {
        "title": course["title"],
        "price": course["price"],
    }

if not os.path.exists("old_prices.json"):
    with open("old_prices.json", "w", encoding="utf-8") as f:
        json.dump(new_prices, f, ensure_ascii=False, indent=2)
    print("Today's prices saved to old_prices.json.")
    print("Run again later to see price changes.")
else:
    with open("old_prices.json", encoding="utf-8") as f:
        old_prices = json.load(f)

    changed = 0
    for course_id, new in new_prices.items():
        old = old_prices.get(course_id)
        if old is None:
            print("New course:", new["title"], "-", new["price"], "BDT")
            changed += 1
        elif old["price"] != new["price"]:
            print("Price changed:", new["title"])
            print("  Old price:", old["price"], "BDT")
            print("  New price:", new["price"], "BDT")

            send_telegram(
                f"Price changed on {SITE_NAME}\n"
                f"Course: {new['title']}\n"
                f"Old price: {old['price']} BDT\n"
                f"New price: {new['price']} BDT"
            )
            changed += 1

    if changed == 0:
        print("No price changes found.")

    with open("old_prices.json", "w", encoding="utf-8") as f:
        json.dump(new_prices, f, ensure_ascii=False, indent=2)