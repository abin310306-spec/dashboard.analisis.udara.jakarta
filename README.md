# When is Jakarta's air cleanest?

People in Jakarta often run at sunrise. The air says they should wait until late afternoon.

At one monitor in Central Jakarta, fine dust (PM2.5) averaged **42.7 µg/m³ at 06:00** and **22.8 µg/m³ at 17:00** from 2017 to 2021. On the same day, 17:00 was cleaner than 06:00 on **75% of 1,427 days**. The gap shows up in all five years and in all twelve months.

The page in `site/` lets you pick a month and the hour you usually go out, then shows a cleaner hour next to how hot and rainy it tends to be. The interface is in Indonesian.

## Run it

Python 3 only, no packages to install.

```
python kueri.py "sql/*.sql"   # build udara.db and run every query
python halaman.py             # refresh the numbers in site/data.js
python periksa.py             # recompute them without SQL and compare
```

Then open `site/index.html`. The data is already in `data/`; `python ambil.py` downloads it again.

## Questions, one SQL file each

| File | Question |
|---|---|
| `01_jam.sql` | How dirty is each hour of the day? |
| `02_bulan.sql` | Which months are worst, and does the gap hold in each? |
| `03_pagi_lawan_sore.sql` | On the same day, how often does 17:00 beat 06:00? |
| `04_akhir_pekan.sql` | Are weekends cleaner? (No: 35.3 against 34.8 µg/m³.) |
| `05_panas_dan_hujan.sql` | Is the clean hour also pleasant? (It feels about 3 °C hotter than 06:00.) |
| `06_jam_terbaik_per_bulan.sql` | What is the cleanest hour in each month? |

## Why measured data

The first draft used a global air quality model because it had no gaps. Compared with the monitor on 4,055 shared hours, the correlation was only 0.31, and the model put the cleanest air around midday. It covers a 45 km grid in 3-hour steps, too coarse for a question about hours. The project now uses the monitor.

## Limits

- One monitor. Streets and other parts of the city can differ.
- 36,764 of 43,824 possible hours have a valid reading (84%). Readings of -999 were dropped.
- Times mark the end of each hour: a reading at 17:00 covers 16:00 to 17:00.
- The data stops in 2021 because later years have too many gaps.
- Heat and rain come from the ERA5 weather model, not from the monitor.
- Hours above 55.4 µg/m³ use Indonesia's "unhealthy" cutoff, which is meant for 24-hour averages. Read it as a comparison between hours.
- This describes the past. It is not a forecast or medical advice.

## Sources

- PM2.5: US diplomatic post, Jakarta Central, from the [OpenAQ](https://openaq.org) archive (location 8637)
- Weather: [Open-Meteo](https://open-meteo.com) historical API, ERA5, CC BY 4.0
- Category cutoffs: [BMKG](https://www.bmkg.go.id/kualitas-udara/pm25)
- Typeface: Plus Jakarta Sans, SIL Open Font License

Code is under the MIT License. The data keeps its own terms.
