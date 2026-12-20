
import pandas as pd
from pathlib import Path

# Define directories
RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")

# Create processed directory if it doesn't exist
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# Locate original NAV history file
files = list(RAW_DIR.glob("*02_nav_history.csv"))

if not files:
    raise FileNotFoundError("NAV history CSV not found!")

file_path = files[0]

print("=" * 65)
print("NAV HISTORY DATA CLEANING")
print("=" * 65)

# Load original dataset
df = pd.read_csv(file_path)

print("\nOriginal records:", len(df))

# 1. Convert date column to datetime
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# 2. Convert NAV to numeric
df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

# 3. Remove rows with invalid AMFI codes, dates or NAV
df = df.dropna(subset=["amfi_code", "date", "nav"])

# 4. Sort by scheme code and date
df = df.sort_values(
    by=["amfi_code", "date"]
).reset_index(drop=True)

# 5. Forward-fill missing NAV within each scheme
df["nav"] = df.groupby("amfi_code")["nav"].ffill()

# 6. Remove duplicate scheme-date records
df = df.drop_duplicates(
    subset=["amfi_code", "date"],
    keep="last"
)

# 7. Remove non-positive NAV values
df = df[df["nav"] > 0].copy()

# 8. Final sorting
df = df.sort_values(
    by=["amfi_code", "date"]
).reset_index(drop=True)

# 9. Save cleaned dataset
output_path = PROCESSED_DIR / "clean_nav.csv"
df.to_csv(output_path, index=False)

# 10. Print cleaning summary
print("\nCLEANING SUMMARY")
print("-" * 40)

print("Final records:", len(df))
print("Unique AMFI codes:", df["amfi_code"].nunique())
print("Missing values:\n", df.isnull().sum())
print("Duplicate scheme-date records:",
      df.duplicated(subset=["amfi_code", "date"]).sum())
print("Non-positive NAV records:", (df["nav"] <= 0).sum())

print("\nFinal data types:")
print(df.dtypes)

print("\nFirst five cleaned records:")
print(df.head().to_string(index=False))

print("\nSaved cleaned dataset to:", output_path)
print("\nNAV CLEANING COMPLETED SUCCESSFULLY!")
