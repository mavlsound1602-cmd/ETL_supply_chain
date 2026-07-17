import sqlite3
from pathlib import Path

# Database connection
connection = sqlite3.connect("database/supply_chain.db")

# Read SQL file
sql_file = Path("sql/09_profit_analysis.sql")
with open(sql_file, "r", encoding="utf-8") as file:
    query = file.read()

# Execute query
cursor = connection.cursor()
cursor.execute(query)

# Print results
columns = [description[0] for description in cursor.description]

print("=" * 60)
print(sql_file.name)
print("=" * 60)

print("\t".join(columns))

for row in cursor.fetchall():
    print("\t".join(str(value) for value in row))

connection.close()