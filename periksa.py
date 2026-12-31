"""Recompute the page's PM2.5 averages without SQL and compare."""
import csv, json
from collections import defaultdict

groups = defaultdict(list)
with open("data/udara.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        for month in (0, int(r["waktu"][5:7])):
            groups[month, int(r["waktu"][11:13])].append(float(r["pm25"]))
page = json.loads(open("docs/data.js", encoding="utf-8").read()[len("const DATA = "):-2])["months"]
gap = max(abs(page[m]["pm"][h] - sum(v) / len(v)) for (m, h), v in groups.items())
assert len(groups) == 13 * 24 and gap <= 0.0501, f"page is off by {gap}"
print(f"312 averages match, largest rounding gap {gap:.3f}")

# The calendar reads single hours from docs/harian.js: unpack them and compare with the CSV.
from datetime import date, timedelta
ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_"
with open("data/udara.csv", encoding="utf-8") as f:
    csv_hours = {r["waktu"]: float(r["pm25"]) for r in csv.DictReader(f)}
packed = open("docs/harian.js", encoding="utf-8").read().split('"')[1]
page_hours = {}
for i in range(len(packed) // 2):
    a, b = packed[2 * i], packed[2 * i + 1]
    if a != ".":
        day = date(2017, 1, 1) + timedelta(days=i // 24)
        page_hours[f"{day}T{i % 24:02d}:00"] = (ALPHABET.index(a) * 64 + ALPHABET.index(b)) / 10
assert page_hours.keys() == csv_hours.keys(), "hours differ"
assert all(abs(page_hours[k] - v) <= 0.0501 for k, v in csv_hours.items()), "a value differs"
print(f"{len(page_hours)} single hours match")
