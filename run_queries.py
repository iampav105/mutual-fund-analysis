
import sqlite3
import pandas as pd

DB_PATH = "bluestock_mf.db"
SQL_FILE = "sql/queries.sql"

connection = sqlite3.connect(DB_PATH)

with open(SQL_FILE, "r", encoding="utf-8") as file:
    sql_content = file.read()

# Split the SQL file into individual queries
queries = [
    query.strip()
    for query in sql_content.split(";")
    if query.strip()
]

print("=" * 70)
print("BLUESTOCK MUTUAL FUND - SQL QUERY EXECUTION")
print("=" * 70)

for index, query in enumerate(queries, start=1):
    print(f"\nQUERY {index}")
    print("-" * 70)

    try:
        result = pd.read_sql_query(query, connection)
        print(result.to_string(index=False))
        print(f"\nRows returned: {len(result)}")

    except Exception as error:
        print("ERROR:", error)

connection.close()

print("\n" + "=" * 70)
print("SQL QUERY EXECUTION COMPLETED")
print("=" * 70)
