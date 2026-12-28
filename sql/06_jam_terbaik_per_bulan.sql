-- Jam terbersih antara 05.00 dan 21.00, untuk tiap bulan.
WITH per_jam AS (
  SELECT bulan, jam, AVG(pm25) AS rata
  FROM udara
  WHERE jam BETWEEN 5 AND 21
  GROUP BY bulan, jam
), urut AS (
  SELECT *, RANK() OVER (PARTITION BY bulan ORDER BY rata) AS peringkat
  FROM per_jam
)
SELECT bulan, jam AS jam_terbersih, ROUND(rata, 1) AS rata_pm25
FROM urut
WHERE peringkat = 1
ORDER BY bulan;
