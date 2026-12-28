"""Build udara.db from the CSV files and run a query.

    python kueri.py sql/01_jam.sql
    python kueri.py sql/*.sql
"""
import csv, glob, sqlite3, sys


def database(path=":memory:"):
    db = sqlite3.connect(path)
    db.executescript("""
        DROP TABLE IF EXISTS udara; DROP TABLE IF EXISTS cuaca;
        CREATE TABLE udara (waktu TEXT PRIMARY KEY, tanggal TEXT, tahun INTEGER, bulan INTEGER, jam INTEGER, pm25 REAL);
        CREATE TABLE cuaca (waktu TEXT PRIMARY KEY, terasa_c REAL, hujan_mm REAL);""")
    with open("data/udara.csv", encoding="utf-8") as f:
        db.executemany("INSERT INTO udara VALUES (?,?,?,?,?,?)",
                       ((r["waktu"], r["waktu"][:10], int(r["waktu"][:4]), int(r["waktu"][5:7]),
                         int(r["waktu"][11:13]), float(r["pm25"])) for r in csv.DictReader(f)))
    with open("data/cuaca.csv", encoding="utf-8") as f:
        db.executemany("INSERT INTO cuaca VALUES (?,?,?)",
                       ((r["waktu"], float(r["terasa_c"]), float(r["hujan_mm"])) for r in csv.DictReader(f)))
    db.commit()
    return db


def show(db, path):
    cur = db.execute(open(path, encoding="utf-8").read())
    rows = [[d[0] for d in cur.description]] + [[str(v) for v in r] for r in cur]
    widths = [max(len(r[i]) for r in rows) for i in range(len(rows[0]))]
    print(f"\n{path}")
    for r in rows:
        print("  ".join(v.rjust(w) for v, w in zip(r, widths)))


if __name__ == "__main__":
    db = database("udara.db")
    for path in [p for arg in sys.argv[1:] for p in sorted(glob.glob(arg))]:
        show(db, path)
