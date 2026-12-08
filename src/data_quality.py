import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

sales = pd.read_csv(DATA_DIR / "sales_daily.csv")
sku = pd.read_csv(DATA_DIR / "sku_master.csv")
inventory = pd.read_csv(DATA_DIR / "inventory_snapshots.csv")
calendar = pd.read_csv(DATA_DIR / "calendar.csv")

print("\n--- UNIQUE SKU COUNTS ---")
print("Sales SKUs:", sales["SKU"].nunique())
print("Master SKUs:", sku["SKU"].nunique())
print("Inventory SKUs:", inventory["SKU"].nunique())

print("\n--- SKU MATCHING ---")
print("Sales SKUs missing from master:",
      set(sales["SKU"]) - set(sku["SKU"]))
print("Inventory SKUs missing from master:",
      set(inventory["SKU"]) - set(sku["SKU"]))

print("\n--- NEGATIVE GROSS MARGINS ---")
print(sku[sku["Gross_Margin_Per_Unit"] < 0])

print("\n--- CALENDAR MISSING VALUES ---")
print(calendar[["holiday", "promotion_event"]].isnull().sum())

print("\n--- DUPLICATE RECORDS ---")
print("Sales duplicates:", sales.duplicated().sum())
print("SKU duplicates:", sku.duplicated().sum())
print("Inventory duplicates:", inventory.duplicated().sum())
print("Calendar duplicates:", calendar.duplicated().sum())
