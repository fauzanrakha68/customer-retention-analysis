# Analisis Retensi dan Segmentasi Pelanggan E-Commerce

Toko online perlu tahu apakah pelanggannya kembali belanja dan siapa yang harus
diprioritaskan. Project ini menganalisis retensi, nilai, dan risiko kehilangan
pelanggan, supaya tim marketing bisa menentukan target promo dengan tepat.

## Data
[Online Retail II (UCI)](https://archive.ics.uci.edu/dataset/502/online+retail+ii):
1.067.371 baris transaksi, Desember 2009 sampai 9 Desember 2011, dalam GBP.

## Tools
Python (pandas, SQLAlchemy), MySQL 8, Power BI

## Pembersihan Data
| Langkah | Baris dibuang |
|---|---|
| Duplikat | 34.335 |
| Tanpa Customer ID | 235.151 |
| Pembelian yang dibatalkan | 6.132 |
| Invoice batal | 18.390 |
| Quantity/harga tidak valid | 70 |
| Kode non-produk | 2.739 |

Hasil akhir: **770.554 baris**, 5.839 pelanggan, 36.337 invoice, £16,52 juta.

Saat eksplorasi, ditemukan order sangat besar yang sudah dibatalkan tetapi masih
terhitung. Proses cleaning diperbaiki dengan mencocokkan pembatalan ke pembeliannya.

## Temuan
1. Pendapatan memuncak pada September–November di 2010 dan 2011.
2. Rata-rata hanya sekitar 21% pelanggan baru yang belanja lagi di bulan berikutnya
   (cohort Januari 2010 sampai Oktober 2011).
3. Segmen Champions (25% pelanggan) menyumbang 70,1% pendapatan.
4. 826 pelanggan berisiko hilang, dengan total belanja historis £1,43 juta.

## Rekomendasi (belum diuji)
- Program loyalitas untuk Champions sebelum musim ramai.
- Kampanye ajak kembali untuk pelanggan berisiko, mulai dari yang nilainya terbesar.
- Promo pembelian kedua dalam 30 hari pertama.

## Dashboard
![Ringkasan](dashboard/01_ringkasan.png)
![Retensi](dashboard/02_retensi.png)
![Segmen](dashboard/03_segmen.png)

## Cara Menjalankan
1. Taruh `online_retail_II.xlsx` di folder `data/`.
2. `pip install pandas openpyxl sqlalchemy pymysql`
3. Buat database MySQL bernama `retail`.
4. Jalankan `src/03_data_cleaning.py`, lalu `src/04_load_to_db.py`.
5. Jalankan `sql/03_rfm.sql`, lalu `src/05_export_dashboard.py`.

## Keterbatasan
- Pembatalan sebagian belum tertangani.
- Transaksi tanpa Customer ID tidak dianalisis.
- Filter kode produk mungkin membuang sedikit produk asli.
- Desember 2011 hanya sampai tanggal 9.