
import pandas as pd
import glob

files = glob.glob("data/raw/*07_scheme_performance.csv")

if not files:
    raise FileNotFoundError("Scheme performance CSV not found.")

df = pd.read_csv(files[0])

print("=" * 65)
print("SCHEME PERFORMANCE DATASET INSPECTION")
print("=" * 65)

print("\n1. File name:")
print(files[0])

print("\n2. Dataset shape:")
print(df.shape)

print("\n3. Column names:")
print(df.columns.tolist())

print("\n4. Data types:")
print(df.dtypes)

print("\n5. First 10 records:")
print(df.head(10).to_string(index=False))

print("\n6. Missing values:")
print(df.isnull().sum())

print("\n7. Duplicate rows:")
print(df.duplicated().sum())

print("\n8. Numerical statistics:")
print(df.describe().to_string())

print("\n9. Unique values in categorical columns:")
for col in df.select_dtypes(include="object").columns:
    print(f"\n{col}:")
    print(df[col].nunique())

print("\n10. SCHEME PERFORMANCE INSPECTION COMPLETED")
