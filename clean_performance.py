
import pandas as pd
import glob
import os

# Locate source dataset
files = glob.glob("data/raw/*07_scheme_performance.csv")

if not files:
    raise FileNotFoundError("Scheme performance CSV not found.")

df = pd.read_csv(files[0])

print("Original records:", len(df))

# 1. Clean text columns
text_columns = [
    "scheme_name", "fund_house", "category",
    "plan", "risk_grade"
]

for col in text_columns:
    df[col] = df[col].astype(str).str.strip()

# 2. Convert numeric columns
numeric_columns = [
    "amfi_code",
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "aum_crore",
    "expense_ratio_pct",
    "morningstar_rating"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# 3. Check missing and invalid numeric values
print("\nMissing values after conversion:")
print(df.isnull().sum())

# 4. Check duplicate records
print("\nDuplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()

# 5. Validate expense ratio
df["expense_ratio_flag"] = (
    (df["expense_ratio_pct"] < 0.1) |
    (df["expense_ratio_pct"] > 2.5)
)

print("\nExpense ratio validation:")
print("Within 0.1%-2.5%:",
      (~df["expense_ratio_flag"]).sum())

print("Outside 0.1%-2.5%:",
      df["expense_ratio_flag"].sum())

# 6. Check return columns
return_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct"
]

print("\nReturn column statistics:")
print(df[return_columns].describe())

# 7. Display expense ratio anomalies without deleting them
anomalies = df[df["expense_ratio_flag"]]

if len(anomalies) > 0:
    print("\nExpense ratio anomalies:")
    print(
        anomalies[
            ["amfi_code", "scheme_name", "expense_ratio_pct"]
        ].to_string(index=False)
    )
else:
    print("\nNo expense ratio anomalies found.")

# 8. Sort by AMFI code
df = df.sort_values("amfi_code").reset_index(drop=True)

# 9. Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

output_file = "data/processed/clean_performance.csv"
df.to_csv(output_file, index=False)

print("\nFinal records:", len(df))
print("Saved successfully to:", output_file)
print("\nSCHEME PERFORMANCE CLEANING COMPLETED!")
