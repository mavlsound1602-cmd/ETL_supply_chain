import sqlite3
import pandas as pd

connection = sqlite3.connect("database/supply_chain.db")

tables = [
    "orders",
    "customers",
    "products",
    "suppliers",
    "shipping",
    "inventory",
    "fact_orders"
]

print("=" * 50)
print("DATABASE VERIFICATION")
print("=" * 50)

for table in tables:

    count = pd.read_sql_query(
        f"SELECT COUNT(*) AS total FROM {table}",
        connection
    )

    print(f"{table:<15} {count.iloc[0,0]} rows")

connection.close()