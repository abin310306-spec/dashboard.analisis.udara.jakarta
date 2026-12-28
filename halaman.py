"""Summarise the database into site/data.js, the only data the page loads."""
import json
from kueri import database

db = database()
WINDOW = range(5, 22)  # hours most people can go outside


def summary(month):
    where = "1=1" if month == 0 else f"u.bulan = {int(month)}"
    rows = db.execute(f"""
        SELECT u.jam, AVG(u.pm25), AVG(c.terasa_c), 100.0 * AVG(c.hujan_mm >= 0.5)
        FROM udara u LEFT JOIN cuaca c ON c.waktu = u.waktu WHERE {where} GROUP BY u.jam ORDER BY u.jam""").fetchall()
    best = min(WINDOW, key=lambda h: rows[h][1])
    # Same-day comparison: on how many days was the best hour cleaner than hour h?
    wins = dict(db.execute(f"""
        SELECT u.jam, 100.0 * AVG(b.pm25 < u.pm25) FROM udara u
        JOIN udara b ON b.tanggal = u.tanggal AND b.jam = {best} WHERE {where} GROUP BY u.jam"""))
    return {"best": best, "pm": [round(r[1], 1) for r in rows], "heat": [round(r[2]) for r in rows],
            "rain": [round(r[3]) for r in rows], "wins": [round(wins[h]) for h in range(24)]}


data = {"months": [summary(m) for m in range(13)],
        "hours": db.execute("SELECT COUNT(*) FROM udara").fetchone()[0]}
with open("site/data.js", "w", encoding="utf-8") as f:
    f.write("const DATA = " + json.dumps(data, separators=(",", ":")) + ";\n")
print("site/data.js", data["hours"], "hours")
