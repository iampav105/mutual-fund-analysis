
-- ============================================================
-- BLUESTOCK MUTUAL FUND ANALYTICS PLATFORM
-- DAY 2: SQL ANALYTICS QUERIES
-- Database: bluestock_mf.db
-- ============================================================

-- 1. Top 5 mutual fund schemes by AUM
SELECT
    amfi_code,
    scheme_name,
    fund_house,
    category,
    aum_crore
FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;


-- 2. Average NAV per month
SELECT
    d.year,
    d.month,
    d.month_name,
    ROUND(AVG(n.nav), 2) AS average_nav
FROM fact_nav n
JOIN dim_date d ON n.date_key = d.date_key
GROUP BY d.year, d.month, d.month_name
ORDER BY d.year, d.month;


-- 3. Monthly SIP inflows and reported YoY growth
SELECT
    month,
    sip_inflow_crore,
    yoy_growth_pct
FROM fact_sip_industry
ORDER BY month;


-- 4. Total investor transactions by state
SELECT
    state,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_transaction_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_transaction_amount DESC;


-- 5. Mutual fund schemes with expense ratio below 1%
SELECT
    amfi_code,
    scheme_name,
    fund_house,
    category,
    expense_ratio_pct
FROM dim_fund
WHERE expense_ratio_pct < 1
ORDER BY expense_ratio_pct ASC;


-- 6. Transaction count and amount by transaction type
SELECT
    transaction_type,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount_inr), 2) AS total_amount_inr,
    ROUND(AVG(amount_inr), 2) AS average_amount_inr
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_amount_inr DESC;


-- 7. Monthly investor transaction trends
SELECT
    d.year,
    d.month,
    d.month_name,
    COUNT(*) AS transaction_count,
    ROUND(SUM(t.amount_inr), 2) AS total_amount_inr
FROM fact_transactions t
JOIN dim_date d ON t.date_key = d.date_key
GROUP BY d.year, d.month, d.month_name
ORDER BY d.year, d.month;


-- 8. Portfolio holdings by sector
SELECT
    sector,
    COUNT(*) AS holding_records,
    COUNT(DISTINCT amfi_code) AS number_of_schemes,
    ROUND(SUM(market_value_cr), 2) AS total_market_value_cr
FROM fact_portfolio_holdings
GROUP BY sector
ORDER BY total_market_value_cr DESC;


-- 9. Latest available closing value of each benchmark index
SELECT
    b.index_name,
    b.date,
    b.close_value
FROM fact_benchmark_indices b
WHERE b.date = (
    SELECT MAX(b2.date)
    FROM fact_benchmark_indices b2
    WHERE b2.index_name = b.index_name
)
ORDER BY b.index_name;


-- 10. Latest AUM by mutual fund house
SELECT
    fund_house,
    date,
    ROUND(aum_crore, 2) AS aum_crore,
    num_schemes
FROM fact_aum
WHERE date = (
    SELECT MAX(date)
    FROM fact_aum
)
ORDER BY aum_crore DESC;
