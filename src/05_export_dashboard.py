import pandas as pd
from sqlalchemy import create_engine, text

engine = create_engine("mysql+pymysql://root:@localhost:3306/retail")

cohort = text("""
WITH bulanan AS (
    SELECT DISTINCT customer_id, DATE_FORMAT(invoice_date, '%Y-%m-01') AS bulan
    FROM penjualan
),
pertama AS (
    SELECT customer_id, MIN(bulan) AS cohort FROM bulanan GROUP BY customer_id
),
aktif AS (
    SELECT p.cohort, TIMESTAMPDIFF(MONTH, p.cohort, b.bulan) AS bulan_ke, COUNT(*) AS pelanggan
    FROM bulanan b JOIN pertama p USING (customer_id)
    GROUP BY p.cohort, bulan_ke
)
SELECT cohort, bulan_ke, pelanggan,
       ROUND(100 * pelanggan / FIRST_VALUE(pelanggan) OVER (PARTITION BY cohort ORDER BY bulan_ke), 1) AS retensi
FROM aktif
ORDER BY cohort, bulan_ke
""")

pd.read_sql(cohort, engine).to_csv("data/cohort.csv", index=False)
pd.read_sql(text("SELECT * FROM rfm_segmen"), engine).to_csv("data/rfm.csv", index=False)
print("Selesai")