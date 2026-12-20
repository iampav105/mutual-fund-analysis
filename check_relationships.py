
import pandas as pd

# Load cleaned datasets
fund = pd.read_csv("data/processed/clean_fund_master.csv")
nav = pd.read_csv("data/processed/clean_nav.csv")
transactions = pd.read_csv("data/processed/clean_transactions.csv")
performance = pd.read_csv("data/processed/clean_performance.csv")
aum = pd.read_csv("data/processed/clean_aum.csv")

print("=" * 70)
print("DATABASE RELATIONSHIP VALIDATION")
print("=" * 70)

# 1. Extract unique AMFI codes
fund_codes = set(fund["amfi_code"])
nav_codes = set(nav["amfi_code"])
transaction_codes = set(transactions["amfi_code"])
performance_codes = set(performance["amfi_code"])

print("\n1. UNIQUE AMFI CODE COUNTS")
print("Fund Master:", len(fund_codes))
print("NAV History:", len(nav_codes))
print("Transactions:", len(transaction_codes))
print("Performance:", len(performance_codes))

# 2. Check transaction codes against fund master
missing_transaction_codes = transaction_codes - fund_codes

print("\n2. TRANSACTION CODES NOT IN FUND MASTER:")
print(sorted(missing_transaction_codes))
print("Count:", len(missing_transaction_codes))

# 3. Check NAV codes against fund master
missing_nav_codes = nav_codes - fund_codes

print("\n3. NAV CODES NOT IN FUND MASTER:")
print(sorted(missing_nav_codes))
print("Count:", len(missing_nav_codes))

# 4. Check performance codes against fund master
missing_performance_codes = performance_codes - fund_codes

print("\n4. PERFORMANCE CODES NOT IN FUND MASTER:")
print(sorted(missing_performance_codes))
print("Count:", len(missing_performance_codes))

# 5. Check fund houses in AUM against fund master
fund_houses = set(fund["fund_house"].dropna())
aum_fund_houses = set(aum["fund_house"].dropna())

print("\n5. FUND HOUSE VALIDATION")
print("Fund houses in Fund Master:", len(fund_houses))
print("Fund houses in AUM:", len(aum_fund_houses))
print("AUM fund houses not in Fund Master:")
print(sorted(aum_fund_houses - fund_houses))

# 6. Check date ranges
print("\n6. DATE RANGES")

for name, df, column in [
    ("NAV", nav, "date"),
    ("Transactions", transactions, "transaction_date"),
    ("AUM", aum, "date")
]:
    dates = pd.to_datetime(df[column], errors="coerce")
    print(f"{name}: {dates.min()} to {dates.max()}")

print("\nRELATIONSHIP VALIDATION COMPLETED")
