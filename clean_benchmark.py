
import pandas as pd
import glob
import os

# Locate raw benchmark dataset
files = glob.glob("data/raw/*10_benchmark_indices.csv")

if not files:
    raise FileNotFoundError("Benchmark indices dataset not found.")

df = pd.read_csv(files[0])

print("=" * 60)
print("BENCHMARK INDICES DATA CLEANING")
print("=" * 60)

initial_rows = len(df)

# 1. Standardise index names
df["index_name"] = (
    df["index_name"]
    .astype("string")
    .str.strip()
    .str.upper()
)

# 2. Convert date to datetime
df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce"
)

# 3. Convert closing values to numeric
df["close_value"] = pd.to_numeric(
    df["close_value"],
    errors="coerce"
)

# 4. Check missing values
print("\nMissing values after conversion:")
print(df.isnull().sum())

# 5. Remove invalid records
df = df.dropna()

# 6. Check duplicate date-index combinations
duplicate_combinations = df.duplicated(
    subset=["date", "index_name"]
).sum()

print("\nDuplicate date-index combinations:",
      duplicate_combinations)

df = df.drop_duplicates(
    subset=["date", "index_name"],
    keep="last"
)

# 7. Validate closing values
invalid_close = (df["close_value"] <= 0).sum()

print("Non-positive closing values:", invalid_close)

df = df[df["close_value"] > 0]

# 8. Sort chronologically
df = df.sort_values(
    by=["index_name", "date"]
).reset_index(drop=True)

# 9. Final validation
print("\nInitial records:", initial_rows)
print("Final records:", len(df))

print("Unique benchmark indices:",
      df["index_name"].nunique())

print("Unique trading dates:",
      df["date"].nunique())

print("\nRecords per benchmark:")
print(df["index_name"].value_counts().sort_index())

print("\nFinal data types:")
print(df.dtypes)

print("\nFirst five cleaned records:")
print(df.head().to_string(index=False))

# 10. Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

output_path = "data/processed/clean_benchmark.csv"

df.to_csv(output_path, index=False)

print("\nSaved cleaned dataset to:", output_path)
print("\nBENCHMARK INDICES CLEANING COMPLETED!")
