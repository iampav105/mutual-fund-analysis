
import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw")

# Locate the original NAV history CSV
files = list(DATA_DIR.glob("*02_nav_history.csv"))

if not files:
    print("NAV history file not found!")
    raise SystemExit

file_path = files[0]
df = pd.read_csv(file_path)

print("=" * 60)
print("NAV HISTORY DATASET INSPECTION")
print("=" * 60)

print("\n1. File name:")
print(file_path.name)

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

print("\n8. NAV statistics:")
print(df["nav"].describe())

print("\n9. Non-positive NAV records:")
print((pd.to_numeric(df["nav"], errors="coerce") <= 0).sum())

print("\n10. Unique AMFI codes:")
print(df["amfi_code"].nunique())

print("\nINSPECTION COMPLETED")
