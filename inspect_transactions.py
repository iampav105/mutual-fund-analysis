
import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw")

files = list(DATA_DIR.glob("*08_investor_transactions.csv"))

if not files:
    raise FileNotFoundError("Investor transactions CSV not found!")

file_path = files[0]
df = pd.read_csv(file_path)

print("=" * 65)
print("INVESTOR TRANSACTIONS DATASET INSPECTION")
print("=" * 65)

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

print("\n8. Unique transaction types:")
print(df["transaction_type"].value_counts(dropna=False))

print("\n9. Transaction amount statistics:")
print(df["amount_inr"].describe())

print("\n10. Non-positive transaction amounts:")
print((pd.to_numeric(df["amount_inr"], errors="coerce") <= 0).sum())

print("\n11. Unique KYC statuses:")
print(df["kyc_status"].value_counts(dropna=False))

print("\n12. Unique states:")
print(df["state"].nunique())

print("\nTRANSACTION INSPECTION COMPLETED")


