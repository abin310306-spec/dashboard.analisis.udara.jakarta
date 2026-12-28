-- Apakah akhir pekan lebih bersih? strftime('%w'): 0 = Minggu, 6 = Sabtu.
SELECT CASE WHEN strftime('%w', tanggal) IN ('0', '6') THEN 'akhir pekan' ELSE 'hari kerja' END AS jenis_hari,
       COUNT(*)                                         AS jumlah_jam,
       ROUND(AVG(pm25), 1)                              AS rata_pm25,
       ROUND(AVG(CASE WHEN jam = 6  THEN pm25 END), 1)  AS jam_06,
       ROUND(AVG(CASE WHEN jam = 17 THEN pm25 END), 1)  AS jam_17
FROM udara
GROUP BY jenis_hari;
