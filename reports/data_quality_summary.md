# Day 1 – Mutual Fund Data Ingestion and Quality Report

## 1. Dataset Overview

Successfully loaded all 10 supplied CSV datasets using Python and Pandas.

- Fund Master: 40 records
- NAV History: 46,000 records
- Unique AMFI scheme codes in Fund Master: 40
- Unique AMFI scheme codes in NAV History: 40

## 2. Fund Master Exploration

- Fund Houses: 10
- Main Categories: 2 (Equity and Debt)
- Sub-categories: 12
- Risk Grades: 5
- Plan Types: 2 (Direct and Regular)

## 3. AMFI Scheme Code Validation

Compared the AMFI scheme codes in Fund Master and NAV History.

- Matching codes: 40
- Missing codes in NAV History: 0
- Extra codes in NAV History: 0

**Result: PASSED – All 40 scheme codes match.**

## 4. Live NAV Data Ingestion

Successfully fetched NAV data through the MFAPI service for six requested scheme codes.

- HDFC Top 100 Direct – 125497
- SBI Bluechip – 119551
- ICICI Bluechip – 120503
- Nippon Large Cap – 118632
- Axis Bluechip – 119092
- Kotak Bluechip – 120841

Total NAV records fetched: 20,619.

## 5. Data Quality Observations

1. All 10 supplied CSV datasets were successfully loaded.
2. All 40 AMFI scheme codes match between Fund Master and NAV History.
3. The live API metadata returned scheme names that conflict with the supplied Fund Master for five of the six requested codes.
4. The API metadata discrepancy requires further verification before using the downloaded data for analysis.
5. Original datasets have been retained without modification.

## 6. Conclusion

Day 1 data ingestion, initial exploration, live NAV fetching and AMFI scheme-code validation have been completed. The API metadata discrepancy has been identified and documented for further investigation.