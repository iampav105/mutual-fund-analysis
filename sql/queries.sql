
-- ============================================================
-- BLUESTOCK MUTUAL FUND ANALYTICS PLATFORM
-- DAY 2: SQL ANALYTICS QUERIES
-- ============================================================

-- 1. Top 5 schemes by AUM
SELECT
    amfi_code,
    scheme_name,
    fund_house,
    aum_crore
FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;


-- 2. Average NAV per month for each scheme
SELECT
    f.amfi_code,
    f.scheme_name,
    strftime('%Y-%m', d.full_date) AS month,
    ROUND(AVG(n.nav), 2) AS average_nav
FROM fact_nav n
JOIN dim_fund f ON n.amfi_code = f.amfi_code
JOIN dim_date d ON n.date_key = d.date_key
GROUP BY f.amfi_code, f.scheme_name, month
ORDER BY f.amfi_code, month;


-- 3. SIP inflow and YoY growth
SELECT
    month,
    sip_inflow_crore,
    yoy_growth_pct
FROM fact_sip_industry
ORDER BY month;


-- 4. Total transaction amount by state
SELECT
    state,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount_inr), 2) AS total_amount_inr
FROM fact_transactions
GROUP BY state
ORDER BY total_amount_inr DESC;


-- 5. Funds with expense ratio below 1%
SELECT
    amfi_code,
    scheme_name,
    fund_house,
    expense_ratio_pct
FROM fact_performance
WHERE expense_ratio_pct < 1.0
ORDER BY expense_ratio_pct ASC;


-- 6. Transaction breakdown by transaction type
SELECT
    transaction_type,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount_inr), 2) AS total_amount_inr,
    ROUND(AVG(amount_inr), 2) AS average_amount_inr
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_amount_inr DESC;


-- 7. Top 10 fund houses by latest reported AUM
WITH latest_aum_date AS (
    SELECT MAX(date_key) AS latest_date_key
    FROM fact_aum
)
SELECT
    a.fund_house,
    ROUND(a.aum_crore, 2) AS aum_crore,
    a.num_schemes
FROM fact_aum a
JOIN latest_aum_date l ON a.date_key = l.latest_date_key
ORDER BY a.aum_crore DESC
LIMIT 10;


-- 8. Monthly category-wise net inflows
SELECT
    month,
    category,
    ROUND(net_inflow_crore, 2) AS net_inflow_crore
FROM fact_category_inflows
ORDER BY month, net_inflow_crore DESC;


-- 9. KYC status distribution
SELECT
    kyc_status,
    COUNT(*) AS transaction_count,
    ROUND(
        COUNT(*) * 100.0 / (SELECT COUNT(*) FROM fact_transactions),
        2
    ) AS percentage
FROM fact_transactions
GROUP BY kyc_status
ORDER BY transaction_count DESC;


-- 10. Portfolio sector allocation by total holding weight
SELECT
    sector,
    COUNT(*) AS number_of_holdings,
    ROUND(SUM(weight_pct), 2) AS total_weight_pct,
    ROUND(SUM(market_value_cr), 2) AS total_market_value_cr
FROM fact_portfolio_holdings
GROUP BY sector
ORDER BY total_market_value_cr DESC;
