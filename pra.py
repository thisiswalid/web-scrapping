import csv
with open("customers.csv", newline="", encoding="utf-8") as f:
    render = csv.DictReader(f)
    for row in render:
        print(row["customerName"])