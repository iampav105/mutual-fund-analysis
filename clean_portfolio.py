
import pandas as pd
import glob
import os

# Locate raw portfolio holdings dataset
files = glob.glob("data/raw/*09_portfolio_holdings.csv")

if not files:
    raise FileNotFoundError("Portfolio holdings dataset not found.")

df = pd.read_csv(files[0])

print("=" * 60)
print("PORTFOLIO HOLDINGS DATA CLEANING")
print("=" * 60)

initial_rows = len(df)

# 1. Standardise text columns
text_columns = [
    "stock_symbol",
    "stock_name",
    "sector"
]

for column in text_columns:
    df[column] = df[column].astype("string").str.strip()

# 2. Convert date column
df["portfolio_date"] = pd.to_datetime(
    df["portfolio_date"],
    errors="coerce"
)

# 3. Convert numeric columns
numeric_columns = [
    "amfi_code",
    "weight_pct",
    "market_value_cr",
    "current_price_inr"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# 4. Check missing values after conversion
print("\nMissing values after conversion:")
print(df.isnull().sum())

# 5. Remove records with missing or invalid values
df = df.dropna()

# 6. Remove duplicate scheme-stock-date combinations
duplicate_combinations = df.duplicated(
    subset=["amfi_code", "stock_symbol", "portfolio_date"]
).sum()

print("\nDuplicate scheme-stock-date combinations:",
      duplicate_combinations)

df = df.drop_duplicates(
    subset=["amfi_code", "stock_symbol", "portfolio_date"],
    keep="last"
)

# 7. Validate numerical values
invalid_weight = (
    (df["weight_pct"] <= 0) |
    (df["weight_pct"] > 100)
).sum()

invalid_market_value = (df["market_value_cr"] <= 0).sum()
invalid_price = (df["current_price_inr"] <= 0).sum()
invalid_amfi = (df["amfi_code"] <= 0).sum()

print("\nInvalid weight records:", invalid_weight)
print("Invalid market value records:", invalid_market_value)
print("Invalid current price records:", invalid_price)
print("Invalid AMFI code records:", invalid_amfi)

# Remove invalid numerical records
df = df[
    (df["weight_pct"] > 0) &
    (df["weight_pct"] <= 100) &
    (df["market_value_cr"] > 0) &
    (df["current_price_inr"] > 0) &
    (df["amfi_code"] > 0)
]

# 8. Sort records
df = df.sort_values(
    by=["amfi_code", "portfolio_date", "stock_symbol"]
).reset_index(drop=True)

# 9. Final validation summary
print("\nInitial records:", initial_rows)
print("Final records:", len(df))
print("Unique AMFI codes:", df["amfi_code"].nunique())
print("Unique stocks:", df["stock_symbol"].nunique())
print("Unique sectors:", df["sector"].nunique())
print("Unique portfolio dates:", df["portfolio_date"].nunique())

print("\nFinal data types:")
print(df.dtypes)

print("\nFirst five cleaned records:")
print(df.head().to_string(index=False))

# 10. Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

output_path = "data/processed/clean_portfolio.csv"
df.to_csv(output_path, index=False)

print("\nSaved cleaned dataset to:", output_path)
print("\nPORTFOLIO HOLDINGS CLEANING COMPLETED!")
