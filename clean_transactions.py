
import pandas as pd
import glob
import os

# Locate original investor transactions CSV
files = glob.glob("data/raw/*08_investor_transactions.csv")

if not files:
    raise FileNotFoundError("Investor transactions CSV not found.")

df = pd.read_csv(files[0])

print("Original records:", len(df))

# 1. Clean column text fields
text_columns = [
    "investor_id", "transaction_type", "state", "city",
    "city_tier", "age_group", "gender", "payment_mode",
    "kyc_status"
]

for col in text_columns:
    df[col] = df[col].astype(str).str.strip()

# 2. Standardise transaction types
type_mapping = {
    "SIP": "SIP",
    "LUMPSUM": "Lumpsum",
    "REDEMPTION": "Redemption"
}

df["transaction_type"] = (
    df["transaction_type"].str.upper().map(type_mapping)
)

# 3. Standardise transaction dates
df["transaction_date"] = pd.to_datetime(
    df["transaction_date"], errors="coerce"
)

# 4. Convert numeric columns
df["amount_inr"] = pd.to_numeric(
    df["amount_inr"], errors="coerce"
)

df["amfi_code"] = pd.to_numeric(
    df["amfi_code"], errors="coerce"
)

df["annual_income_lakh"] = pd.to_numeric(
    df["annual_income_lakh"], errors="coerce"
)

# 5. Remove duplicate records
df = df.drop_duplicates()

# 6. Validate transaction types and KYC statuses
valid_types = ["SIP", "Lumpsum", "Redemption"]
valid_kyc = ["Verified", "Pending"]

invalid_types = df[~df["transaction_type"].isin(valid_types)]
invalid_kyc = df[~df["kyc_status"].isin(valid_kyc)]

# 7. Check invalid dates and amounts
invalid_dates = df["transaction_date"].isna().sum()
invalid_amounts = (
    df["amount_inr"].isna() | (df["amount_inr"] <= 0)
).sum()

print("\nValidation results:")
print("Invalid transaction types:", len(invalid_types))
print("Invalid KYC statuses:", len(invalid_kyc))
print("Invalid dates:", invalid_dates)
print("Invalid transaction amounts:", invalid_amounts)

# Stop if unexpected invalid values are found
if (
    len(invalid_types) > 0
    or len(invalid_kyc) > 0
    or invalid_dates > 0
    or invalid_amounts > 0
):
    raise ValueError(
        "Invalid records found. Review the source data before proceeding."
    )

# 8. Sort records
df = df.sort_values(
    by=["transaction_date", "investor_id"]
).reset_index(drop=True)

# 9. Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

output_file = "data/processed/clean_transactions.csv"
df.to_csv(output_file, index=False)

print("\nFinal records:", len(df))
print("Final missing values:", df.isnull().sum().sum())
print("Final duplicate rows:", df.duplicated().sum())
print("\nCleaned transaction types:")
print(df["transaction_type"].value_counts())

print("\nCleaned KYC statuses:")
print(df["kyc_status"].value_counts())

print("\nSaved successfully to:", output_file)
print("\nTRANSACTION CLEANING COMPLETED!")
