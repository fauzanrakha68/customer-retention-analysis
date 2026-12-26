-- Retensi pelanggan 1, 3, dan 6 bulan setelah pembelian pertama
WITH bulanan AS (
    SELECT DISTINCT customer_id,
           DATE_FORMAT(invoice_date, '%Y-%m-01') AS bulan
    FROM penjualan
),
pertama AS (
    SELECT customer_id, MIN(bulan) AS cohort
    FROM bulanan
    GROUP BY customer_id
)
SELECT p.cohort,
       COUNT(DISTINCT p.customer_id) AS pelanggan,
       ROUND(100 * SUM(TIMESTAMPDIFF(MONTH, p.cohort, b.bulan) = 1) / COUNT(DISTINCT p.customer_id), 1) AS bulan_1,
       ROUND(100 * SUM(TIMESTAMPDIFF(MONTH, p.cohort, b.bulan) = 3) / COUNT(DISTINCT p.customer_id), 1) AS bulan_3,
       ROUND(100 * SUM(TIMESTAMPDIFF(MONTH, p.cohort, b.bulan) = 6) / COUNT(DISTINCT p.customer_id), 1) AS bulan_6
FROM pertama p
JOIN bulanan b USING (customer_id)
GROUP BY p.cohort
ORDER BY p.cohort;