-- Pada hari yang sama, seberapa sering jam 17 lebih bersih daripada jam 06?
WITH pasangan AS (
  SELECT p.tanggal, p.tahun, p.pm25 AS pagi, s.pm25 AS sore
  FROM udara AS p
  JOIN udara AS s ON s.tanggal = p.tanggal AND s.jam = 17
  WHERE p.jam = 6
)
SELECT tahun,
       COUNT(*)                             AS jumlah_hari,
       ROUND(AVG(pagi), 1)                  AS rata_pagi,
       ROUND(AVG(sore), 1)                  AS rata_sore,
       ROUND(100.0 * AVG(sore < pagi), 1)   AS persen_sore_lebih_bersih
FROM pasangan
GROUP BY tahun
UNION ALL
SELECT 'semua', COUNT(*), ROUND(AVG(pagi), 1), ROUND(AVG(sore), 1), ROUND(100.0 * AVG(sore < pagi), 1)
FROM pasangan;
