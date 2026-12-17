import pandas as pd

filepath = "databitcoin terbaru_2.xlsx"
xls = pd.ExcelFile(filepath)
print("Sheet names:", xls.sheet_names)

for name in xls.sheet_names:
    df = pd.read_excel(filepath, sheet_name=name)
    print(f"\n--- Sheet: {name} ---")
    print("Shape:", df.shape)
    print("Columns:", list(df.columns))
    print(df.dtypes)
    print(df.head(5))

