"""Download hourly PM2.5 (measured) and weather (ERA5) for Jakarta, 2017 to 2021.

Writes data/udara.csv (one row per valid station hour) and data/cuaca.csv. Standard library only.
Takes a few minutes: the station archive has one file per day.
"""
import csv, gzip, io, json, re, urllib.request
from concurrent.futures import ThreadPoolExecutor

STATION = 8637  # US Diplomatic Post, Jakarta Central
YEARS = range(2017, 2022)
BUCKET = "https://openaq-data-archive.s3.amazonaws.com"
WEATHER = ("https://archive-api.open-meteo.com/v1/archive?latitude=-6.1825&longitude=106.8342"
           "&hourly=apparent_temperature,precipitation&timezone=Asia%2FJakarta"
           "&start_date=2017-01-01&end_date=2021-12-31")


def get(url):
    for attempt in range(3):
        try:
            return urllib.request.urlopen(url, timeout=60).read()
        except OSError:
            if attempt == 2:
                raise


def day_files(year):
    prefix = f"records/csv.gz/locationid={STATION}/year={year}/"
    xml = get(f"{BUCKET}/?list-type=2&max-keys=1000&prefix={prefix}").decode()
    return re.findall("<Key>(.*?)</Key>", xml)


def day_rows(key):
    text = gzip.decompress(get(f"{BUCKET}/{key}")).decode()
    return [(r["datetime"][:16], float(r["value"])) for r in csv.DictReader(io.StringIO(text))
            if r["parameter"] == "pm25"]


def clean(rows):
    """The station writes -999 when it has no reading. Keep 0 to 900, one row per hour.

    Times mark the end of the hour, so the last file spills one row into 2022. Drop it.
    """
    return sorted({t: v for t, v in rows if 0 <= v < 900 and int(t[:4]) in YEARS}.items())


def write(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def main():
    with ThreadPoolExecutor(24) as pool:
        keys = [k for ks in pool.map(day_files, YEARS) for k in ks]
        raw = [row for rows in pool.map(day_rows, keys) for row in rows]
    air = clean(raw)
    write("data/udara.csv", ["waktu", "pm25"], air)
    h = json.loads(get(WEATHER))["hourly"]
    write("data/cuaca.csv", ["waktu", "terasa_c", "hujan_mm"],
          zip(h["time"], h["apparent_temperature"], h["precipitation"]))
    print(f"{len(keys)} files, {len(raw)} raw hours, {len(air)} valid hours, {len(h['time'])} weather hours")


if __name__ == "__main__":
    main()
