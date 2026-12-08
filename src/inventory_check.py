import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

inventory = pd.read_csv(DATA_DIR / "inventory_snapshots.csv")
sku_master = pd.read_csv(DATA_DIR / "sku_master.csv")

master_skus = set(sku_master["SKU"])
inventory_skus = set(inventory["SKU"])

extra_skus = sorted(inventory_skus - master_skus)

print("Total inventory SKUs:", len(inventory_skus))
print("Extra SKUs:", len(extra_skus))

print("\nExtra SKU list:")
print(extra_skus)

print("\nRecords per extra SKU:")
print(
    inventory[inventory["SKU"].isin(extra_skus)]
    .groupby("SKU")
    .size()
    .to_string()
)

print("\nInventory date range:")
print(inventory["Snapshot_Date"].min(), "to",
      inventory["Snapshot_Date"].max())
