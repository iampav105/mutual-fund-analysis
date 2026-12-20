
import pandas as pd
import glob
import os

# Locate the raw industry folio dataset
files = glob.glob("data/raw/*06_industry_folio_count.csv")

if not files:
    raise FileNotFoundError("Industry folio dataset not found.")

df = pd.read_csv(files[0])

print("=" * 60)
print("INDUSTRY FOLIO DATA CLEANING")
print("=" * 60)

# 1. Convert month into datetime format
df["month"] = pd.to_datetime(
    df["month"],
    format="%Y-%m",
    errors="coerce"
)

# 2. Convert folio columns into numeric values
numeric_columns = [
    "total_folios_crore",
    "equity_folios_crore",
    "debt_folios_crore",
    "hybrid_folios_crore",
    "others_folios_crore"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# 3. Check missing values
print("\nMissing values after conversion:")
print(df.isnull().sum())

# 4. Remove rows with invalid or missing values
df = df.dropna()

# 5. Sort records chronologically
df = df.sort_values("month")

# 6. Remove duplicate months
duplicate_months = df["month"].duplicated().sum()
print("\nDuplicate months:", duplicate_months)

df = df.drop_duplicates(subset=["month"], keep="last")

# 7. Validate positive folio counts
non_positive = (df[numeric_columns] <= 0).any(axis=1).sum()
print("Records with non-positive folio counts:", non_positive)

df = df[(df[numeric_columns] > 0).all(axis=1)]

# 8. Compare category totals with overall folio count
category_total = (
    df["equity_folios_crore"]
    + df["debt_folios_crore"]
    + df["hybrid_folios_crore"]
    + df["others_folios_crore"]
)

df["category_total_difference"] = (
    df["total_folios_crore"] - category_total
).round(2)

print("\nCategory-total differences:")
print(df["category_total_difference"].describe())

# 9. Display final information
print("\nFinal shape:", df.shape)
print("\nFinal data types:")
print(df.dtypes)

print("\nFirst five cleaned records:")
print(df.head().to_string(index=False))

# 10. Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

output_path = "data/processed/clean_industry.csv"
df.to_csv(output_path, index=False)

print("\nSaved cleaned dataset to:", output_path)
print("\nINDUSTRY FOLIO CLEANING COMPLETED SUCCESSFULLY!")
