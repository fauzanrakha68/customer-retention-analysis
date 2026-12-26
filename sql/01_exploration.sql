-- 1. Tren pendapatan dan pelanggan aktif per bulan
SELECT DATE_FORMAT(invoice_date, '%Y-%m') AS bulan,
       COUNT(DISTINCT customer_id) AS pelanggan,
       ROUND(SUM(quantity * price), 2) AS pendapatan
FROM penjualan
GROUP BY bulan
ORDER BY bulan;

-- 2. Sepuluh produk dengan pendapatan tertinggi
SELECT stock_code, MAX(description) AS produk,
       ROUND(SUM(quantity * price), 2) AS pendapatan
FROM penjualan
GROUP BY stock_code
ORDER BY pendapatan DESC
LIMIT 10;

-- 3. Kontribusi pendapatan per negara
SELECT country,
       ROUND(SUM(quantity * price), 2) AS pendapatan,
       ROUND(100 * SUM(quantity * price) / SUM(SUM(quantity * price)) OVER (), 1) AS persen
FROM penjualan
GROUP BY country
ORDER BY pendapatan DESC
LIMIT 10;