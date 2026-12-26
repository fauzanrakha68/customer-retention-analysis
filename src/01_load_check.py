import pandas as pd

sheets = pd.read_excel("data/online_retail_II.xlsx", sheet_name=None)
for nama, df in sheets.items():
    print(nama, df.shape)
    print(df.head())