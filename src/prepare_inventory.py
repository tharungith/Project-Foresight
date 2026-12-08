import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

# Load original datasets
inventory = pd.read_csv(DATA_DIR / "inventory_snapshots.csv")
sku_master = pd.read_csv(DATA_DIR / "sku_master.csv")

# Get the valid SKUs from the master dataset
valid_skus = set(sku_master["SKU"])

# Keep only inventory records matching the master SKUs
matched_inventory = inventory[
    inventory["SKU"].isin(valid_skus)
].copy()

# Save the processed dataset separately
output_path = DATA_DIR / "processed" / "inventory_matched.csv"
matched_inventory.to_csv(output_path, index=False)

print("Original inventory rows:", len(inventory))
print("Matched inventory rows:", len(matched_inventory))
print("Matched unique SKUs:", matched_inventory["SKU"].nunique())
print("Unmatched SKUs:", inventory["SKU"].nunique()
      - matched_inventory["SKU"].nunique())
print("\nSaved to:", output_path)
