# Bluestock Mutual Fund Analytics Platform
## Data Dictionary

**Database:** `bluestock_mf.db`  
**Database Type:** SQLite  
**Project:** Mutual Fund Analytics Platform  
**Total Tables:** 11  

---

## 1. Dimension Tables

### 1.1 dim_fund

Stores master information about mutual fund schemes.

| Column | Data Type | Description |
|---|---|---|
| amfi_code | INTEGER | Unique AMFI scheme code (Primary Key) |
| fund_house | TEXT | Name of the mutual fund company |
| scheme_name | TEXT | Full name of the mutual fund scheme |
| category | TEXT | Broad fund category |
| sub_category | TEXT | Specific fund subcategory |
| plan | TEXT | Scheme plan, such as Direct or Regular |
| launch_date | TEXT | Scheme launch date |
| benchmark | TEXT | Benchmark index of the scheme |
| expense_ratio_pct | REAL | Scheme expense ratio in percentage |
| exit_load_pct | REAL | Exit load percentage |
| min_sip_amount | REAL | Minimum SIP investment amount |
| min_lumpsum_amount | REAL | Minimum lump-sum investment |
| fund_manager | TEXT | Name of the fund manager |
| risk_category | TEXT | Risk classification of the scheme |
| sebi_category_code | TEXT | SEBI category classification code |

**Source:** `clean_fund_master.csv`

### 1.2 dim_date

Stores calendar information used for time-based analysis.

| Column | Data Type | Description |
|---|---|---|
| date_key | INTEGER | Unique date identifier (Primary Key) |
| full_date | TEXT | Complete calendar date |
| year | INTEGER | Calendar year |
| quarter | INTEGER | Calendar quarter |
| month | INTEGER | Month number |
| month_name | TEXT | Month name |
| day | INTEGER | Day of the month |
| day_name | TEXT | Day of the week |

**Source:** Dates generated from NAV, transaction and AUM datasets.

---

## 2. Core Fact Tables

### 2.1 fact_nav

Stores historical Net Asset Value (NAV) records for mutual fund schemes.

| Column | Data Type | Description |
|---|---|---|
| nav_id | INTEGER | Unique NAV record identifier |
| amfi_code | INTEGER | Scheme identifier (Foreign Key) |
| date_key | INTEGER | Date identifier (Foreign Key) |
| nav | REAL | Net Asset Value of the scheme |

**Source:** `clean_nav.csv`

### 2.2 fact_transactions

Stores investor transaction records.

| Column | Data Type | Description |
|---|---|---|
| transaction_id | INTEGER | Unique transaction identifier |
| investor_id | TEXT | Investor identifier |
| amfi_code | INTEGER | Mutual fund scheme code (Foreign Key) |
| date_key | INTEGER | Transaction date identifier (