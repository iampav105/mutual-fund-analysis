
import requests
import pandas as pd
from pathlib import Path
import time

# API base URL
BASE_URL = "https://api.mfapi.in/mf/"

# Project output folder
OUTPUT_DIR = Path("data/raw/api_nav")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Six mutual fund schemes
SCHEMES = {
    125497: "HDFC Top 100 Direct",
    119551: "SBI Bluechip",
    120503: "ICICI Bluechip",
    118632: "Nippon Large Cap",
    119092: "Axis Bluechip",
    120841: "Kotak Bluechip"
}

all_nav_data = []

print("=" * 65)
print("LIVE MUTUAL FUND NAV DATA FETCH")
print("=" * 65)

for scheme_code, scheme_label in SCHEMES.items():

    print(f"\nFetching: {scheme_label}")
    print(f"Scheme Code: {scheme_code}")

    url = f"{BASE_URL}{scheme_code}"

    try:
        response = requests.get(url, timeout=30)

        # Check HTTP response
        response.raise_for_status()

        # Parse JSON
        result = response.json()

        if result.get("status") != "SUCCESS":
            print("API did not return SUCCESS status.")
            continue

        # Extract metadata
        metadata = result.get("meta", {})

        # Extract NAV history
        nav_records = result.get("data", [])

        if not nav_records:
            print("No NAV records found.")
            continue

        # Convert JSON records into DataFrame
        df = pd.DataFrame(nav_records)

        # Add scheme information
        df["scheme_code"] = scheme_code
        df["scheme_label"] = scheme_label
        df["scheme_name"] = metadata.get("scheme_name")
        df["fund_house"] = metadata.get("fund_house")
        df["scheme_category"] = metadata.get("scheme_category")

        # Convert NAV into numeric format
        df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

        # Convert date into datetime format
        df["date"] = pd.to_datetime(
            df["date"],
            format="%d-%m-%Y",
            errors="coerce"
        )

        # Save individual CSV
        file_path = OUTPUT_DIR / f"nav_{scheme_code}.csv"
        df.to_csv(file_path, index=False)

        # Add to combined collection
        all_nav_data.append(df)

        print(f"Fund House: {metadata.get('fund_house')}")
        print(f"Scheme Name: {metadata.get('scheme_name')}")
        print(f"NAV Records: {len(df)}")
        print(f"Saved: {file_path}")

    except requests.exceptions.RequestException as e:
        print(f"Network/API error: {e}")

    except (ValueError, KeyError) as e:
        print(f"Data processing error: {e}")

    # Small pause between API requests
    time.sleep(1)


# Combine all successful downloads
if all_nav_data:

    combined_df = pd.concat(
        all_nav_data,
        ignore_index=True
    )

    combined_path = OUTPUT_DIR / "all_schemes_nav.csv"

    combined_df.to_csv(combined_path, index=False)

    print("\n" + "=" * 65)
    print("NAV FETCH SUMMARY")
    print("=" * 65)

    print(f"Successful schemes: {len(all_nav_data)}")
    print(f"Total NAV records: {len(combined_df)}")
    print(f"Combined file: {combined_path}")

    print("\nFirst five NAV records:")
    print(combined_df.head())

else:
    print("\nNo NAV data was downloaded.")

print("\nNAV FETCH PROCESS COMPLETED")
