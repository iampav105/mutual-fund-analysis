
import pandas as pd
import glob
import os

files = glob.glob("data/raw/*05_category_inflows.csv")

if not files:
    raise FileNotFoundError("Category inflows dataset not found.")

df = pd.read_csv(files[0])

print("Original records:", len(df))

# 1. Clean category names
df["category"] = df["category"].astype(str).str.strip()

# 2. Convert month to datetime
df["month"] = pd.to_datetime(
    df["month"], format="%Y-%m", errors="coerce"
)

# 3. Convert inflow to numeric
df["net_inflow_crore"] = pd.to_numeric(
    df["net_inflow_crore"], errors="coerce"
)

# 4. Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# 5. Check duplicate records
print("\nDuplicate rows:", df.duplicated().sum())

print(
    "Duplicate month-category combinations:",
    df.duplicated(subset=["month", "category"]).sum()
)

# 6. Check negative and zero inflows
print("\nZero inflows:",
      (df["net_inflow_crore"] == 0).sum())

print("Negative inflows:",
      (df["net_inflow_crore"] < 0).sum())

# 7. Display category counts
print("\nRecords per category:")
print(df["category"].value_counts())

# 8. Sort records
df = df.sort_values(
    ["month", "category"]
).reset_index(drop=True)

# 9. Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

output_file = "data/processed/clean_category.csv"
df.to_csv(output_file, index=False)

print("\nFinal records:", len(df))
print("Saved successfully to:", output_file)

print("\nCATEGORY INFLOWS CLEANING COMPLETED!")
