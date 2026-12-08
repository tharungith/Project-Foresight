import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

# Load prepared datasets
sales = pd.read_csv(
    DATA_DIR / "processed" / "sales_cleaned.csv",
    parse_dates=["Date"]
)

products = pd.read_csv(
    DATA_DIR / "processed" / "sku_master_cleaned.csv",
    parse_dates=["Launch_Date"]
)

calendar = pd.read_csv(
    DATA_DIR / "processed" / "calendar_prepared.csv",
    parse_dates=["date"]
)

inventory = pd.read_csv(
    DATA_DIR / "processed" / "inventory_matched.csv",
    parse_dates=["Snapshot_Date"]
)

# Merge sales with product information
master = sales.merge(
    products,
    on="SKU",
    how="left",
    validate="many_to_one"
)

# Merge calendar information
master = master.merge(
    calendar,
    left_on="Date",
    right_on="date",
    how="left",
    validate="many_to_one"
)

# Create a month key for inventory alignment
master["Month"] = master["Date"].dt.to_period("M")
inventory["Month"] = inventory["Snapshot_Date"].dt.to_period("M")

# Merge monthly inventory snapshots with daily sales
master = master.merge(
    inventory.drop(columns=["Snapshot_Date"]),
    on=["SKU", "Month"],
    how="left",
    validate="many_to_one"
)

# Remove duplicate calendar date column
master = master.drop(columns=["date"])

# Save master dataset
output_path = DATA_DIR / "processed" / "master_dataset.csv"
master.to_csv(output_path, index=False)

print("Master dataset shape:", master.shape)
print("Unique SKUs:", master["SKU"].nunique())
print("Date range:", master["Date"].min(), "to", master["Date"].max())
print("\nMissing values:")
print(master.isnull().sum())
print("\nSaved to:", output_path)
