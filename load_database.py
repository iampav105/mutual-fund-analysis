
import pandas as pd
import sqlite3
import os

from sqlalchemy import create_engine, event, text

# ==========================================
# 1. DATABASE CONNECTION
# ==========================================

DB_PATH = "bluestock_mf.db"
DATABASE_URL = f"sqlite:///{DB_PATH}"

engine = create_engine(DATABASE_URL)

# Enable foreign key enforcement for every connection
@event.listens_for(engine, "connect")
def enable_foreign_keys(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()

print("=" * 70)
print("BLUESTOCK MUTUAL FUND DATABASE LOADING")
print("=" * 70)

# ==========================================
# 2. EXECUTE DATABASE SCHEMA
# ==========================================

with open("sql/schema.sql", "r", encoding="utf-8") as file:
    schema = file.read()

raw_connection = engine.raw_connection()

try:
    raw_connection.driver_connection.executescript(schema)
    raw_connection.commit()
finally:
    raw_connection.close()

print("\nDatabase schema created successfully.")

# ==========================================
# 3. LOAD CLEANED CSV DATASETS
# ==========================================

base_path = "data/processed"

fund = pd.read_csv(f"{base_path}/clean_fund_master.csv")
nav = pd.read_csv(f"{base_path}/clean_nav.csv")
transactions = pd.read_csv(f"{base_path}/clean_transactions.csv")
performance = pd.read_csv(f"{base_path}/clean_performance.csv")
aum = pd.read_csv(f"{base_path}/clean_aum.csv")

sip = pd.read_csv(f"{base_path}/clean_sip.csv")
category = pd.read_csv(f"{base_path}/clean_category.csv")
industry = pd.read_csv(f"{base_path}/clean_industry.csv")
portfolio = pd.read_csv(f"{base_path}/clean_portfolio.csv")
benchmark = pd.read_csv(f"{base_path}/clean_benchmark.csv")

print("\nAll 10 cleaned CSV datasets loaded into Pandas.")

# ==========================================
# 4. CREATE DATE DIMENSION
# ==========================================

all_dates = pd.concat([
    nav["date"],
    transactions["transaction_date"],
    aum["date"]
], ignore_index=True)

all_dates = pd.to_datetime(all_dates, errors="coerce")
all_dates = all_dates.dropna().drop_duplicates().sort_values()

dim_date = pd.DataFrame({
    "full_date": all_dates.dt.strftime("%Y-%m-%d")
})

parsed_dates = pd.to_datetime(dim_date["full_date"])

dim_date.insert(
    0,
    "date_key",
    parsed_dates.dt.strftime("%Y%m%d").astype(int)
)

dim_date["year"] = parsed_dates.dt.year
dim_date["quarter"] = parsed_dates.dt.quarter
dim_date["month"] = parsed_dates.dt.month
dim_date["month_name"] = parsed_dates.dt.month_name()
dim_date["day"] = parsed_dates.dt.day
dim_date["day_name"] = parsed_dates.dt.day_name()

print("\nDate dimension generated:", len(dim_date), "unique dates.")

# ==========================================
# 5. LOAD DIMENSION TABLES
# ==========================================

fund.to_sql(
    "dim_fund",
    engine,
    if_exists="append",
    index=False
)

dim_date.to_sql(
    "dim_date",
    engine,
    if_exists="append",
    index=False
)

print("\nDimension tables loaded:")
print("dim_fund:", len(fund))
print("dim_date:", len(dim_date))

# ==========================================
# 6. PREPARE FACT TABLES
# ==========================================

# NAV fact table
nav["date_key"] = pd.to_datetime(
    nav["date"]
).dt.strftime("%Y%m%d").astype(int)

fact_nav = nav[[
    "amfi_code",
    "date_key",
    "nav"
]]

# Transaction fact table
transactions["date_key"] = pd.to_datetime(
    transactions["transaction_date"]
).dt.strftime("%Y%m%d").astype(int)

fact_transactions = transactions[[
    "investor_id",
    "amfi_code",
    "date_key",
    "transaction_type",
    "amount_inr",
    "state",
    "city",
    "city_tier",
    "age_group",
    "gender",
    "annual_income_lakh",
    "payment_mode",
    "kyc_status"
]]

# Performance fact table
fact_performance = performance.copy()

# AUM fact table
aum["date_key"] = pd.to_datetime(
    aum["date"]
).dt.strftime("%Y%m%d").astype(int)

fact_aum = aum[[
    "date_key",
    "fund_house",
    "aum_lakh_crore",
    "aum_crore",
    "num_schemes"
]]

# ==========================================
# 7. LOAD CORE FACT TABLES
# ==========================================

fact_nav.to_sql(
    "fact_nav",
    engine,
    if_exists="append",
    index=False
)

fact_transactions.to_sql(
    "fact_transactions",
    engine,
    if_exists="append",
    index=False
)

fact_performance.to_sql(
    "fact_performance",
    engine,
    if_exists="append",
    index=False
)

fact_aum.to_sql(
    "fact_aum",
    engine,
    if_exists="append",
    index=False
)

print("\nCore fact tables loaded successfully.")

# ==========================================
# 8. LOAD FIVE SUPPORTING DATASETS
# ==========================================

supporting_tables = {
    "fact_sip_industry": sip,
    "fact_category_inflows": category,
    "fact_industry_folios": industry,
    "fact_portfolio_holdings": portfolio,
    "fact_benchmark_indices": benchmark
}

for table_name, dataframe in supporting_tables.items():
    dataframe.to_sql(
        table_name,
        engine,
        if_exists="append",
        index=False
    )

    print(f"{table_name}: {len(dataframe):,} records loaded.")

# ==========================================
# 9. VERIFY DATABASE ROW COUNTS
# ==========================================

all_tables = [
    "dim_fund",
    "dim_date",
    "fact_nav",
    "fact_transactions",
    "fact_performance",
    "fact_aum",
    "fact_sip_industry",
    "fact_category_inflows",
    "fact_industry_folios",
    "fact_portfolio_holdings",
    "fact_benchmark_indices"
]

print("\n" + "=" * 70)
print("DATABASE ROW COUNT VERIFICATION")
print("=" * 70)

total_records = 0

with engine.connect() as connection:
    for table in all_tables:
        count = connection.execute(
            text(f"SELECT COUNT(*) FROM {table}")
        ).scalar_one()

        print(f"{table:<30} {count:>10,}")
        total_records += count

print("-" * 70)
print(f"{'TOTAL DATABASE RECORDS':<30} {total_records:>10,}")

# ==========================================
# 10. FOREIGN KEY VALIDATION
# ==========================================

print("\nFOREIGN KEY VALIDATION:")

with engine.connect() as connection:
    for table in [
        "fact_nav",
        "fact_transactions",
        "fact_performance",
        "fact_aum"
    ]:
        violations = connection.execute(
            text(f"PRAGMA foreign_key_check('{table}')")
        ).fetchall()

        print(f"{table}: {len(violations)} violations")

engine.dispose()

print("\nDatabase file:", os.path.abspath(DB_PATH))
print("\nDATABASE LOADING COMPLETED!")
