
import pandas as pd
import glob
import os

files = glob.glob("data/raw/*03_aum_by_fund_house.csv")

if not files:
    raise FileNotFoundError("AUM dataset not found.")

df = pd.read_csv(files[0])

print("Original records:", len(df))

# 1. Clean fund house names
df["fund_house"] = df["fund_house"].astype(str).str.strip()

# 2. Convert date
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# 3. Convert numeric columns
numeric_columns = [
    "aum_lakh_crore",
    "aum_crore",
    "num_schemes"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# 4. Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# 5. Check duplicates
print("\nDuplicate rows:", df.duplicated().sum())

# 6. Validate positive AUM and scheme counts
print("\nNon-positive AUM records:",
      ((df["aum_crore"] <= 0) |
       (df["aum_lakh_crore"] <= 0)).sum())

print("Non-positive scheme counts:",
      (df["num_schemes"] <= 0).sum())

# 7. Validate AUM unit consistency
expected_aum = df["aum_lakh_crore"] * 100000

df["aum_unit_difference"] = (
    df["aum_crore"] - expected_aum
).abs()

print("\nAUM unit mismatches:",
      (df["aum_unit_difference"] > 1).sum())

# 8. Sort records
df = df.sort_values(
    ["date", "fund_house"]
).reset_index(drop=True)

# 9. Save cleaned dataset
df = df.drop(columns=["aum_unit_difference"])

os.makedirs("data/processed", exist_ok=True)

output_file = "data/processed/clean_aum.csv"
df.to_csv(output_file, index=False)

print("\nFinal records:", len(df))
print("Saved successfully to:", output_file)

print("\nAUM CLEANING COMPLETED!")
