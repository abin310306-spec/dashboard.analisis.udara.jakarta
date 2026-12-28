-- Seberapa kotor tiap jam? Rata-rata PM2.5 dan porsi jam di atas 55,4 µg/m³.
SELECT jam,
       COUNT(*)                              AS jumlah_jam,
       ROUND(AVG(pm25), 1)                   AS rata_pm25,
       ROUND(100.0 * AVG(pm25 > 55.4), 1)    AS persen_di_atas_55
FROM udara
GROUP BY jam
ORDER BY jam;
