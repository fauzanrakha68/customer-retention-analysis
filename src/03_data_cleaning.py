from collections import defaultdict
import pandas as pd

sheets = pd.read_excel("data/online_retail_II.xlsx", sheet_name=None)
df = pd.concat(sheets.values(), ignore_index=True)
df["StockCode"] = df["StockCode"].astype(str)
print("Data mentah:", len(df))

def saring(nama, syarat):
    global df
    sebelum = len(df)
    df = df[syarat(df)]
    print(f"{nama}: dibuang {sebelum - len(df)}, tersisa {len(df)}")

saring("Duplikat", lambda d: ~d.duplicated())
saring("Tanpa Customer ID", lambda d: d["Customer ID"].notna())

# cocokkan pembatalan dengan pembelian: pelanggan, produk, jumlah, dan harga sama
batal = df["Invoice"].astype(str).str.startswith("C")
kolom = ["Customer ID", "StockCode", "Quantity", "Price", "InvoiceDate"]
antrian = defaultdict(list)
for row in df[~batal].sort_values("InvoiceDate")[kolom].itertuples():
    antrian[(row[1], row[2], row[3], row[4])].append((row[5], row.Index))

dibatalkan = []
for row in df[batal].sort_values("InvoiceDate")[kolom].itertuples():
    daftar = antrian.get((row[1], row[2], -row[3], row[4]), [])
    for j in range(len(daftar) - 1, -1, -1):
        if daftar[j][0] <= row[5]:  # pembelian harus terjadi sebelum pembatalan
            dibatalkan.append(daftar.pop(j)[1])
            break

saring("Pembelian yang dibatalkan", lambda d: ~d.index.isin(dibatalkan))
saring("Invoice batal", lambda d: ~d["Invoice"].astype(str).str.startswith("C"))
saring("Quantity/Price <= 0", lambda d: (d["Quantity"] > 0) & (d["Price"] > 0))
saring("Kode non-produk", lambda d: d["StockCode"].str.match(r"\d{5}"))

df = df.rename(columns={"Invoice": "invoice", "StockCode": "stock_code",
    "Description": "description", "Quantity": "quantity",
    "InvoiceDate": "invoice_date", "Price": "price",
    "Customer ID": "customer_id", "Country": "country"})
df["customer_id"] = df["customer_id"].astype(int)
df.to_csv("data/penjualan_bersih.csv", index=False)
print("Selesai")