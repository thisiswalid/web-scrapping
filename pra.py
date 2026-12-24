import csv
import random

import requests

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

url = "https://rabbil.com/api/v1/courses"
headers = {"User-Agent": random.choice(USER_AGENTS)}

response = requests.get(url, headers=headers)
print("Status:", response.status_code)

data = response.json()
courses = data["data"]

rows = []
for course in courses:
    row = {
        "title": course["title"],
        "category": course["category"],
        "level": course["level"],
        "price": course["price"],
        "regular_price": course["regularPrice"],
        "rating": course["rating"],
        "lessons": course["totalLessons"],
        "students": course["enrollmentCount"],
    }
    rows.append(row)
    print(row["title"], "-", row["price"], "টাকা, rating:", row["rating"], "students:", row["students"])

with open("courses.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print("Total:", len(rows), "courses saved to courses.csv")