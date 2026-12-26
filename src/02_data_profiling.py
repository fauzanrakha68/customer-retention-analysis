import pandas as pd

sheets = pd.read_excel("data/online_retail_II.xlsx", sheet_name=None)
for nama, s in sheets.items():
    print(nama, s["InvoiceDate"].min(), "s/d", s["InvoiceDate"].max())

df = pd.concat(sheets.values(), ignore_index=True)

print("\nData kosong:\n", df.isna().sum())
print("\nDuplikat:", df.duplicated().sum())
print("Invoice batal:", df["Invoice"].astype(str).str.startswith("C").sum())
print("Quantity <= 0:", (df["Quantity"] <= 0).sum())
print("Price <= 0:", (df["Price"] <= 0).sum())

kode = df["StockCode"].astype(str)
print("\nKode non-produk:\n", kode[~kode.str.match(r"\d{5}")].value_counts().head(15))