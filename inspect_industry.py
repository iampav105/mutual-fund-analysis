
import pandas as pd
import glob

files = glob.glob("data/raw/*06_industry_folio_count.csv")

if not files:
    raise FileNotFoundError("Industry folio dataset not found.")

df = pd.read_csv(files[0])

print("=" * 60)
print("INDUSTRY FOLIO COUNT DATASET INSPECTION")
print("=" * 60)

print("\n1. File:", files[0])
print("\n2. Shape:", df.shape)

print("\n3. Columns:")
print(df.columns.tolist())

print("\n4. Data types:")
print(df.dtypes)

print("\n5. First 10 records:")
print(df.head(10).to_string(index=False))

print("\n6. Missing values:")
print(df.isnull().sum())

print("\n7. Duplicate rows:", df.duplicated().sum())

print("\n8. Numerical statistics:")
print(df.describe(include="all").to_string())

print("\nINDUSTRY FOLIO INSPECTION COMPLETED")
