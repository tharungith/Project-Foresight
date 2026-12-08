import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

sku = pd.read_csv(DATA_DIR / "sku_master.csv")

# Convert launch date
sku["Launch_Date"] = pd.to_datetime(sku["Launch_Date"])

# Sort by SKU
sku = sku.sort_values("SKU").reset_index(drop=True)

# Save processed data
output_path = DATA_DIR / "processed" / "sku_master_cleaned.csv"
sku.to_csv(output_path, index=False)

print("Total products:", len(sku))
print("Unique SKUs:", sku["SKU"].nunique())
print("Missing values:", sku.isnull().sum().sum())
print("Launch date type:", sku["Launch_Date"].dtype)

print("\nGross margin summary:")
print(sku["Gross_Margin_Per_Unit"].describe())

print("\nNegative gross margins:")
print((sku["Gross_Margin_Per_Unit"] < 0).sum())

print("\nSaved to:", output_path)
