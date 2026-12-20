
import pandas as pd

files = {
    "FUND MASTER": "data/processed/clean_fund_master.csv",
    "NAV HISTORY": "data/processed/clean_nav.csv",
    "INVESTOR TRANSACTIONS": "data/processed/clean_transactions.csv",
    "SCHEME PERFORMANCE": "data/processed/clean_performance.csv",
    "AUM BY FUND HOUSE": "data/processed/clean_aum.csv"
}

for name, path in files.items():
    df = pd.read_csv(path)

    print("\n" + "=" * 70)
    print(name)
    print("=" * 70)

    print("\nColumns and data types:")
    print(df.dtypes.to_string())

    print("\nSample record:")
    print(df.head(1).to_string(index=False))
