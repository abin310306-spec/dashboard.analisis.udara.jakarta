-- Jam bersih itu enak buat keluar atau tidak? Suhu terasa dan peluang hujan per jam.
SELECT u.jam,
       ROUND(AVG(u.pm25), 1)                       AS rata_pm25,
       ROUND(AVG(c.terasa_c), 1)                   AS terasa_c,
       ROUND(100.0 * AVG(c.hujan_mm >= 0.5), 1)    AS persen_hujan
FROM udara AS u
JOIN cuaca AS c ON c.waktu = u.waktu
WHERE u.jam BETWEEN 5 AND 21
GROUP BY u.jam
ORDER BY u.jam;
