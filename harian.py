"""Pack every measured hour into docs/harian.js: two characters per hour, value x 10, '..' when missing."""
import csv
from datetime import date
ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_"
start, n = date(2017, 1, 1), (date(2022, 1, 1) - date(2017, 1, 1)).days * 24
cells = [".."] * n
with open("data/udara.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        i = (date.fromisoformat(r["waktu"][:10]) - start).days * 24 + int(r["waktu"][11:13])
        if i < n:
            v = round(float(r["pm25"]) * 10); cells[i] = ALPHABET[v // 64] + ALPHABET[v % 64]
        else: print("outside 2017-2021:", r)
with open("docs/harian.js", "w", encoding="utf-8", newline="\n") as f:
    f.write('const HARIAN = "' + "".join(cells) + '";\n')
print(sum(x != ".." for x in cells), "hours")
