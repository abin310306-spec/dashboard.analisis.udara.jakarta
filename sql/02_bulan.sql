-- Bulan mana yang paling kotor, dan apakah bedanya pagi dan sore tetap ada?
SELECT bulan,
       ROUND(AVG(pm25), 1)                              AS rata_pm25,
       ROUND(AVG(CASE WHEN jam = 6  THEN pm25 END), 1)  AS jam_06,
       ROUND(AVG(CASE WHEN jam = 17 THEN pm25 END), 1)  AS jam_17
FROM udara
GROUP BY bulan
ORDER BY bulan;
