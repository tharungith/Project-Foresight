import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

# Load original sales data
sales = pd.read_csv(DATA_DIR / "sales_daily.csv")

# Convert Date from text to datetime
sales["Date"] = pd.to_datetime(sales["Date"])

# Sort by SKU and Date
sales = sales.sort_values(
    ["SKU", "Date"]
).reset_index(drop=True)

# Save cleaned data separately
output_path = DATA_DIR / "processed" / "sales_cleaned.csv"
sales.to_csv(output_path, index=False)

print("Cleaned sales rows:", len(sales))
print("Unique SKUs:", sales["SKU"].nunique())
print("Date data type:", sales["Date"].dtype)
print("Missing values:", sales.isnull().sum().sum())
print("\nSaved to:", output_path)
