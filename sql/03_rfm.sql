-- 1. Skor RFM dan segmen pelanggan
CREATE OR REPLACE VIEW rfm_segmen AS
WITH dasar AS (
    SELECT customer_id,
           DATEDIFF('2011-12-10', MAX(invoice_date)) AS recency,
           COUNT(DISTINCT invoice) AS frequency,
           ROUND(SUM(quantity * price), 2) AS monetary
    FROM penjualan
    GROUP BY customer_id
),
skor AS (
    SELECT *,
           NTILE(5) OVER (ORDER BY recency DESC, customer_id) AS r,
           NTILE(5) OVER (ORDER BY frequency, customer_id) AS f,
           NTILE(5) OVER (ORDER BY monetary, customer_id) AS m
    FROM dasar
)
SELECT *,
       CASE WHEN r >= 4 AND f >= 4 THEN 'Champions'
            WHEN r >= 3 AND f >= 3 THEN 'Loyal'
            WHEN r >= 4 THEN 'Baru / Potensial'
            WHEN r <= 2 AND f >= 3 THEN 'Berisiko Hilang'
            ELSE 'Tidak Aktif' END AS segmen
FROM skor;

-- 2. Ringkasan per segmen
SELECT segmen,
       COUNT(*) AS pelanggan,
       ROUND(SUM(monetary), 0) AS pendapatan,
       ROUND(100 * SUM(monetary) / SUM(SUM(monetary)) OVER (), 1) AS persen
FROM rfm_segmen
GROUP BY segmen
ORDER BY pendapatan DESC;