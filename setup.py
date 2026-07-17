from pathlib import Path
from openpyxl import Workbook

raw_path = Path("data/raw")

# Files to create
files = [
    "orders.csv",
    "products.csv",
    "customers.json",
    "suppliers.xml",
    "shipping.csv"
]

for file in files:
    (raw_path / file).touch(exist_ok=True)

# Create Excel file
inventory = raw_path / "inventory.xlsx"

if not inventory.exists():
    wb = Workbook()
    wb.save(inventory)

print("Raw data files created successfully!")