
import pandas as pd
from pathlib import Path

# Define the location of the raw data folder
DATA_DIR = Path("data/raw")

# Find all CSV files
csv_files = sorted(DATA_DIR.glob("*.csv"))

print("=" * 70)
print("MUTUAL FUND DATA INGESTION")
print("=" * 70)

print(f"\nTotal CSV files found: {len(csv_files)}")

# Check whether all 10 datasets are available
if len(csv_files) != 10:
    print("WARNING: Expected 10 CSV files.")

# Dictionary to store all datasets
datasets = {}

# Process each CSV file
for file in csv_files:

    print("\n" + "=" * 70)
    print(f"DATASET: {file.name}")
    print("=" * 70)

    try:
        # Load CSV using Pandas
        df = pd.read_csv(file)

        # Store dataset
        datasets[file.stem] = df

        # 1. Display shape
        print("\n1. DATASET SHAPE:")
        print(df.shape)

        # 2. Display column names and data types
        print("\n2. COLUMN DATA TYPES:")
        print(df.dtypes)

        # 3. Display first five records
        print("\n3. FIRST FIVE RECORDS:")
        print(df.head())

        # 4. Check missing values
        print("\n4. MISSING VALUES:")
        print(df.isnull().sum())

        # 5. Check duplicate records
        print("\n5. DUPLICATE ROWS:")
        print(df.duplicated().sum())

        # 6. Check completely empty rows
        print("\n6. COMPLETELY EMPTY ROWS:")
        print(df.isnull().all(axis=1).sum())

    except Exception as e:
        print(f"ERROR reading {file.name}: {e}")

print("\n" + "=" * 70)
print("DATA INGESTION COMPLETED")
print(f"Successfully loaded: {len(datasets)} datasets")
print("=" * 70)
