
import pandas as pd
import glob

files = glob.glob("data/raw/*01_fund_master.csv")

if not files:
    raise FileNotFoundError("Fund master CSV not found.")

df = pd.read_csv(files[0])

print("=" * 60)
print("FUND MASTER DATASET INSPECTION")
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

print("\n9. Unique values in categorical columns:")
for col in df.select_dtypes(include="object").columns:
    print(f"{col}: {df[col].nunique()}")

print("\nFUND MASTER INSPECTION COMPLETED")
