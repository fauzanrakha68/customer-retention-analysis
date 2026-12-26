import pandas as pd
from sqlalchemy import create_engine

df = pd.read_csv("data/penjualan_bersih.csv",
                 dtype={"invoice": str, "stock_code": str},
                 parse_dates=["invoice_date"])

engine = create_engine("mysql+pymysql://root:@localhost:3306/retail")
df.to_sql("penjualan", engine, if_exists="replace", index=False, chunksize=10000)

cek = """
SELECT COUNT(*) AS baris,
       COUNT(DISTINCT customer_id) AS pelanggan,
       COUNT(DISTINCT invoice) AS invoice,
       ROUND(SUM(quantity * price), 2) AS pendapatan
FROM penjualan
"""
print(pd.read_sql(cek, engine).to_string(index=False))