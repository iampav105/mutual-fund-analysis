
import pandas as pd
import glob
import os

files = glob.glob("data/raw/*04_monthly_sip_inflows.csv")

if not files:
    raise FileNotFoundError("Monthly SIP dataset not found.")

df = pd.read_csv(files[0])

print("Original records:", len(df))

# 1. Convert month to datetime
df["month"] = pd.to_datetime(
    df["month"], format="%Y-%m", errors="coerce"
)

# 2. Convert numeric columns
numeric_columns = [
    "sip_inflow_crore",
    "active_sip_accounts_crore",
    "new_sip_accounts_lakh",
    "sip_aum_lakh_crore",
    "yoy_growth_pct"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# 3. Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# 4. Check duplicate months
print("\nDuplicate months:", df["month"].duplicated().sum())

# 5. Validate positive values
positive_columns = [
    "sip_inflow_crore",
    "active_sip_accounts_crore",
    "new_sip_accounts_lakh",
    "sip_aum_lakh_crore"
]

for col in positive_columns:
    print(
        f"Non-positive {col}:",
        (df[col].notna() & (df[col] <= 0)).sum()
    )

# 6. Check YoY growth availability
print(
    "\nMissing YoY growth values:",
    df["yoy_growth_pct"].isna().sum()
)

# 7. Flag unusually high new SIP account values for review
print("\nHighest new SIP account values:")
print(
    df.nlargest(5, "new_sip_accounts_lakh")[
        ["month", "new_sip_accounts_lakh"]
    ].to_string(index=False)
)

# 8. Sort records
df = df.sort_values("month").reset_index(drop=True)

# 9. Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

output_file = "data/processed/clean_sip.csv"
df.to_csv(output_file, index=False)

print("\nFinal records:", len(df))
print("Final missing values:")
print(df.isnull().sum())

print("\nSaved successfully to:", output_file)
print("\nSIP INFLOWS CLEANING COMPLETED!")
