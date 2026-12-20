
import pandas as pd
import glob
import os

# Locate source file
files = glob.glob("data/raw/*01_fund_master.csv")

if not files:
    raise FileNotFoundError("Fund master CSV not found.")

df = pd.read_csv(files[0])

print("Original records:", len(df))

# 1. Clean text columns
text_columns = [
    "fund_house", "scheme_name", "category",
    "sub_category", "plan", "benchmark",
    "fund_manager", "risk_category",
    "sebi_category_code"
]

for col in text_columns:
    df[col] = df[col].astype(str).str.strip()

# 2. Convert launch date
df["launch_date"] = pd.to_datetime(
    df["launch_date"], errors="coerce"
)

# 3. Convert numeric columns
numeric_columns = [
    "amfi_code",
    "expense_ratio_pct",
    "exit_load_pct",
    "min_sip_amount",
    "min_lumpsum_amount"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# 4. Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# 5. Check duplicate AMFI codes
print("\nDuplicate rows:", df.duplicated().sum())
print("Duplicate AMFI codes:", df["amfi_code"].duplicated().sum())

# 6. Validate numeric values
print("\nInvalid expense ratios:",
      ((df["expense_ratio_pct"] < 0.1) |
       (df["expense_ratio_pct"] > 2.5)).sum())

print("Invalid minimum SIP amounts:",
      (df["min_sip_amount"] <= 0).sum())

print("Invalid minimum lumpsum amounts:",
      (df["min_lumpsum_amount"] <= 0).sum())

# 7. Sort by AMFI code
df = df.sort_values("amfi_code").reset_index(drop=True)

# 8. Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

output_file = "data/processed/clean_fund_master.csv"
df.to_csv(output_file, index=False)

print("\nFinal records:", len(df))
print("Saved successfully to:", output_file)

print("\nFUND MASTER CLEANING COMPLETED!")
