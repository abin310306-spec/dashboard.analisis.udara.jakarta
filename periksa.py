"""Recompute the page's PM2.5 averages without SQL and compare."""
import csv, json
from collections import defaultdict

groups = defaultdict(list)
with open("data/udara.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        for month in (0, int(r["waktu"][5:7])):
            groups[month, int(r["waktu"][11:13])].append(float(r["pm25"]))
page = json.loads(open("site/data.js", encoding="utf-8").read()[len("const DATA = "):-2])["months"]
gap = max(abs(page[m]["pm"][h] - sum(v) / len(v)) for (m, h), v in groups.items())
assert len(groups) == 13 * 24 and gap <= 0.0501, f"page is off by {gap}"
print(f"312 averages match, largest rounding gap {gap:.3f}")
