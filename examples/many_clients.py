import csv
from collections import Counter

FOLDER = "题-23f23d"
BRANDS = {"甲": "薇诺娜", "乙": "石头"}

hit, total = Counter(), Counter()
with open(f"{FOLDER}/answers.csv", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        if row["status"] == "answered":
            key = row["client"], row["engine"]
            total[key] += 1
            hit[key] += BRANDS[row["client"]] in row["text"]
for key in total:
    print(*key, f"{hit[key]}/{total[key]}")
