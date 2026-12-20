
import pandas as pd
import glob
import os

files = glob.glob("data/processed/clean_*.csv")

print("=" * 70)
print("PROCESSED DATASETS VERIFICATION")
print("=" * 70)

if len(files) != 10:
    print(f"\nWARNING: Expected 10 files, found {len(files)}")

total_records = 0

for file in sorted(files):
    df = pd.read_csv(file)

    print(f"\nFile: {os.path.basename(file)}")
    print(f"Records: {len(df):,}")
    print(f"Columns: {len(df.columns)}")
    print(f"Missing values: {df.isnull().sum().sum()}")

    total_records += len(df)

print("\n" + "=" * 70)
print("TOTAL CLEANED DATASETS:", len(files))
print("TOTAL RECORDS:", f"{total_records:,}")
print("=" * 70)
